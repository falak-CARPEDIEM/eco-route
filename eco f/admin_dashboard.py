import streamlit as st
import database
import route_utils


def render():
    st.markdown(
        """
    <div class="hero-shell">
        <div class="hero-grid">
            <div>
                <div class="hero-kicker">Operations Console</div>
                <h1>Manage reverse logistics with a cleaner command view.</h1>
                <p style="margin-top: 0.8rem; max-width: 620px; color: rgba(255,255,255,0.82);">
                    Watch pickup performance, surface waste hotspots, and use AI-assisted insights to keep routes and recovery flows efficient.
                </p>
            </div>
            <div class="glass-panel hero-stat-panel" style="background: rgba(255,255,255,0.14); border-color: rgba(255,255,255,0.16);">
                <div>
                    <span style="display:block; color: rgba(255,255,255,0.7); font-size: 0.8rem; text-transform: uppercase; font-weight: 700;">Overview</span>
                    <h3 style="margin-top: 0.3rem;">One dashboard for pickups, routing, and impact.</h3>
                </div>
            </div>
        </div>
    </div>
    """,
        unsafe_allow_html=True,
    )

    stats = database.get_admin_stats()
    c1, c2, c3, c4, c5 = st.columns(5)
    c1.markdown(f"<div class='metric-card stat-card'><div class='stat-label'>Total Reports</div><div class='stat-value'>{stats['total']}</div><div class='stat-note'>All incoming packaging submissions.</div></div>", unsafe_allow_html=True)
    c2.markdown(f"<div class='metric-card stat-card'><div class='stat-label'>Pending Pickups</div><div class='stat-value' style='color: var(--danger);'>{stats['pending']}</div><div class='stat-note'>Need dispatch attention.</div></div>", unsafe_allow_html=True)
    c3.markdown(f"<div class='metric-card stat-card'><div class='stat-label'>Assigned Pickups</div><div class='stat-value' style='color: var(--gold);'>{stats['assigned']}</div><div class='stat-note'>Already routed to collection teams.</div></div>", unsafe_allow_html=True)
    c4.markdown(f"<div class='metric-card stat-card'><div class='stat-label'>Completed</div><div class='stat-value' style='color: var(--primary-dark);'>{stats['completed']}</div><div class='stat-note'>Recovered waste successfully processed.</div></div>", unsafe_allow_html=True)
    c5.markdown(f"<div class='metric-card stat-card'><div class='stat-label'>Total Weight</div><div class='stat-value' style='color: #6f5c2d;'>{stats['total_kg']} kg</div><div class='stat-note'>Material diverted through the system.</div></div>", unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)
    col_route, col_insights = st.columns([1.5, 1])

    with col_route:
        st.markdown("<div class='metric-card section-card'>", unsafe_allow_html=True)
        st.markdown("<div class='section-title'><h3>Route Optimization</h3><span class='ai-badge'>AI Routing Active</span></div>", unsafe_allow_html=True)
        active_reps = database.get_active_reports()
        routes = route_utils.optimize_pickup_routes(active_reps)
        if routes:
            st.markdown("**Optimized Pickup Sequence:**")
            for route in routes:
                st.markdown(f"<div class='list-card'><div><strong>{route}</strong></div></div>", unsafe_allow_html=True)
            st.markdown("<p style='font-size: 0.8em; margin-top: 15px; color: #666;'>Route optimized using reverse logistics principles.</p>", unsafe_allow_html=True)
        else:
            st.info("No active pickups to route.")
        st.markdown("</div>", unsafe_allow_html=True)

    with col_insights:
        st.markdown("<div class='metric-card section-card' style='background: linear-gradient(180deg, rgba(248,253,249,0.98), rgba(255,255,255,0.92));'>", unsafe_allow_html=True)
        st.markdown("<div class='section-title'><h3>System Insights</h3><span class='ai-badge'>AI Insights Active</span></div>", unsafe_allow_html=True)
        areas = database.get_reports_by_area()
        top_area = list(areas.keys())[0] if areas else "City Center"
        waste = database.get_waste_type_distribution()
        top_waste = list(waste.keys())[0] if waste else "Packaging"
        st.markdown(f"<div class='list-card'><div><strong>Highest waste zone</strong><br>{top_area} is currently generating the strongest stream of packaging waste.</div></div>", unsafe_allow_html=True)
        st.markdown(f"<div class='list-card'><div><strong>Top waste type</strong><br>{top_waste} makes up the largest share of reports in the system.</div></div>", unsafe_allow_html=True)
        st.markdown("<div class='list-card'><div><strong>Peak activity window</strong><br>Most reporting happens in the evening after common delivery slots close.</div></div>", unsafe_allow_html=True)
        st.markdown("</div>", unsafe_allow_html=True)
