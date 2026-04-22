import sqlite3
import os
import hashlib
from datetime import datetime
from functools import lru_cache

DB_NAME = 'ecoroute.db'


def clear_caches():
    get_user_by_id.cache_clear()
    get_all_reports.cache_clear()
    get_active_reports.cache_clear()
    get_user_reports.cache_clear()
    get_notifications.cache_clear()
    get_leaderboard.cache_clear()
    get_admin_stats.cache_clear()
    get_user_stats.cache_clear()
    get_reports_by_area.cache_clear()
    get_waste_type_distribution.cache_clear()
    get_all_products.cache_clear()
    get_user_orders.cache_clear()

def get_connection():
    return sqlite3.connect(DB_NAME, check_same_thread=False)

def hash_password(password):
    return hashlib.sha256(password.encode()).hexdigest()

def init_db():
    conn = get_connection()
    c = conn.cursor()
    
    c.execute('''
        CREATE TABLE IF NOT EXISTS Users (
            user_id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            email TEXT UNIQUE NOT NULL,
            password TEXT NOT NULL,
            role TEXT NOT NULL,
            green_credits INTEGER DEFAULT 0
        )
    ''')
    
    c.execute('''
        CREATE TABLE IF NOT EXISTS Reports (
            report_id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER,
            raw_address TEXT,
            location TEXT,
            waste_type TEXT,
            waste_category TEXT,
            ai_detected_type TEXT,
            user_selected_type TEXT,
            estimated_weight REAL,
            processed_landmark TEXT,
            processed_area TEXT,
            processed_reference TEXT,
            latitude REAL,
            longitude REAL,
            pickup_date TEXT,
            pickup_time TEXT,
            pickup_time_slot TEXT,
            assigned_driver TEXT,
            description TEXT,
            image_path TEXT,
            request_time TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            status TEXT DEFAULT 'Pending',
            FOREIGN KEY(user_id) REFERENCES Users(user_id)
        )
    ''')
    
    c.execute('''
        CREATE TABLE IF NOT EXISTS Notifications (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER,
            message TEXT NOT NULL,
            timestamp TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY(user_id) REFERENCES Users(user_id)
        )
    ''')

    c.execute('''
        CREATE TABLE IF NOT EXISTS Products (
            product_id INTEGER PRIMARY KEY AUTOINCREMENT,
            product_name TEXT NOT NULL,
            description TEXT,
            credit_cost INTEGER NOT NULL,
            image_path TEXT
        )
    ''')

    c.execute('''
        CREATE TABLE IF NOT EXISTS Orders (
            order_id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER,
            product_id INTEGER,
            order_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            status TEXT DEFAULT 'Processing',
            FOREIGN KEY(user_id) REFERENCES Users(user_id),
            FOREIGN KEY(product_id) REFERENCES Products(product_id)
        )
    ''')
    
    conn.commit()
    conn.close()

def seed_data():
    conn = get_connection()
    c = conn.cursor()
    
    # Users
    c.execute("SELECT COUNT(*) FROM Users")
    if c.fetchone()[0] == 0:
        admin_pass = hash_password("admin123")
        res_pass = hash_password("res123")
        users = [
            ("Admin User", "admin@ecoroute.com", admin_pass, "Admin", 0),
            ("Resident User", "resident@ecoroute.com", res_pass, "Resident", 1500), # Give some credits to test marketplace
            ("Jane Doe", "jane@example.com", res_pass, "Resident", 150)
        ]
        c.executemany("INSERT INTO Users (name, email, password, role, green_credits) VALUES (?, ?, ?, ?, ?)", users)

    # Products
    c.execute("SELECT COUNT(*) FROM Products")
    if c.fetchone()[0] == 0:
        products = [
            ("Recycled Plastic Desk Organizer", "Made from 100% recycled packaging plastic. Perfect for office use.", 900, "desk_organizer.png"),
            ("Recycled Home Decor Vase", "Elegant vase crafted from recycled glass and paper composite.", 1200, "vase.png"),
            ("Eco Storage Box", "Durable storage solution made from compressed cardboard and plastic.", 600, "storage_box.png"),
            ("Recycled Notebook", "High-quality paper made from post-consumer waste e-commerce boxes.", 300, "notebook.png")
        ]
        c.executemany("INSERT INTO Products (product_name, description, credit_cost, image_path) VALUES (?, ?, ?, ?)", products)
        
    conn.commit()
    conn.close()

def create_user(name, email, password, role):
    conn = get_connection()
    c = conn.cursor()
    try:
        c.execute("INSERT INTO Users (name, email, password, role, green_credits) VALUES (?, ?, ?, ?, 0)",
                  (name, email, hash_password(password), role))
        conn.commit()
        success = True
    except sqlite3.IntegrityError:
        success = False
    conn.close()
    clear_caches()
    return success

