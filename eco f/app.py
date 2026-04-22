import streamlit as st
import streamlit.components.v1 as components
import database

st.set_page_config(page_title="EcoRoute AI", layout="wide", page_icon="♻️")

st.markdown(
    """
<style>
    :root {
        --primary: #1f9d55;
        --primary-dark: #167a42;
        --secondary: #0f3d2e;
        --gold: #f3b33d;
        --danger: #d95d39;
        --bg: #f4f0e8;
        --surface: rgba(255, 255, 255, 0.88);
        --border: rgba(15, 61, 46, 0.12);
        --text-main: #163328;
        --text-light: #5f746b;
        --shadow: 0 18px 45px rgba(14, 47, 37, 0.10);
    }
    html, body, [class*="css"] { font-family: "Segoe UI", "Trebuchet MS", sans-serif; }
    .stApp {
        background:
            radial-gradient(circle at top left, rgba(214, 245, 214, 0.95), transparent 30%),
            radial-gradient(circle at top right, rgba(243, 179, 61, 0.18), transparent 22%),
            linear-gradient(180deg, #fbfaf6 0%, var(--bg) 55%, #eef4ef 100%);
    }
    [data-testid="stHeader"] { background: transparent; }
    .block-container { max-width: 1260px; padding-top: 1rem; padding-bottom: 2rem; }
    [data-testid="stSidebar"] {
        background: linear-gradient(180deg, #13392d 0%, #0d2b22 100%);
        border-right: 1px solid rgba(255, 255, 255, 0.08);
    }
    [data-testid="stSidebar"] * { color: #edf7f1; }
    h1, h2, h3, h4 {
        color: var(--text-main);
        font-family: "Trebuchet MS", "Segoe UI", sans-serif;
        font-weight: 800;
        letter-spacing: -0.04em;
    }
    p, label, .stCaption, .stMarkdown, .stText { color: var(--text-light); }
    .hero-shell {
        position: relative;
        overflow: hidden;
        padding: 2rem;
        border-radius: 28px;
        background: linear-gradient(135deg, rgba(15, 61, 46, 0.96) 0%, rgba(31, 157, 85, 0.92) 100%);
        box-shadow: var(--shadow);
        color: white;
        margin-bottom: 1.2rem;
        transform: translateZ(0);
    }
    .hero-shell::after {
        content: "";
        position: absolute;
        right: -48px;
        bottom: -56px;
        width: 180px;
        height: 180px;
        border-radius: 50%;
        background: rgba(255, 255, 255, 0.12);
    }
    .hero-shell h1, .hero-shell h2, .hero-shell h3, .hero-shell p { color: white; margin: 0; }
    .hero-kicker {
        display: inline-flex;
        padding: 0.45rem 0.9rem;
        border-radius: 999px;
        background: rgba(255, 255, 255, 0.12);
        border: 1px solid rgba(255, 255, 255, 0.15);
        font-size: 0.82rem;
        font-weight: 700;
        text-transform: uppercase;
        letter-spacing: 0.08em;
        margin-bottom: 0.9rem;
    }
    .glass-panel, .metric-card, [data-testid="stMetric"] {
        background: var(--surface);
        backdrop-filter: blur(12px);
        border: 1px solid var(--border);
        border-radius: 22px;
        padding: 1.15rem 1.2rem;
        box-shadow: var(--shadow);
    }
    .metric-card { transition: transform 0.18s ease, box-shadow 0.18s ease, border-color 0.18s ease; height: 100%; }
    .metric-card:hover { transform: translateY(-3px); border-color: rgba(31, 157, 85, 0.28); box-shadow: 0 22px 42px rgba(14, 47, 37, 0.13); }
    .eyebrow {
        display: inline-block;
        margin-bottom: 0.35rem;
        color: var(--primary-dark);
        font-size: 0.85rem;
        font-weight: 800;
        text-transform: uppercase;
        letter-spacing: 0.08em;
    }
    .soft-badge, .ai-badge {
        display: inline-flex;
        background: rgba(214, 245, 214, 0.65);
        color: var(--primary-dark);
        padding: 0.42rem 0.8rem;
        border-radius: 999px;
        font-size: 0.82rem;
        font-weight: 700;
        border: 1px solid rgba(31, 157, 85, 0.18);
        margin: 0 0 0.9rem 0;
    }
    .mini-grid { display: grid; grid-template-columns: repeat(auto-fit, minmax(140px, 1fr)); gap: 0.75rem; }
    .mini-tile {
        padding: 0.9rem;
        border-radius: 18px;
        background: rgba(255, 255, 255, 0.78);
        border: 1px solid rgba(15, 61, 46, 0.08);
    }
    .mini-tile b { display: block; color: var(--text-main); margin-bottom: 0.3rem; }
    .showcase-icon {
        width: 64px;
        height: 64px;
        display: grid;
        place-items: center;
        border-radius: 20px;
        background: linear-gradient(135deg, rgba(31, 157, 85, 0.18), rgba(243, 179, 61, 0.2));
        font-size: 1.8rem;
        margin-bottom: 1rem;
    }
    .app-form {
        background: rgba(255, 255, 255, 0.9);
        border: 1px solid var(--border);
        border-radius: 24px;
        padding: 1.35rem;
        box-shadow: var(--shadow);
    }
    div[data-testid="stForm"] { border: none; }
    div[data-baseweb="input"] > div, div[data-baseweb="select"] > div, .stTextArea textarea {
        border-radius: 14px !important;
        border: 1px solid rgba(15, 61, 46, 0.14) !important;
        background: rgba(255, 255, 255, 0.92) !important;
    }
    .stButton > button, .stForm button {
        border-radius: 14px !important;
        border: 1px solid transparent !important;
        padding: 0.8rem 1.05rem !important;
        font-weight: 800 !important;
        box-shadow: 0 10px 18px rgba(31, 157, 85, 0.18);
        transition: transform 0.15s ease, box-shadow 0.15s ease, background 0.15s ease;
    }
    .stButton > button *, .stForm button * { color: inherit !important; }
    .stButton > button[kind="primary"], .stForm button[kind="primary"] {
        background: linear-gradient(135deg, var(--primary) 0%, var(--primary-dark) 100%) !important;
        color: white !important;
        border-color: rgba(10, 58, 33, 0.25) !important;
    }
    .stButton > button[kind="secondary"], .stForm button[kind="secondary"] {
        background: rgba(255, 255, 255, 0.97) !important;
        color: var(--secondary) !important;
        border: 1px solid rgba(15, 61, 46, 0.22) !important;
        box-shadow: none !important;
    }
    .stButton > button[kind="secondary"]:hover, .stForm button[kind="secondary"]:hover {
        background: rgba(255, 255, 255, 1) !important;
        color: var(--secondary) !important;
        border-color: rgba(15, 61, 46, 0.34) !important;
        box-shadow: 0 14px 26px rgba(14, 47, 37, 0.08);
    }
    .stButton > button:hover, .stForm button:hover { transform: translateY(-1px); box-shadow: 0 14px 26px rgba(14, 47, 37, 0.16); }
    .welcome-container { max-width: 960px; margin: 0 auto; padding: 2rem; }
    .welcome-actions { max-width: 860px; margin: 0 auto 1.6rem auto; }
    .carousel-strip {
        position: relative;
        overflow: hidden;
        width: 100%;
        margin-top: 1.2rem;
    }
    .carousel-track {
        display: flex;
        width: max-content;
        gap: 0.9rem;
        animation: eco-scroll 24s linear infinite;
    }
    .carousel-slide {
        min-width: 260px;
        max-width: 260px;
        padding: 1rem;
        border-radius: 20px;
        background: rgba(255,255,255,0.14);
        border: 1px solid rgba(255,255,255,0.16);
    }
    .carousel-slide b { display: block; margin-bottom: 0.35rem; color: white; }
    .carousel-slide span { color: rgba(255,255,255,0.82); }
    @keyframes eco-scroll {
        from { transform: translateX(0); }
        to { transform: translateX(-50%); }
    }
    .info-section { margin-top: 1.5rem; }
    .info-lead {
        max-width: 800px;
        margin-bottom: 1rem;
        font-size: 1.02rem;
        color: var(--text-light);
    }
    .info-grid {
        display: grid;
        grid-template-columns: repeat(3, minmax(0, 1fr));
        gap: 1rem;
    }
    .feature-stack { display: grid; gap: 1rem; }
    .timeline-step {
        display: grid;
        grid-template-columns: 48px 1fr;
        gap: 0.9rem;
        align-items: start;
        padding: 1rem 1.05rem;
        border-radius: 20px;
        background: rgba(255,255,255,0.82);
        border: 1px solid rgba(15, 61, 46, 0.08);
        box-shadow: var(--shadow);
    }
    .timeline-index {
        width: 48px;
        height: 48px;
        display: grid;
        place-items: center;
        border-radius: 16px;
        font-weight: 800;
        color: white;
        background: linear-gradient(135deg, var(--primary) 0%, var(--primary-dark) 100%);
    }
    [data-gsap-reveal] {
        opacity: 0;
        transform: translateY(42px) scale(0.985);
        will-change: transform, opacity;
    }
    [data-gsap-hero] {
        opacity: 0;
        transform: translateY(26px);
        will-change: transform, opacity;
    }
    [data-gsap-parallax] {
        will-change: transform;
    }
    .auth-side {
        position: relative;
        overflow: hidden;
        min-height: 470px;
        border-radius: 30px;
        padding: 1.35rem;
        background:
            radial-gradient(circle at top right, rgba(255,255,255,0.16), transparent 26%),
            linear-gradient(145deg, #10382c 0%, #1c6f46 55%, #2cab66 100%);
        box-shadow: var(--shadow);
    }
    .auth-side::after {
        content: "";
        position: absolute;
        right: -55px;
        bottom: -60px;
        width: 220px;
        height: 220px;
        border-radius: 50%;
        background: rgba(255,255,255,0.12);
    }
    .auth-side h1, .auth-side h2, .auth-side h3, .auth-side p, .auth-side li { color: white; }
    .auth-brand {
        display: inline-flex;
        align-items: center;
        gap: 0.7rem;
        padding: 0.55rem 0.9rem;
        border-radius: 999px;
        background: rgba(255,255,255,0.12);
        border: 1px solid rgba(255,255,255,0.14);
        font-weight: 800;
        letter-spacing: 0.03em;
    }
    .auth-copy { position: relative; z-index: 1; margin-top: 0.9rem; max-width: 480px; }
    .auth-copy h1 {
        font-size: clamp(1.95rem, 3vw, 3rem);
        line-height: 0.98;
        margin-bottom: 0.8rem;
    }
    .auth-copy p { font-size: 1rem; color: rgba(255,255,255,0.84); }
    .auth-points { display: grid; gap: 0.75rem; margin-top: 1rem; }
    .auth-point {
        padding: 0.9rem 1rem;
        border-radius: 20px;
        background: rgba(255,255,255,0.12);
        border: 1px solid rgba(255,255,255,0.12);
    }
    .auth-point b { display: block; color: white; margin-bottom: 0.35rem; }
    .auth-point span { color: rgba(255,255,255,0.8); }
    .auth-form-wrap { display: flex; align-items: flex-start; min-height: auto; }
    .auth-form-card {
        width: 100%;
        background: rgba(255,255,255,0.92);
        border: 1px solid rgba(15, 61, 46, 0.1);
        border-radius: 30px;
        padding: 1.35rem 1.4rem;
        box-shadow: var(--shadow);
    }
    .auth-form-card h2 { margin-bottom: 0.35rem; }
    .auth-form-card p { margin-bottom: 1rem; }
    .auth-muted { color: var(--text-light); font-size: 0.95rem; }
    hr { border-color: rgba(15, 61, 46, 0.08); }
    @media (max-width: 900px) {
        .block-container { padding-top: 0.7rem; padding-left: 1rem; padding-right: 1rem; }
        .hero-shell { padding: 1.35rem; }
        .metric-card, .section-card, .app-form { padding: 1rem; border-radius: 20px; }
        .info-grid { grid-template-columns: 1fr; }
        .welcome-actions { max-width: 100%; }
        .auth-side, .auth-form-card { border-radius: 22px; }
    }
</style>
""",
    unsafe_allow_html=True,
)


