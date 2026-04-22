import streamlit as st
import database


def render():
    st.markdown(
        """
    <div class="hero-shell">
        <div class="hero-grid">
            <div>
                <div class="hero-kicker">Pickup Tracker</div>
                <h1>Follow every request from submission to collection.</h1>
                <p style="margin-top: 0.8rem; max-width: 620px; color: rgba(255,255,255,0.82);">
                    A cleaner card layout makes status, timing, and assigned collection details easier to scan on desktop and mobile.
                </p>
            </div>
        </div>
    </div>
    """,
        unsafe_allow_html=True,
    )

    user_id = st.session_state.user["user_id"]
    reports = database.get_user_reports(user_id)
    if reports:
        for report in reports:
            status_color = "#F39C12" if report["status"] == "Pending" else ("#3498DB" if report["status"] == "Assigned" else "#27AE60")
            st.markdown(
                f"""
                <div class='metric-card section-card'>
                    <div style='display: flex; justify-content: space-between; align-items: start; gap: 1rem; flex-wrap: wrap;'>
                        <div>
                            <h4 style='margin: 0;'>Pickup #{report['report_id']} - {report['user_selected_type']}</h4>
                            <p style='font-size: 0.85em;'>Requested: {report['request_time'][:16]}</p>
                        </div>
                        <div class='status-pill' style='background: {status_color}22; color: {status_color}; border: 1px solid {status_color}44;'>
                            {report['status']}
                        </div>
                    </div>
                    <hr style='margin: 10px 0;'>
                    <div class='mini-grid' style='font-size: 0.9em;'>
                        <div class='mini-tile'><b>Location</b><span>{report['raw_address']}</span></div>
                        <div class='mini-tile'><b>Scheduled Time</b><span>{report['pickup_date'] or 'Today'} | {report['pickup_time'] or 'ASAP'}</span></div>
                        <div class='mini-tile'><b>Assigned Driver</b><span>{report['assigned_driver'] or 'TBD'}</span></div>
                        <div class='mini-tile'><b>Weight</b><span>{report['estimated_weight']} kg</span></div>
                    </div>
                </div>
                """,
                unsafe_allow_html=True,
            )
            st.markdown("<br>", unsafe_allow_html=True)
    else:
        st.info("No pickup requests found. Click 'Report Waste' or 'Schedule Pickup' to start!")