def authenticate_user(email, password):
    conn = get_connection()
    c = conn.cursor()
    c.execute("SELECT * FROM Users WHERE email = ? AND password = ?", (email, hash_password(password)))
    user = c.fetchone()
    conn.close()
    if user:
         return {"user_id": user[0], "name": user[1], "email": user[2], "role": user[4], "green_credits": user[5]}
    return None

@lru_cache(maxsize=128)
def get_user_by_id(user_id):
    conn = get_connection()
    c = conn.cursor()
    c.execute("SELECT * FROM Users WHERE user_id = ?", (user_id,))
    user = c.fetchone()
    conn.close()
    if user:
         return {"user_id": user[0], "name": user[1], "email": user[2], "role": user[4], "green_credits": user[5]}
    return None

def create_report(user_id, raw_address, location, ai_detected_type, user_selected_type, waste_category, estimated_weight, processed_landmark, processed_area, processed_reference, lat, lng, description, image_path, pickup_date=None, pickup_time=None):
    conn = get_connection()
    c = conn.cursor()
    c.execute('''
        INSERT INTO Reports (user_id, raw_address, location, ai_detected_type, user_selected_type, waste_category, estimated_weight, processed_landmark, processed_area, processed_reference, latitude, longitude, description, image_path, pickup_date, pickup_time, status) 
        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, 'Pending')
    ''', (user_id, raw_address, location, ai_detected_type, user_selected_type, waste_category, estimated_weight, processed_landmark, processed_area, processed_reference, lat, lng, description, image_path, pickup_date, pickup_time))
    report_id = c.lastrowid
    conn.commit()
    conn.close()
    clear_caches()
    return report_id

@lru_cache(maxsize=1)
def get_all_reports():
    conn = get_connection()
    conn.row_factory = sqlite3.Row
    c = conn.cursor()
    c.execute('''
        SELECT req.*, u.name as user_name
        FROM Reports req
        LEFT JOIN Users u ON req.user_id = u.user_id
        ORDER BY req.request_time DESC
    ''')
    reports = [dict(row) for row in c.fetchall()]
    conn.close()
    return reports

@lru_cache(maxsize=1)
def get_active_reports():
    conn = get_connection()
    conn.row_factory = sqlite3.Row
    c = conn.cursor()
    c.execute('''
        SELECT req.*, u.name as user_name
        FROM Reports req
        LEFT JOIN Users u ON req.user_id = u.user_id
        WHERE status != 'Collected'
        ORDER BY req.request_time ASC
    ''')
    reports = [dict(row) for row in c.fetchall()]
    conn.close()
    return reports

@lru_cache(maxsize=128)
def get_user_reports(user_id):
    conn = get_connection()
    conn.row_factory = sqlite3.Row
    c = conn.cursor()
    c.execute('''
        SELECT *
        FROM Reports
        WHERE user_id = ?
        ORDER BY request_time DESC
    ''', (user_id,))
    reports = [dict(row) for row in c.fetchall()]
    conn.close()
    return reports

def update_report_status_and_assign(report_id, new_status, driver=None, timeslot=None):
    conn = get_connection()
    c = conn.cursor()
    
    c.execute("SELECT user_id, status, user_selected_type FROM Reports WHERE report_id = ?", (report_id,))
    res = c.fetchone()
    if not res:
        conn.close()
        return
    user_id, current_status, waste_type = res
    
    updates = ["status = ?"]
    params = [new_status]
    
    if driver:
        updates.append("assigned_driver = ?")
        params.append(driver)
    if timeslot:
        updates.append("pickup_time_slot = ?")
        params.append(timeslot)
        
    params.append(report_id)
    
    query = f"UPDATE Reports SET {', '.join(updates)} WHERE report_id = ?"
    c.execute(query, params)
    
    if new_status == 'Assigned' and current_status != 'Assigned':
        c.execute("INSERT INTO Notifications (user_id, message) VALUES (?, ?)", 
                  (user_id, f"Your waste pickup (Report #{report_id}) has been assigned to a delivery partner. Estimated pickup arrival: within 3 hours."))
                  
    if new_status == 'Collected' and current_status != 'Collected':
        c.execute("INSERT INTO Notifications (user_id, message) VALUES (?, ?)", 
                  (user_id, f"Your packaging waste (Report #{report_id}) has been successfully collected. Thank you for contributing to sustainable recycling."))
        
        credits = 2
        if waste_type == "Plastic Packaging":
            credits = 5
        elif waste_type == "Cardboard Packaging":
            credits = 3
            
        c.execute("UPDATE Users SET green_credits = green_credits + ? WHERE user_id = ?", (credits, user_id))
        
    conn.commit()
    conn.close()
    clear_caches()

