import streamlit as st
import database

def render():
    st.header("📍 Track Your Pickup")
    st.write("Live status of your requested collections.")
    
    # Mocking user ID 1 (Falak)
    all_reqs = database.get_all_requests()
    my_reqs = [r for r in all_reqs if r['user_name'] == 'Falak']
    
    if not my_reqs:
        st.info("You have no active or past pickup requests.")
        return
        
    for req in my_reqs:
        # Determine status level
        status = req['status']
        created = True
        assigned = False
        on_way = False
        completed = False
        
        if 'Assigned' in status:
            assigned = True
            on_way = True
        elif 'Completed' in status:
            assigned = True
            on_way = True
            completed = True
            
        with st.container():
            st.markdown(f"### Pickup ID: {req['request_id']}")
            
            # Custom timeline UI
            st.markdown(f"""
            <div class='metric-card' style='margin-bottom: 20px;'>
                <div style='display: flex; gap: 20px;'>
                    <div style='flex: 1;'>
                        <p style='margin: 0;'><b>Waste:</b> {req['waste_type']}</p>
                        <p style='margin: 0;'><b>Building:</b> {req['location']}</p>
                        <p style='margin: 0;'><b>Requested:</b> {req['request_time']}</p>
                    </div>
                    <div style='flex: 1.5; border-left: 2px dashed #eee; padding-left: 20px;'>
                        <h4 style='margin-top: 0;'>Tracker</h4>
                        <div style='color: {"#2E7D32" if created else "#ccc"}; font-weight: {"bold" if created else "normal"}; margin-bottom: 10px;'>
                            {"✅" if created else "⏳"} Request Created
                        </div>
                        <div style='color: {"#2E7D32" if assigned else "#ccc"}; font-weight: {"bold" if assigned else "normal"}; margin-bottom: 10px;'>
                            {"✅" if assigned else "⏳"} Driver Assigned 
                        </div>
                        <div style='color: {"#2E7D32" if on_way else "#ccc"}; font-weight: {"bold" if on_way else "normal"}; margin-bottom: 10px;'>
                            {"🚚" if on_way else "⏳"} Driver on the way
                        </div>
                        <div style='color: {"#2E7D32" if completed else "#ccc"}; font-weight: {"bold" if completed else "normal"};'>
                            {"♻️" if completed else "⏳"} Pickup Completed
                        </div>
                    </div>
                </div>
                """ + (f"""
                <hr style='margin: 15px 0; border: 0; border-top: 1px solid #eee;' />
                <div style='background: #F5F5F5; padding: 10px; border-radius: 8px;'>
                    <b>Driver Info:</b> {req['driver_name']} (ETA: 15 mins)
                </div>
                """ if assigned and not completed else "") + """
            </div>
            """, unsafe_allow_html=True)
