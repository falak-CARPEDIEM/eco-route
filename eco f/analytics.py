import streamlit as st
import database
import pandas as pd


def render():
    st.markdown(
        """
    <div class="hero-shell">
        <div class="hero-grid">
            <div>
                <div class="hero-kicker">Analytics</div>
                <h1>See the waste system through clearer operational charts.</h1>
                <p style="margin-top: 0.8rem; max-width: 620px; color: rgba(255,255,255,0.82);">
                    The refreshed analytics page gives key charts more breathing room and a stronger visual hierarchy for smaller screens.
                </p>
            </div>
        </div>
    </div>
    """,
        unsafe_allow_html=True,
    )

    stats = database.get_admin_stats()
    st.markdown(f"<div class='metric-card stat-card' style='text-align: center; margin-bottom: 20px;'><div class='stat-label'>Total Packaging Waste Collected</div><div class='stat-value' style='color: var(--primary-dark);'>{stats['total_kg']} kg</div><div class='stat-note'>Recovered material processed through the platform.</div></div>", unsafe_allow_html=True)

    reports = database.get_all_reports()
    if reports:
        df = pd.DataFrame(reports)
        c1, c2 = st.columns(2)
        with c1:
            st.subheader("Waste Distribution by Type")
            st.markdown("<div class='metric-card section-card'>", unsafe_allow_html=True)
            if "user_selected_type" in df.columns:
                st.bar_chart(df["user_selected_type"].value_counts(), color="#1E8449")
            st.markdown("</div>", unsafe_allow_html=True)
        with c2:
            st.subheader("Waste Reports by Area")
            st.markdown("<div class='metric-card section-card'>", unsafe_allow_html=True)
            if "processed_area" in df.columns:
                st.bar_chart(df["processed_area"].value_counts(), color="#2ECC71")
            st.markdown("</div>", unsafe_allow_html=True)
        st.markdown("<br>", unsafe_allow_html=True)
        st.subheader("Reporting Trend")
        st.markdown("<div class='metric-card section-card'>", unsafe_allow_html=True)
        df["date"] = pd.to_datetime(df["request_time"]).dt.date
        st.line_chart(df.groupby("date").size(), color="#8E44AD")
        st.markdown("</div>", unsafe_allow_html=True)
    else:
        st.info("Not enough data to generate charts.")