@lru_cache(maxsize=128)
def get_notifications(user_id):
    conn = get_connection()
    conn.row_factory = sqlite3.Row
    c = conn.cursor()
    c.execute("SELECT * FROM Notifications WHERE user_id = ? ORDER BY timestamp DESC", (user_id,))
    notifs = [dict(row) for row in c.fetchall()]
    conn.close()
    return notifs

@lru_cache(maxsize=1)
def get_leaderboard():
    conn = get_connection()
    conn.row_factory = sqlite3.Row
    c = conn.cursor()
    c.execute("SELECT name, green_credits FROM Users WHERE role = 'Resident' ORDER BY green_credits DESC LIMIT 10")
    board = [dict(row) for row in c.fetchall()]
    conn.close()
    return board

@lru_cache(maxsize=1)
def get_admin_stats():
    conn = get_connection()
    c = conn.cursor()
    c.execute("SELECT COUNT(*) FROM Reports")
    total = c.fetchone()[0]
    c.execute("SELECT COUNT(*) FROM Reports WHERE status = 'Pending'")
    pending = c.fetchone()[0]
    c.execute("SELECT COUNT(*) FROM Reports WHERE status = 'Assigned'")
    assigned = c.fetchone()[0]
    c.execute("SELECT COUNT(*) FROM Reports WHERE status = 'Collected'")
    completed = c.fetchone()[0]
    c.execute("SELECT SUM(estimated_weight) FROM Reports WHERE status = 'Collected'")
    total_kg = c.fetchone()[0] or 0.0
    conn.close()
    return {"total": total, "pending": pending, "assigned": assigned, "completed": completed, "total_kg": round(total_kg, 2)}

@lru_cache(maxsize=128)
def get_user_stats(user_id):
    conn = get_connection()
    c = conn.cursor()
    c.execute("SELECT COUNT(*) FROM Reports WHERE user_id = ?", (user_id,))
    total = c.fetchone()[0]
    c.execute("SELECT COUNT(*) FROM Reports WHERE user_id = ? AND status = 'Pending'", (user_id,))
    pending = c.fetchone()[0]
    c.execute("SELECT COUNT(*) FROM Reports WHERE user_id = ? AND status = 'Collected'", (user_id,))
    completed = c.fetchone()[0]
    conn.close()
    return {"total": total, "pending": pending, "completed": completed}

@lru_cache(maxsize=1)
def get_reports_by_area():
    conn = get_connection()
    c = conn.cursor()
    c.execute("SELECT processed_area, COUNT(*) as cnt FROM Reports GROUP BY processed_area ORDER BY cnt DESC")
    data = {row[0]: row[1] for row in c.fetchall()}
    conn.close()
    return data

@lru_cache(maxsize=1)
def get_waste_type_distribution():
    conn = get_connection()
    c = conn.cursor()
    c.execute("SELECT user_selected_type, COUNT(*) as cnt FROM Reports GROUP BY user_selected_type ORDER BY cnt DESC")
    data = {row[0]: row[1] for row in c.fetchall()}
    conn.close()
    return data

# Marketplace functions
@lru_cache(maxsize=1)
def get_all_products():
    conn = get_connection()
    conn.row_factory = sqlite3.Row
    c = conn.cursor()
    c.execute("SELECT * FROM Products")
    prods = [dict(row) for row in c.fetchall()]
    conn.close()
    return prods

def purchase_product(user_id, product_id, cost):
    conn = get_connection()
    c = conn.cursor()
    
    # Check credits
    c.execute("SELECT green_credits FROM Users WHERE user_id = ?", (user_id,))
    credits = c.fetchone()[0]
    
    if credits < cost:
        conn.close()
        return False, "Insufficient Green Credits."
        
    # Deduct credits
    c.execute("UPDATE Users SET green_credits = green_credits - ? WHERE user_id = ?", (cost, user_id))
    
    # Create order
    c.execute("INSERT INTO Orders (user_id, product_id, status) VALUES (?, ?, 'Processing')", (user_id, product_id))
    
    conn.commit()
    conn.close()
    clear_caches()
    return True, "Product redeemed successfully!"

@lru_cache(maxsize=128)
def get_user_orders(user_id):
    conn = get_connection()
    conn.row_factory = sqlite3.Row
    c = conn.cursor()
    c.execute('''
        SELECT o.*, p.product_name, p.credit_cost, p.image_path
        FROM Orders o
        JOIN Products p ON o.product_id = p.product_id
        WHERE o.user_id = ?
        ORDER BY o.order_date DESC
    ''', (user_id,))
    orders = [dict(row) for row in c.fetchall()]
    conn.close()
    return orders

init_db()
seed_data()
