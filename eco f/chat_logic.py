import re
import database

def process_message(user_id, message):
    message = message.lower()
    
    # Check for commands
    if 'check status' in message or 'status' in message or 'track' in message:
        return handle_status_check(user_id)
    elif 'my credits' in message or 'credits' in message:
        return handle_credits_check(user_id)
    
    # Check for pickup intent
    pickup_keywords = ['pickup', 'plastic', 'box', 'cardboard', 'packaging', 'waste', 'collect']
    if any(keyword in message for keyword in pickup_keywords):
        return handle_pickup_request(user_id, message)
    
    return "I didn't understand that. You can ask me to 'pickup plastic packaging from Wing B', or check your status and credits."

def handle_status_check(user_id):
    return "To track your live shipments, please click the Analytics or Track Pickup pages via the sidebar or Home screen."

def handle_credits_check(user_id):
    return "You can view your total balance and eco-level ranking in the 'Green Credits' page!"

def handle_pickup_request(user_id, message):
    # Extract waste type
    waste_types = ['plastic', 'cardboard', 'box', 'packaging', 'mixed']
    found_waste = []
    for w in waste_types:
        if w in message:
            found_waste.append(w.capitalize())
            
    waste_type = ", ".join(found_waste) if found_waste else "Mixed Waste"
    
    # Extract location (simple keyword search after 'from' or 'near' or 'wing')
    location = "Unknown Location"
    
    import re
    # very simple regex for 'wing x'
    match = re.search(r'(wing\s+[a-z])', message)
    if match:
         location = match.group(1).title()
    elif 'parking' in message:
         location += " near parking"
         
    if location == "Unknown Location":
         location = "Your registered address" # Fallback
         
    # Create request in DB
    # Assuming Falak (user_id=1)
    req_id = database.create_pickup_request(1, location, waste_type)
    
    return f"Request received.\nPickup ID: {req_id}\nDriver will be assigned soon."

