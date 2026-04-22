import streamlit as st
import database
import nlp_utils
from datetime import datetime, timedelta


def render():
    st.markdown(
        """
    <div class="hero-shell">
        <div class="hero-grid">
            <div>
                <div class="hero-kicker">Pickup Planner</div>
                <h1>Book a collection slot that fits your day.</h1>
                <p style="margin-top: 0.8rem; max-width: 620px; color: rgba(255,255,255,0.82);">
                    Choose a date, share a landmark, and let the platform prepare the collection details for the operations team.
                </p>
            </div>
        </div>
    </div>
    """,
        unsafe_allow_html=True,
    )

    with st.container():
        st.markdown("<div class='app-form'>", unsafe_allow_html=True)
        with st.form("schedule_form"):
            st.subheader("1. Select Date")
            today = datetime.now()
            days = []
            for i in range(1, 6):
                date = today + timedelta(days=i)
                days.append(date.strftime("%b %d"))
            selected_date_str = st.radio("Choose a Date", days, horizontal=True)

            st.markdown("---")
            st.subheader("2. Select Time Slot")
            time_slots = ["8:00 AM", "9:00 AM", "10:00 AM", "11:00 AM", "12:00 PM", "1:00 PM", "2:00 PM", "3:00 PM", "4:00 PM", "5:00 PM"]
            selected_time = st.selectbox("Choose a Time", time_slots)

            st.markdown("---")
            st.subheader("3. Location & Waste Info")
            location_text = st.text_input(
                "Pickup Address / Landmark",
                placeholder="e.g. wing b shanti nagar near temple",
                autocomplete="street-address",
                help="Messy or incomplete addresses are okay. AI will clean the address before it is saved.",
            )
            waste_category = st.selectbox("Waste Category", ["Plastic", "Paper", "Glass", "Metal", "Mixed Waste"])
            st.markdown("<div class='ai-badge'>AI address correction will be applied on submit</div>", unsafe_allow_html=True)

            submitted = st.form_submit_button("Confirm Schedule")
            if submitted:
                if not location_text.strip():
                    st.error("Please provide a pickup location.")
                else:
                    nlp_out = nlp_utils.process_address_with_ai(location_text)
                    user_id = st.session_state.user["user_id"]
                    database.create_report(
                        user_id=user_id,
                        raw_address=location_text,
                        location=nlp_out.get("CorrectedAddress"),
                        ai_detected_type=f"{waste_category} Packaging",
                        user_selected_type=f"{waste_category} Packaging",
                        waste_category=waste_category,
                        estimated_weight=0.5,
                        processed_landmark=nlp_out.get("Landmark"),
                        processed_area=nlp_out.get("Area"),
                        processed_reference=nlp_out.get("Reference"),
                        lat=nlp_out.get("Latitude"),
                        lng=nlp_out.get("Longitude"),
                        description="Scheduled pickup via calendar flow.",
                        image_path=None,
                        pickup_date=selected_date_str,
                        pickup_time=selected_time,
                    )
                    st.success(
                        f"Your trash pickup has been scheduled for {selected_date_str} at {selected_time}. AI saved the address as: {nlp_out.get('CorrectedAddress')}."
                    )
                    st.balloons()
        st.markdown("</div>", unsafe_allow_html=True)
