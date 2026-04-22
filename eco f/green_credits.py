import streamlit as st
import database

def render():
    st.header("🌱 My Green Credits")
    st.write("Earn rewards by participating in reverse logistics.")
    
    user = database.get_user_by_name("Falak")
    if not user:
         st.error("User profile not found in database.")
         return
         
    credits = user['green_credits']
    level_max = 100
    level = (credits // level_max) + 1
    progress = credits % level_max
    
    # Hero Stats Block
    st.markdown(f"""
    <div class='metric-card' style='background: linear-gradient(135deg, #2E7D32 0%, #4CAF50 100%); color: white;'>
        <div style='display: flex; justify-content: space-between; align-items: center;'>
            <div>
                <h2 style='color: white; margin: 0;'>{user['name']}</h2>
                <p style='color: #E8F5E9; margin: 0;'>Eco Level {level}</p>
            </div>
            <div style='text-align: right;'>
                <h1 style='color: white; margin: 0; font-size: 3em;'>{credits}</h1>
                <p style='color: #E8F5E9; margin: 0;'>Total Credits</p>
            </div>
        </div>
        <div style='margin-top: 20px;'>
            <div style='display: flex; justify-content: space-between; font-size: 0.9em; margin-bottom: 5px;'>
                <span>Progress to Level {level+1}</span>
                <span>{progress}/{level_max}</span>
            </div>
            <div style='width: 100%; background-color: rgba(255,255,255,0.3); border-radius: 10px; height: 10px;'>
                <div style='width: {progress}%; background-color: white; height: 10px; border-radius: 10px;'></div>
            </div>
        </div>
    </div>
    """, unsafe_allow_html=True)
    
    st.markdown("<br>", unsafe_allow_html=True)
    
    col1, col2 = st.columns([1, 1])
    
    with col1:
        st.subheader("Leaderboard")
        st.write("Top Recycling Buildings in your community")
        
        leaders = database.get_leaderboard()
        if not leaders:
             st.info("No completed collections yet.")
        else:
             html = "<div class='metric-card' style='padding: 10px 20px;'>"
             for i, leader in enumerate(leaders):
                  if i == 0: badge = "🥇" 
                  elif i == 1: badge = "🥈" 
                  elif i == 2: badge = "🥉" 
                  else: badge = f"<b>{i+1}.</b>"
                  
                  html += f"""
                  <div style='display: flex; justify-content: space-between; padding: 12px 0; border-bottom: 1px solid #eee;'>
                      <div style='font-size: 1.1em;'>{badge} <span style='margin-left: 10px;'>{leader['building']}</span></div>
                      <div style='font-weight: 600; color: #2E7D32;'>{leader['pickups']} pickups</div>
                  </div>
                  """
             html += "</div>"
             st.markdown(html, unsafe_allow_html=True)
             
    with col2:
        st.subheader("Recent Activity")
        activity = database.get_user_activity(user['user_id'])
        if not activity:
             st.info("No recent recycling activity.")
        else:
             for entry in activity[:5]: # Show last 5
                 st.markdown(f"""
                 <div class='metric-card' style='margin-bottom: 10px; padding: 15px;'>
                     <div style='display: flex; justify-content: space-between;'>
                         <div><b>Request #{entry['request_id']}</b><br><span style='font-size: 0.9em; color: #666;'>Packaging Collection</span></div>
                         <div style='color: #2E7D32; font-weight: bold; font-size: 1.2em;'>{entry['credits'].split(' ')[0]}</div>
                     </div>
                 </div>
                 """, unsafe_allow_html=True)