def welcome_page():
    st.markdown("<br>", unsafe_allow_html=True)
    with st.container():
        st.markdown(
            """
        <div class="welcome-container hero-shell" data-gsap-hero data-gsap-parallax>
            <div class="hero-kicker">Circular Logistics Platform</div>
            <h1 style='margin-bottom: 10px;'>EcoRoute AI</h1>
            <p style='font-size: 1.08rem; max-width: 680px; margin: 0 auto 28px auto; color: rgba(255,255,255,0.88);'>
                Smarter pickup scheduling, AI-assisted waste reporting, and greener reverse logistics for e-commerce packaging.
            </p>
            <div class="carousel-strip">
                <div class="carousel-track">
                    <div class="carousel-slide"><b>Fast Reporting</b><span>Capture, classify, and request collection in minutes.</span></div>
                    <div class="carousel-slide"><b>Live Tracking</b><span>Stay updated from request to pickup completion.</span></div>
                    <div class="carousel-slide"><b>Green Rewards</b><span>Turn eco-friendly actions into redeemable credits.</span></div>
                    <div class="carousel-slide"><b>Cleaner Address AI</b><span>Messy local addresses get standardized before they are saved.</span></div>
                    <div class="carousel-slide"><b>Fast Reporting</b><span>Capture, classify, and request collection in minutes.</span></div>
                    <div class="carousel-slide"><b>Live Tracking</b><span>Stay updated from request to pickup completion.</span></div>
                    <div class="carousel-slide"><b>Green Rewards</b><span>Turn eco-friendly actions into redeemable credits.</span></div>
                    <div class="carousel-slide"><b>Cleaner Address AI</b><span>Messy local addresses get standardized before they are saved.</span></div>
                </div>
            </div>
        </div>
        """,
            unsafe_allow_html=True,
        )

        st.markdown("<div class='welcome-actions' data-gsap-reveal>", unsafe_allow_html=True)
        c1, c2, c3, c4 = st.columns([1, 1, 1, 1])
        with c2:
            if st.button("Login", type="primary", use_container_width=True):
                st.session_state.auth_mode = "login"
                st.rerun()
        with c3:
            if st.button("Sign Up", type="secondary", use_container_width=True):
                st.session_state.auth_mode = "signup"
                st.rerun()
        st.markdown("</div>", unsafe_allow_html=True)

        st.markdown(
            """
            <div class="info-section" data-gsap-reveal>
                <span class="eyebrow">About The Project</span>
                <h2>What EcoRoute AI is</h2>
                <p class="info-lead">
                    EcoRoute AI is a reverse-logistics platform for e-commerce packaging waste. It connects residents who want easy waste pickup
                    with admins who need cleaner operations, smarter reporting, and better sustainability tracking.
                </p>
            </div>
            """,
            unsafe_allow_html=True,
        )
        st.markdown(
            """
            <div class="info-grid" data-gsap-reveal>
                <div class="metric-card" data-gsap-parallax>
                    <span class="eyebrow">Why Use It</span>
                    <h3>Make recycling easier</h3>
                    <p>Instead of confusing disposal flows, users can report packaging waste, schedule a pickup, and follow progress in one place.</p>
                </div>
                <div class="metric-card" data-gsap-parallax>
                    <span class="eyebrow">How It Helps</span>
                    <h3>Improve collection quality</h3>
                    <p>The system improves messy local addresses, supports waste analysis, and makes collection workflows easier to manage.</p>
                </div>
                <div class="metric-card" data-gsap-parallax>
                    <span class="eyebrow">What You Get</span>
                    <h3>Rewards plus visibility</h3>
                    <p>Residents earn green credits while admins get dashboards, analytics, and a clearer view of packaging waste activity.</p>
                </div>
            </div>
            """,
            unsafe_allow_html=True,
        )

        st.markdown(
            """
            <div class="info-section" data-gsap-reveal>
                <span class="eyebrow">How To Use</span>
                <h2>Simple project flow</h2>
            </div>
            """,
            unsafe_allow_html=True,
        )
        st.markdown(
            """
            <div class="feature-stack">
                <div class="timeline-step" data-gsap-reveal>
                    <div class="timeline-index">1</div>
                    <div>
                        <h3 style="margin:0 0 0.35rem 0;">Create an account or log in</h3>
                        <p style="margin:0;">Residents can sign up and start reporting packaging waste. Admins can log in to manage waste reports and monitor operations.</p>
                    </div>
                </div>
                <div class="timeline-step" data-gsap-reveal>
                    <div class="timeline-index">2</div>
                    <div>
                        <h3 style="margin:0 0 0.35rem 0;">Report waste or schedule a pickup</h3>
                        <p style="margin:0;">Upload an image, enter a landmark or local messy address, and let the system standardize the location before saving it.</p>
                    </div>
                </div>
                <div class="timeline-step" data-gsap-reveal>
                    <div class="timeline-index">3</div>
                    <div>
                        <h3 style="margin:0 0 0.35rem 0;">Track progress and collect rewards</h3>
                        <p style="margin:0;">Users can follow collection status, receive updates, and earn green credits that can later be redeemed in the marketplace.</p>
                    </div>
                </div>
            </div>
            """,
            unsafe_allow_html=True,
        )

        st.markdown(
            """
            <div class="info-section" data-gsap-reveal>
                <span class="eyebrow">Project Value</span>
                <h2>Why this project matters</h2>
                <p class="info-lead">
                    E-commerce packaging waste is increasing fast, but collection and recovery systems are often disconnected. EcoRoute AI brings reporting,
                    scheduling, tracking, and incentives into one experience so sustainable action becomes easier and more practical.
                </p>
            </div>
            """,
            unsafe_allow_html=True,
        )
        inject_welcome_gsap()


