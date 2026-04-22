import random

def detect_waste_type(image_bytes=None):
    """
    Simulates AI classification of waste type based on image.
    """
    types = ["Plastic Packaging", "Cardboard Packaging", "Mixed Waste"]
    if image_bytes:
        # Pseudo-random based on length so it's somewhat deterministic
        idx = len(image_bytes) % 3
        return types[idx]
    return "Plastic Packaging"

def estimate_waste_volume(image_bytes=None):
    """
    Estimates waste weight in kg.
    """
    if image_bytes:
        base = (len(image_bytes) % 15) / 10.0 # 0.0 to 1.4
        weight = 0.2 + base
        return round(weight, 1)
    return round(random.uniform(0.2, 2.5), 1)
