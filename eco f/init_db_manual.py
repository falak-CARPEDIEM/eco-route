import database
print("Initializing database...")
database.init_db()
print("Seeding database...")
database.seed_data()
print("Done.")
