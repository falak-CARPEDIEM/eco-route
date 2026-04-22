import streamlit as st
import database


def render():
    st.markdown(
        """
    <div class="hero-shell">
        <div class="hero-grid">
            <div>
                <div class="hero-kicker">Resident Hub</div>
                <h1>Track your impact, pickups, and rewards.</h1>
                <p style="margin-top: 0.8rem; max-width: 620px; color: rgba(255,255,255,0.82);">
                    Your dashboard brings together waste reports, collection progress, and reward milestones in one calm, mobile-friendly view.
                </p>
            </div>
            <div class="glass-panel hero-stat-panel" style="background: rgba(255,255,255,0.14); border-color: rgba(255,255,255,0.16);">
                <div>
                    <span style="display:block; color: rgba(255,255,255,0.7); font-size: 0.8rem; text-transform: uppercase; font-weight: 700;">Current focus</span>
                    <h3 style="margin-top: 0.3rem;">Keep your next pickup on schedule</h3>
                </div>
                <p style="color: rgba(255,255,255,0.8);">Use quick actions below to report packaging waste, book a collection slot, or redeem your credits.</p>
            </div>
        </div>
    </div>
    """,
        unsafe_allow_html=True,
    )

    user_id = st.session_state.user["user_id"]
    user = database.get_user_by_id(user_id)
    credits = user["green_credits"]
    stats = database.get_user_stats(user_id)
    st.session_state.user = user

    c1, c2, c3 = st.columns(3)
    c1.markdown(f"<div class='metric-card stat-card'><div class='stat-label'>Total Reports</div><div class='stat-value'>{stats['total']}</div><div class='stat-note'>Every submission contributes to cleaner recovery routes.</div></div>", unsafe_allow_html=True)
    c2.markdown(f"<div class='metric-card stat-card'><div class='stat-label'>Pending Pickups</div><div class='stat-value' style='color: var(--gold);'>{stats['pending']}</div><div class='stat-note'>Open requests waiting to be collected.</div></div>", unsafe_allow_html=True)
    c3.markdown(f"<div class='metric-card stat-card'><div class='stat-label'>Completed Collections</div><div class='stat-value' style='color: var(--primary-dark);'>{stats['completed']}</div><div class='stat-note'>Confirmed handoffs already processed.</div></div>", unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)
    st.markdown("<div class='metric-card section-card'>", unsafe_allow_html=True)
    st.markdown("<span class='eyebrow'>Rewards</span>", unsafe_allow_html=True)
    st.subheader("Green Contribution Progress")

    tier_name = "Eco Beginner"
    next_tier = 50
    if credits >= 200:
        tier_name = "Sustainability Leader"
        next_tier = 500
    elif credits >= 100:
        tier_name = "Green Champion"
        next_tier = 200
    elif credits >= 50:
        tier_name = "Eco Supporter"
        next_tier = 100

    progress_val = min(credits / next_tier, 1.0)
    st.write(f"**Current Status:** {tier_name} | **Credits:** {credits} / {next_tier}")
    st.progress(progress_val)
    st.markdown("<p style='font-size: 0.9em; color: var(--text-light); margin-top: 10px;'>Earn more Green Credits by reporting packaging waste and supporting sustainable recycling.</p>", unsafe_allow_html=True)
    st.markdown("</div>", unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)
    layout_col1, layout_col2 = st.columns([1.5, 1])

    with layout_col1:
        st.markdown("<div class='metric-card section-card'>", unsafe_allow_html=True)
        st.markdown("<div class='section-title'><h3>My Scheduled Pickups</h3><span class='soft-badge'>Upcoming</span></div>", unsafe_allow_html=True)
        reports = database.get_user_reports(user_id)
        scheduled = [r for r in reports if r["pickup_date"] and r["status"] != "Collected"]
        if scheduled:
            for r in scheduled:
                status = r["status"]
                status_color = "#f3b33d" if status == "Pending" else "#1f9d55"
                st.markdown(
                    f"""
                    <div class="list-card">
                        <div>
                            <strong>Pickup #{r['report_id']}</strong><br>
                            <span>{r['pickup_date']} at {r['pickup_time']}</span>
                        </div>
                        <span class="status-pill" style="background:{status_color}22; color:{status_color}; border:1px solid {status_color}44;">{status}</span>
                    </div>
                    """,
                    unsafe_allow_html=True,
                )
        else:
            st.write("No upcoming scheduled pickups.")
        st.markdown("</div>", unsafe_allow_html=True)

        st.markdown("<br>", unsafe_allow_html=True)
        st.markdown("<div class='metric-card section-card'>", unsafe_allow_html=True)
        st.markdown("<div class='section-title'><h3>Pickup Updates</h3><span class='soft-badge'>Notifications</span></div>", unsafe_allow_html=True)
        notifications = database.get_notifications(user_id)
        if notifications:
            for n in notifications:
                st.markdown(
                    f"""
                    <div class="list-card">
                        <div>
                            <strong>{n['timestamp'][:16]}</strong><br>
                            <span>{n['message']}</span>
                        </div>
                    </div>
                    """,
                    unsafe_allow_html=True,
                )
        else:
            st.write("No new notifications.")
        st.markdown("</div>", unsafe_allow_html=True)

    with layout_col2:
        st.markdown("<div class='metric-card section-card'>", unsafe_allow_html=True)
        st.markdown("<div class='section-title'><h3>Eco Marketplace</h3><span class='soft-badge'>Rewards</span></div>", unsafe_allow_html=True)
        st.markdown("Redeem your credits for thoughtful, eco-friendly items.")
        st.markdown(
            """
            <div class="mini-grid">
                <div class="mini-tile"><b>Desk Organizer</b><span>900 credits</span></div>
                <div class="mini-tile"><b>Recycled Notebook</b><span>300 credits</span></div>
            </div>
            """,
            unsafe_allow_html=True,
        )
        if st.button("Go to Marketplace", use_container_width=True):
            st.session_state.current_page = "marketplace"
            st.rerun()
        st.markdown("</div>", unsafe_allow_html=True)

        st.markdown("<br>", unsafe_allow_html=True)
        st.markdown("<div class='metric-card section-card'>", unsafe_allow_html=True)
        st.markdown("<div class='section-title'><h3>Top Eco Contributors</h3><span class='soft-badge'>Leaderboard</span></div>", unsafe_allow_html=True)
        board = database.get_leaderboard()
        if board:
            for idx, person in enumerate(board):
                medal = "🥇" if idx == 0 else ("🥈" if idx == 1 else ("🥉" if idx == 2 else "•"))
                st.markdown(f"<div class='list-card'><div><strong>{medal} {person['name']}</strong><br><span>{person['green_credits']} credits earned</span></div></div>", unsafe_allow_html=True)
        st.markdown("</div>", unsafe_allow_html=True)
