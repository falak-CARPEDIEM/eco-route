import streamlit as st
import database
import pandas as pd

def render():
    st.header("Waste Heatmap")
    st.markdown("> This heatmap highlights high packaging waste generation areas and helps optimize reverse logistics operations.")
    
    reports = database.get_all_reports()
    
    # Filter out reports with zero/default coordinates if mapping fails
    valid_reps = [r for r in reports if r['latitude'] and r['longitude'] and (r['latitude'] != 19.0 or r['longitude'] != 72.0)]
    
    if valid_reps:
        df = pd.DataFrame(valid_reps)
        
        # Displaying map
        st.markdown("<div class='metric-card' style='padding: 0px; overflow: hidden;'>", unsafe_allow_html=True)
        # st.map requires columns named 'lat' and 'lon' or 'latitude' and 'longitude'
        map_df = df[['latitude', 'longitude']].copy()
        # random jitter is already applied in nlp_utils
        st.map(map_df, size=20, color="#E74C3C")
        st.markdown("</div>", unsafe_allow_html=True)
        
        st.markdown("<br>", unsafe_allow_html=True)
        st.subheader("Map Markers (Data representation)")
        # Show subset of data indicating what the points correspond to
        show_df = df[['latitude', 'longitude', 'raw_address', 'user_selected_type', 'status']]
        st.dataframe(show_df, use_container_width=True)
        
    else:
        st.info("No spatial data available yet. Reports must be processed by AI Location Engine.")