def inject_welcome_gsap():
    components.html(
        """
        <script src="https://cdn.jsdelivr.net/npm/gsap@3.12.5/dist/gsap.min.js"></script>
        <script src="https://cdn.jsdelivr.net/npm/gsap@3.12.5/dist/ScrollTrigger.min.js"></script>
        <script>
        const boot = () => {
          const hostDoc = window.parent.document;
          if (!hostDoc) return;
          const run = () => {
            if (!window.gsap || !window.ScrollTrigger) return;
            gsap.registerPlugin(ScrollTrigger);

            const hero = hostDoc.querySelector("[data-gsap-hero]");
            if (hero && !hero.dataset.gsapBound) {
              hero.dataset.gsapBound = "1";
              gsap.to(hero, {
                opacity: 1,
                y: 0,
                duration: 0.9,
                ease: "power3.out"
              });
              gsap.to(hero, {
                yPercent: -10,
                ease: "none",
                scrollTrigger: {
                  trigger: hero,
                  start: "top top",
                  end: "bottom top",
                  scrub: true
                }
              });
            }

            hostDoc.querySelectorAll("[data-gsap-reveal]").forEach((el, index) => {
              if (el.dataset.gsapBound) return;
              el.dataset.gsapBound = "1";
              gsap.to(el, {
                opacity: 1,
                y: 0,
                scale: 1,
                duration: 0.8,
                delay: index * 0.04,
                ease: "power3.out",
                scrollTrigger: {
                  trigger: el,
                  start: "top 86%",
                  toggleActions: "play none none reverse"
                }
              });
            });

            hostDoc.querySelectorAll("[data-gsap-parallax]").forEach((el) => {
              if (el.dataset.gsapParallax) return;
              el.dataset.gsapParallax = "1";
              gsap.to(el, {
                yPercent: -8,
                ease: "none",
                scrollTrigger: {
                  trigger: el,
                  start: "top bottom",
                  end: "bottom top",
                  scrub: true
                }
              });
            });

            ScrollTrigger.refresh();
          };

          if (window.gsap && window.ScrollTrigger) {
            run();
          } else {
            let tries = 0;
            const timer = setInterval(() => {
              tries += 1;
              if ((window.gsap && window.ScrollTrigger) || tries > 40) {
                clearInterval(timer);
                run();
              }
            }, 200);
          }
        };
        boot();
        </script>
        """,
        height=0,
        width=0,
    )


