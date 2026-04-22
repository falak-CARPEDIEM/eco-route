import streamlit as st
import database
import nlp_utils
import ml_utils


def render():
    st.markdown(
        """
    <div class="hero-shell">
        <div class="hero-grid">
            <div>
                <div class="hero-kicker">Smart Reporting</div>
                <h1>Submit packaging waste in a cleaner, faster flow.</h1>
                <p style="margin-top: 0.8rem; max-width: 620px; color: rgba(255,255,255,0.82);">
                    Upload an image, confirm the category, and let AI assist with waste detection and location understanding.
                </p>
            </div>
        </div>
    </div>
    """,
        unsafe_allow_html=True,
    )

    st.subheader("Select Waste Category")
    cols = st.columns(5)
    categories = ["Paper", "Plastic", "Glass", "Metal", "Mixed Waste"]
    if "selected_cat" not in st.session_state:
        st.session_state.selected_cat = "Plastic"
    for i, cat in enumerate(categories):
        if cols[i].button(cat, use_container_width=True, type="primary" if st.session_state.selected_cat == cat else "secondary"):
            st.session_state.selected_cat = cat
            st.rerun()
    st.markdown(f"<div style='margin-bottom: 20px;'><b>Selected:</b> <span style='color: var(--primary); font-weight: 700;'>{st.session_state.selected_cat}</span></div>", unsafe_allow_html=True)

    with st.container():
        st.markdown("<div class='app-form'>", unsafe_allow_html=True)
        with st.form("report_waste_form"):
            st.subheader("1. Photographic Evidence")
            image = st.file_uploader("Upload Image of Packaging Waste", type=["png", "jpg", "jpeg"])
            st.markdown("<div class='ai-badge'>AI waste detection enabled</div>", unsafe_allow_html=True)
            st.markdown("<div class='ai-badge'>AI waste volume estimation enabled</div>", unsafe_allow_html=True)

            st.markdown("---")
            st.subheader("2. Location Details")
            st.caption("Informal or messy addresses work too. AI will clean and standardize them, for example: mira raod near xavier school")
            location_text = st.text_input(
                "Location / Landmark",
                placeholder="e.g. mira raod near xavier school",
                autocomplete="street-address",
                help="You can enter an incomplete landmark or a messy local address. AI will correct it before saving.",
            )
            st.markdown("<div class='ai-badge'>AI location correction and processing enabled</div>", unsafe_allow_html=True)

            st.markdown("---")
            st.subheader("3. Additional Context")
            description = st.text_area("Description (Optional)", placeholder="Any additional pickup context...")
            submitted = st.form_submit_button("Submit & Analyze")

            if submitted:
                if not location_text.strip():
                    st.error("Please provide a location.")
                elif not image:
                    st.error("Please upload an image to use the AI classification features.")
                else:
                    image_bytes = image.getvalue()
                    ai_detected_type = ml_utils.detect_waste_type(image_bytes)
                    estimated_wt = ml_utils.estimate_waste_volume(image_bytes)
                    nlp_out = nlp_utils.process_address_with_ai(location_text)
                    user_id = st.session_state.user["user_id"]
                    database.create_report(
                        user_id=user_id,
                        raw_address=location_text,
                        location=nlp_out.get("CorrectedAddress"),
                        ai_detected_type=ai_detected_type,
                        user_selected_type=f"{st.session_state.selected_cat} Packaging",
                        waste_category=st.session_state.selected_cat,
                        estimated_weight=estimated_wt,
                        processed_landmark=nlp_out.get("Landmark"),
                        processed_area=nlp_out.get("Area"),
                        processed_reference=nlp_out.get("Reference"),
                        lat=nlp_out.get("Latitude"),
                        lng=nlp_out.get("Longitude"),
                        description=description,
                        image_path=image.name,
                    )
                    st.session_state.last_report_processed = {
                        "input": location_text,
                        "nlp": nlp_out,
                        "ai_type": ai_detected_type,
                        "actual_cat": st.session_state.selected_cat,
                        "est_weight": estimated_wt,
                        "saved_location": nlp_out.get("CorrectedAddress"),
                    }
                    st.session_state.report_success = True
                    st.rerun()
        st.markdown("</div>", unsafe_allow_html=True)

    if st.session_state.get("report_success"):
        st.success("Your packaging waste pickup request has been registered successfully.")
        info = st.session_state.get("last_report_processed", {})
        nlp = info.get("nlp", {})
        c1, c2 = st.columns(2)
        with c1:
            st.markdown(
                f"""
                <div class="metric-card section-card" style="background: linear-gradient(180deg, rgba(232,245,233,0.95), rgba(255,255,255,0.92)); margin-top: 15px;">
                    <p style="margin: 0; font-size: 1.0em; color: var(--secondary);"><b>AI Location Analysis</b></p>
                    <div style="margin-top: 10px; font-size: 0.95em;">
                        <div style="margin-bottom: 8px;"><b>User Address:</b><br>"{info.get('input')}"</div>
                        <div style="margin-bottom: 8px;"><b>AI Corrected Address:</b><br>{info.get('saved_location')}</div>
                        <hr style="margin: 8px 0; border: none; border-top: 1px dashed rgba(0,0,0,0.1);">
                        <div><b>Landmark:</b> {nlp.get('Landmark')}</div>
                        <div><b>Area:</b> {nlp.get('Area')}</div>
                        <div><b>Reference:</b> {nlp.get('Reference')}</div>
                        <div><b>Confidence:</b> {nlp.get('Confidence')}</div>
                    </div>
                </div>
                """,
                unsafe_allow_html=True,
            )
        with c2:
            st.markdown(
                f"""
                <div class="metric-card section-card" style="background: linear-gradient(180deg, rgba(227,242,253,0.95), rgba(255,255,255,0.92)); margin-top: 15px;">
                    <p style="margin: 0; font-size: 1.0em; color: #1565C0;"><b>AI Vision Analysis</b></p>
                    <div style="margin-top: 10px; font-size: 0.95em;">
                        <div><b>Selected Category:</b> {info.get('actual_cat')}</div>
                        <div><b>AI Detected Waste Type:</b><br><span style="font-size: 1.2em; font-weight: bold;">{info.get('ai_type')}</span></div>
                        <hr style="margin: 8px 0; border: none; border-top: 1px dashed rgba(0,0,0,0.1);">
                        <div><b>AI Estimated Waste Volume:</b><br><span style="font-size: 1.2em; font-weight: bold;">{info.get('est_weight')} kg</span></div>
                    </div>
                </div>
                """,
                unsafe_allow_html=True,
            )
        st.session_state.report_success = False
