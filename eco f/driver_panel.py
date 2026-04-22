import streamlit as st
import database

def render():
    st.header("🚚 Driver Panel")
    st.write("Manage and complete your assigned recycling collections.")

    requests = database.get_all_requests()
    pending = [r for r in requests if r['status'] == 'Pending 🟠']
    assigned = [r for r in requests if r['status'] == 'Assigned 🔵']
    
    t1, t2 = st.tabs(["🔴 Available Requests", "🔵 My Active Pickups"])
    
    with t1:
        if not pending:
             st.info("No pending requests right now. Great job team!")
        else:
             st.markdown("<div style='margin-bottom: 15px; color: #666;'>Pickups waiting in your zone:</div>", unsafe_allow_html=True)
        
        # Display as a grid of cards (2 columns)
        cols = st.columns(2)
        for i, req in enumerate(pending):
            with cols[i % 2]:
                st.markdown(f"""
                <div class='metric-card' style='margin-bottom: 15px;'>
                    <div style='display: flex; justify-content: space-between; align-items: start;'>
                        <h3 style='margin-top: 0;'>ID: {req['request_id']}</h3>
                        <span class='badge-pending'>Pending</span>
                    </div>
                    <p style='margin: 5px 0;'><b>📍 Location:</b> {req['location']}</p>
                    <p style='margin: 5px 0;'><b>📦 Waste:</b> {req['waste_type']}</p>
                    <p style='margin: 5px 0; font-size: 0.9em; color: #888;'>⌚ {req['request_time']}</p>
                    <br>
                </div>
                """, unsafe_allow_html=True)
                if st.button("Accept Pickup", key=f"accept_{req['request_id']}", use_container_width=True):
                     database.assign_driver(req['request_id'])
                     st.rerun()

    with t2:
        if not assigned:
            st.info("You have no active pickups. Check the Available tab.")
        else:
            st.markdown("<div style='margin-bottom: 15px; color: #666;'>Your current assignments:</div>", unsafe_allow_html=True)
            
        cols = st.columns(2)
        for i, req in enumerate(assigned):
            with cols[i % 2]:
                st.markdown(f"""
                <div class='metric-card' style='margin-bottom: 15px; border-left: 4px solid var(--primary);'>
                    <div style='display: flex; justify-content: space-between; align-items: start;'>
                        <h3 style='margin-top: 0;'>ID: {req['request_id']}</h3>
                        <span class='badge-assigned'>En Route</span>
                    </div>
                    <p style='margin: 5px 0;'><b>📍 Location:</b> {req['location']}</p>
                    <p style='margin: 5px 0;'><b>📦 Waste:</b> {req['waste_type']}</p>
                    <br>
                </div>
                """, unsafe_allow_html=True)
                if st.button("Mark Pickup Completed", key=f"complete_{req['request_id']}", use_container_width=True):
                     database.complete_pickup(req['request_id'])
                     st.rerun()
