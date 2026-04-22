import streamlit as st
import database
import pandas as pd

def render():
    st.header("Waste Reports Management")
    st.write("Review citizen reports, schedule pick slots, and assign drivers.")
    
    reports = database.get_all_reports()
    
    if not reports:
        st.info("No reports found in the system.")
        return
        
    for r in reports:
        with st.expander(f"Report #{r['report_id']} - {r['user_name']} ({r['status']}) - {r['processed_area']}", expanded=(r['status']=='Pending')):
            st.markdown(f"**Date:** {r['request_time'][:16]}")
            c1, c2, c3 = st.columns([1, 1, 1])
            with c1:
                st.markdown("**User Given Location:**")
                st.info(f"📍 {r['raw_address'] or r['location']}")
                st.markdown("**AI Processed Location:**")
                st.markdown(f"**Area:** {r['processed_area']}<br>**Landmark:** {r['processed_landmark']}<br>**Ref:** {r['processed_reference']}", unsafe_allow_html=True)
                
            with c2:
                st.markdown("**AI Detected Type:**")
                st.code(r['ai_detected_type'])
                st.markdown("**User Selected Type:**")
                st.code(r['user_selected_type'])
                st.markdown("**Estimated Volume:**")
                st.code(f"{r['estimated_weight']} kg")
                if r['description']:
                    st.markdown(f"**Description:** {r['description']}")
                
            with c3:
                st.markdown(f"**Current Status:** {r['status']}")
                
                new_status = st.selectbox("Update Status", ["Pending", "Assigned", "Collected"], 
                                         index=["Pending", "Assigned", "Collected"].index(r['status']),
                                         key=f"status_{r['report_id']}")
                
                driver = st.selectbox("Assign Driver", ["Unassigned", "Driver Raj (DL-01)", "Driver Sonu (DL-02)", "Driver Hari (DL-03)"],
                                     index=0 if not r['assigned_driver'] else ["Unassigned", "Driver Raj (DL-01)", "Driver Sonu (DL-02)", "Driver Hari (DL-03)"].index(r['assigned_driver']) if r['assigned_driver'] in ["Unassigned", "Driver Raj (DL-01)", "Driver Sonu (DL-02)", "Driver Hari (DL-03)"] else 0,
                                     key=f"driver_{r['report_id']}")
                                     
                timeslot = st.selectbox("Pickup Time Slot", ["Morning (9:00 - 11:00)", "Afternoon (2:00 - 4:00)", "Evening (6:00 - 8:00)"],
                                       index=0 if not r['pickup_time_slot'] else ["Morning (9:00 - 11:00)", "Afternoon (2:00 - 4:00)", "Evening (6:00 - 8:00)"].index(r['pickup_time_slot']) if r['pickup_time_slot'] in ["Morning (9:00 - 11:00)", "Afternoon (2:00 - 4:00)", "Evening (6:00 - 8:00)"] else 0,
                                       key=f"time_{r['report_id']}")
                                         
                if st.button("Save & Update", key=f"btn_{r['report_id']}"):
                    dr_val = driver if driver != "Unassigned" else None
                    database.update_report_status_and_assign(r['report_id'], new_status, dr_val, timeslot)
                    st.success("Report Updated. Notifications sent if applicable.")
                    st.rerun()
