import streamlit as st
import database

def render():
    st.header("♻️ Request Waste Pickup")
    st.write("Fill out the form below or chat with our AI to schedule a collection.")
    
    col1, col2 = st.columns([1, 1.5])
    
    with col1:
        st.subheader("Hybrid Chat")
        st.markdown("<div style='font-size: 0.9em; color: #666; margin-bottom: 10px;'>Try: 'pickup plastic from Wing B'</div>", unsafe_allow_html=True)
        
        # Mini chat interface
        if "req_messages" not in st.session_state:
            st.session_state.req_messages = [{"role": "system", "content": "How can I help you recycle today?"}]
            
        chat_container = st.container(height=300)
        with chat_container:
            for msg in st.session_state.req_messages:
                if msg["role"] == "user":
                    st.markdown(f'<div style="background-color: var(--secondary); padding: 10px; border-radius: 12px; margin-bottom: 8px; text-align: right; margin-left: auto; max-width: 85%;">&nbsp;{msg["content"]}</div>', unsafe_allow_html=True)
                else:
                    st.markdown(f'<div style="background-color: white; padding: 10px; border-radius: 12px; margin-bottom: 8px; box-shadow: 0 2px 4px rgba(0,0,0,0.05); max-width: 85%;">{msg["content"]}</div>', unsafe_allow_html=True)
                    
        user_msg = st.chat_input("Message EcoRoute AI...")
        if user_msg:
            import chat_logic
            st.session_state.req_messages.append({"role": "user", "content": user_msg})
            reply = chat_logic.process_message(1, user_msg)
            # if the logic creates a pickup, it mentions 'Pickup ID'
            if "Pickup ID" in reply:
                reply = "🎉 " + reply + "<br><br><i>View your request in the Track Pickup page!</i>"
            st.session_state.req_messages.append({"role": "system", "content": reply.replace("\n", "<br>")})
            st.rerun()

    with col2:
        st.subheader("Fast Form Request")
        with st.form("pickup_form", border=True):
            waste_type = st.selectbox("Waste Type", ["Plastic Packaging", "Cardboard Boxes", "Mixed Waste", "Electronic Waste"])
            
            building = st.selectbox("Building", ["Wing A", "Wing B", "Wing C", "Tower 1", "Tower 2"])
            
            landmark = st.text_input("Landmark / Instructions", placeholder="e.g., Near main parking")
            
            uploaded_file = st.file_uploader("Upload Waste Photo (Optional)", type=["jpg", "png", "jpeg"])
            
            submit = st.form_submit_button("Submit Pickup Request")
            
            if submit:
                # Combine building and landmark
                location = f"{building} ({landmark})" if landmark else building
                req_id = database.create_pickup_request(1, location, waste_type)
                
                st.success(f"✅ Pickup Request Created!\n\n**Pickup ID:** {req_id}\n\nDriver will be assigned soon.")
                st.info("Tip: Go to the Track Pickup page to view live status.")