def render_auth_side(mode: str):
    if mode == "login":
        title = "Welcome back to cleaner collections."
        subtitle = "Sign in to track pickups, review your green credits, and continue reporting packaging waste with a smoother flow."
        points = [
            ("Track requests", "Follow every waste report from submission to pickup completion."),
            ("See rewards", "Watch your green credits grow as collections are completed."),
            ("Use AI cleanup", "Messy addresses are standardized before they are stored."),
        ]
    else:
        title = "Create your account and start greener routines."
        subtitle = "Join EcoRoute AI to schedule pickups, report packaging waste quickly, and turn sustainable actions into rewards."
        points = [
            ("Quick onboarding", "Create an account in a few fields and get to your dashboard fast."),
            ("Resident or admin", "Choose the role that fits how you'll use the platform."),
            ("Mobile-friendly flow", "The layout scales better across laptop and smaller screens."),
        ]

    points_html = "".join(f"<div class='auth-point'><b>{h}</b><span>{b}</span></div>" for h, b in points)
    st.markdown(
        f"""
        <div class="auth-side">
            <div class="auth-brand">♻️ EcoRoute AI</div>
            <div class="auth-copy">
                <div class="hero-kicker">Circular logistics platform</div>
                <h1>{title}</h1>
                <p>{subtitle}</p>
                <div class="auth-points">{points_html}</div>
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )


def login_page():
    left, right = st.columns([0.95, 1.05], gap="large")
    with left:
        render_auth_side("login")
    with right:
        st.markdown("<div class='auth-form-wrap'><div class='auth-form-card'>", unsafe_allow_html=True)
        st.markdown("<h2>Login to EcoRoute</h2><p class='auth-muted'>Access your dashboard, pickups, and sustainability rewards.</p>", unsafe_allow_html=True)
        with st.form("login_form"):
            email = st.text_input("Email Address", placeholder="e.g. resident@ecoroute.com", autocomplete="email")
            password = st.text_input("Password", type="password", autocomplete="current-password")
            submitted = st.form_submit_button("Log In", use_container_width=True)
            if submitted:
                if not email or not password:
                    st.error("Please fill in all fields.")
                else:
                    user = database.authenticate_user(email, password)
                    if user:
                        st.session_state.logged_in = True
                        st.session_state.user = user
                        st.session_state.current_page = "resident_dashboard" if user["role"] == "Resident" else "admin_dashboard"
                        st.rerun()
                    else:
                        st.error("Invalid credentials.")
        if st.button("← Back to Welcome", key="back_login", type="secondary", use_container_width=True):
            st.session_state.auth_mode = "welcome"
            st.rerun()
        st.markdown("</div></div>", unsafe_allow_html=True)


def signup_page():
    left, right = st.columns([0.95, 1.05], gap="large")
    with left:
        render_auth_side("signup")
    with right:
        st.markdown("<div class='auth-form-wrap'><div class='auth-form-card'>", unsafe_allow_html=True)
        st.markdown("<h2>Create an Account</h2><p class='auth-muted'>Set up your EcoRoute profile and start using the platform in minutes.</p>", unsafe_allow_html=True)
        with st.form("signup_form"):
            name = st.text_input("Full Name", autocomplete="name")
            email = st.text_input("Email Address", autocomplete="email")
            password = st.text_input("Password", type="password", autocomplete="new-password")
            confirm_password = st.text_input("Confirm Password", type="password", autocomplete="new-password")
            role = st.selectbox("Role Selection", ["Resident", "Admin"])
            submitted = st.form_submit_button("Create Account", use_container_width=True)
            if submitted:
                if not name or not email or not password:
                    st.error("Please fill in all fields.")
                elif password != confirm_password:
                    st.error("Passwords do not match.")
                else:
                    success = database.create_user(name, email, password, role)
                    if success:
                        st.success("Account created successfully! Please login.")
                        st.session_state.auth_mode = "login"
                    else:
                        st.error("Email is already registered.")
        if st.button("← Back to Welcome", key="back_signup", type="secondary", use_container_width=True):
            st.session_state.auth_mode = "welcome"
            st.rerun()
        st.markdown("</div></div>", unsafe_allow_html=True)


def main_app():
    user = database.get_user_by_id(st.session_state.user["user_id"])
    st.session_state.user = user
    role = user["role"]

    st.sidebar.markdown("<h2 style='color: #f7fff9; margin-bottom: 0px;'>♻️ EcoRoute AI</h2>", unsafe_allow_html=True)
    st.sidebar.markdown(
        "<p style='font-size: 0.85em; font-weight: 500; margin-top: 0px; color: rgba(237,247,241,0.78);'>Sustainable reverse logistics for packaging waste</p>",
        unsafe_allow_html=True,
    )
    st.sidebar.markdown("---")
    st.sidebar.markdown(f"**Name:** {user['name']}<br>**Role:** {role}", unsafe_allow_html=True)
    if role == "Resident":
        st.sidebar.markdown(
            f"**🌱 Green Credits:** <span style='color: #b6f1c7; font-weight: bold;'>{user['green_credits']}</span>",
            unsafe_allow_html=True,
        )

    if role == "Resident":
        pages = {
            "Home Dashboard": "resident_dashboard",
            "Schedule Pickup": "schedule_pickup",
            "Report Waste": "report_waste",
            "Eco Marketplace": "marketplace",
            "My Pickups": "my_pickups",
            "My Orders": "my_orders",
        }
    else:
        pages = {
            "Home Dashboard": "admin_dashboard",
            "Waste Reports": "waste_reports",
            "Analytics": "analytics",
            "Waste Heatmap": "heatmap",
        }

    page_names = list(pages.keys())
    current_page_name = next((name for name, value in pages.items() if value == st.session_state.get("current_page")), page_names[0])
    selected_page_name = st.sidebar.radio("Navigation", page_names, index=page_names.index(current_page_name))
    selected_module = pages[selected_page_name]

    if selected_module != st.session_state.get("current_page"):
        st.session_state.current_page = selected_module
        st.rerun()

    st.sidebar.markdown("---")
    if st.sidebar.button("Logout", use_container_width=True):
        st.session_state.clear()
        st.rerun()

    if selected_module == "resident_dashboard":
        import resident_dashboard
        resident_dashboard.render()
    elif selected_module == "schedule_pickup":
        import schedule_pickup
        schedule_pickup.render()
    elif selected_module == "report_waste":
        import report_waste
        report_waste.render()
    elif selected_module == "marketplace":
        import marketplace
        marketplace.render()
    elif selected_module == "my_pickups":
        import my_pickups
        my_pickups.render()
    elif selected_module == "my_orders":
        import my_orders
        my_orders.render()
    elif selected_module == "admin_dashboard":
        import admin_dashboard
        admin_dashboard.render()
    elif selected_module == "waste_reports":
        import waste_reports
        waste_reports.render()
    elif selected_module == "analytics":
        import analytics
        analytics.render()
    elif selected_module == "heatmap":
        import heatmap
        heatmap.render()


def main():
    if "logged_in" not in st.session_state:
        st.session_state.logged_in = False
    if "auth_mode" not in st.session_state:
        st.session_state.auth_mode = "welcome"

    if not st.session_state.logged_in:
        if st.session_state.auth_mode == "welcome":
            welcome_page()
        elif st.session_state.auth_mode == "login":
            login_page()
        elif st.session_state.auth_mode == "signup":
            signup_page()
    else:
        main_app()


if __name__ == "__main__":
    main()
