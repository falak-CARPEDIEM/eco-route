import streamlit as st

def navigate_to(page_name):
    st.session_state.current_page = page_name
    st.rerun()

def render():
    # Hero Section
    st.markdown("""
        <div style='text-align: center; padding: 40px 0;'>
            <h1 style='color: #2E7D32; font-size: 3em; margin-bottom: 10px;'>EcoRoute AI</h1>
            <p style='font-size: 1.2em; color: #666;'>Smart Reverse Logistics Platform</p>
        </div>
    """, unsafe_allow_html=True)
    
    st.markdown("---")
    
    # Action Cards Grid
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("""
            <div class='metric-card' style='text-align: center; height: 180px; display: flex; flex-direction: column; justify-content: center;'>
                <h2 style='margin: 0;'>♻️</h2>
                <h3 style='margin: 10px 0;'>Request Pickup</h3>
                <p style='margin: 0;'>Schedule a waste collection</p>
            </div>
        """, unsafe_allow_html=True)
        if st.button("Go to Request Pickup", key="btn_request"):
            navigate_to("♻️ Request Pickup")
            
        st.write("") # spacing
        
        st.markdown("""
            <div class='metric-card' style='text-align: center; height: 180px; display: flex; flex-direction: column; justify-content: center;'>
                <h2 style='margin: 0;'>🌱</h2>
                <h3 style='margin: 10px 0;'>My Green Credits</h3>
                <p style='margin: 0;'>View your eco-rewards and rank</p>
            </div>
        """, unsafe_allow_html=True)
        if st.button("Go to Green Credits", key="btn_credits"):
            navigate_to("🌱 Green Credits")

    with col2:
        st.markdown("""
            <div class='metric-card' style='text-align: center; height: 180px; display: flex; flex-direction: column; justify-content: center;'>
                <h2 style='margin: 0;'>📍</h2>
                <h3 style='margin: 10px 0;'>Track Pickup</h3>
                <p style='margin: 0;'>Live status of your requests</p>
            </div>
        """, unsafe_allow_html=True)
        if st.button("Go to Track Pickup", key="btn_track"):
            navigate_to("📍 Track Pickup")
            
        st.write("") # spacing
        
        st.markdown("""
            <div class='metric-card' style='text-align: center; height: 180px; display: flex; flex-direction: column; justify-content: center;'>
                <h2 style='margin: 0;'>📊</h2>
                <h3 style='margin: 10px 0;'>Analytics</h3>
                <p style='margin: 0;'>System impact and metrics</p>
            </div>
        """, unsafe_allow_html=True)
        if st.button("Go to Analytics", key="btn_analytics"):
            navigate_to("📊 Admin Analytics")
