def optimize_pickup_routes(active_reports):
    """
    Simulates grouping and generating an optimized pickup order.
    Returns an ordered string or list of dicts.
    """
    if not active_reports:
        return []
        
    # Group by area
    grouped = {}
    for r in active_reports:
        # Using string keys to group
        area = r.get('processed_area') or 'Unknown Area'
        if area not in grouped:
            grouped[area] = []
        grouped[area].append(r)
        
    # Create simple simulated optimal route
    # First sort areas deterministically via alphabetical order to simulate 'pathing'
    sorted_areas = sorted(grouped.keys())
    
    optimized_route = []
    step = 1
    for area in sorted_areas:
        for r in grouped[area]:
            # e.g., "1. Mira Road East - Wing A (Report #4)"
            loc_disp = r.get('processed_landmark') or r.get('raw_address') or r.get('location') or 'Unknown'
            route_step = f"{step}. {area} – {loc_disp} (Report #{r['report_id']})"
            optimized_route.append(route_step)
            step += 1
            
    return optimized_route
