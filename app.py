import streamlit as st
from database.connection import init_db
from auth.auth_ui import render_login_page, render_signup_page, render_forgot_password_page
from dashboard.dashboard_ui import render_dashboard
from dashboard.screening_ui import render_screening
from dashboard.candidates_ui import render_candidates
from dashboard.analytics_ui import render_analytics
from dashboard.reports_ui import render_reports
from dashboard.settings_ui import render_settings
from styles import apply_styles

# 1. Initialize Database Schema on Startup
init_db()

# 2. Page Configuration
st.set_page_config(
    page_title="HirePilot | AI-Powered Resume Intelligence Platform",
    page_icon="💼",
    layout="wide",
    initial_sidebar_state="expanded"
)

# 3. Initialize Session States before Widgets
if 'authenticated_user' not in st.session_state:
    st.session_state.authenticated_user = None
if 'auth_mode' not in st.session_state:
    st.session_state.auth_mode = "Landing"
if 'current_tab' not in st.session_state:
    st.session_state.current_tab = "Dashboard"
if 'uploaded_resumes' not in st.session_state:
    st.session_state.uploaded_resumes = []
if 'active_job_id' not in st.session_state:
    st.session_state.active_job_id = None
if 'w_skills' not in st.session_state:
    st.session_state.w_skills = 40
if 'w_exp' not in st.session_state:
    st.session_state.w_exp = 25
if 'w_edu' not in st.session_state:
    st.session_state.w_edu = 15
if 'w_proj' not in st.session_state:
    st.session_state.w_proj = 10
if 'w_cert' not in st.session_state:
    st.session_state.w_cert = 5
if 'w_sim' not in st.session_state:
    st.session_state.w_sim = 5
if 'reports_count' not in st.session_state:
    st.session_state.reports_count = 12

# 4. Apply Custom Styles (Light Mode for Premium SaaS Visual Aesthetic)
apply_styles(dark_mode=False, authenticated=st.session_state.authenticated_user is not None)

# 5. Route Authentication Guards
if st.session_state.authenticated_user is None:
    if st.session_state.auth_mode == "Landing":
        from auth.landing_ui import render_landing_page
        render_landing_page()
    elif st.session_state.auth_mode == "Login":
        render_login_page()
    elif st.session_state.auth_mode == "SignUp":
        render_signup_page()
    elif st.session_state.auth_mode == "ForgotPassword":
        render_forgot_password_page()
    st.stop()

# 6. Sidebar Navigation (Authenticated Users Only)
user = st.session_state.authenticated_user

with st.sidebar:
    # Branding Header with Rocket Icon
    st.markdown("""
    <div style="display: flex; align-items: center; gap: 12px; margin-bottom: 25px;">
        <span style="font-size: 2.2rem; filter: drop-shadow(0 0 8px #4F46E5);">🚀</span>
        <div>
            <h2 style="font-size: 1.4rem; font-weight: 700; margin: 0; color: #111827; letter-spacing: -0.03em;">HirePilot</h2>
            <p style="font-size: 0.72rem; color: #6B7280; margin: 0; font-weight: 500;">AI-Powered Resume Intelligence</p>
        </div>
    </div>
    """, unsafe_allow_html=True)
    
    # Left-hand vertical menu with dynamic key to prevent StreamlitAPIException and sync issues
    options = ["Dashboard", "Resume Screening", "Candidates", "Analytics", "Reports", "Settings"]
    try:
        default_idx = options.index(st.session_state.current_tab)
    except ValueError:
        default_idx = 0

    selected_tab = st.radio(
        "Navigation",
        options=options,
        index=default_idx,
        key=f"nav_radio_{st.session_state.current_tab}",
        label_visibility="collapsed"
    )
    
    if selected_tab != st.session_state.current_tab:
        st.session_state.current_tab = selected_tab
        st.rerun()
    
    # QUICK ACTIONS Section
    st.markdown("<p style='font-size:0.7rem; text-transform:uppercase; font-weight:700; letter-spacing:0.08em; color:#64748B; margin-top:25px; margin-bottom:10px;'>Quick Actions</p>", unsafe_allow_html=True)
    
    if st.button("📁 New Requisition Context", use_container_width=True, key="qa_new_requisition"):
        st.session_state.current_tab = "Resume Screening"
        st.rerun()
    if st.button("📄 Upload Candidate Resumes", use_container_width=True, key="qa_upload_resumes"):
        st.session_state.current_tab = "Resume Screening"
        st.rerun()
        
    st.markdown("---")
    
    # Logout action
    if st.button("🚪 Log Out", use_container_width=True, key="logout_button"):
        st.session_state.authenticated_user = None
        st.session_state.auth_mode = "Login"
        st.session_state.current_tab = "Dashboard"
        st.toast("Logged out successfully.", icon="👋")
        st.rerun()

# 7. Main Panel Top Bar (Real Authenticated User Details only)
col_t1, col_t2 = st.columns([3, 1])
with col_t1:
    st.markdown(f"<p style='font-size: 0.85rem; color: #6B7280; margin: 0;'>Active workspace: <strong style='color: #111827;'>{st.session_state.current_tab}</strong></p>", unsafe_allow_html=True)
with col_t2:
    display_name = user.full_name if getattr(user, 'full_name', None) else user.email
    st.markdown(f"""
    <div style="display: flex; align-items: center; justify-content: flex-end; gap: 12px; padding-top: 2px;">
        <span style="font-size: 1.1rem; cursor: pointer; color: #6B7280;">🔔</span>
        <div style="display: flex; align-items: center; gap: 8px;">
            <div style="width: 28px; height: 28px; border-radius: 50%; background: linear-gradient(135deg, #4F46E5 0%, #7C3AED 100%); display: flex; align-items: center; justify-content: center; font-weight: bold; color: white; font-size: 0.8rem;">
                {display_name[0].upper()}
            </div>
            <div style="line-height: 1.1;">
                <div style="font-size: 0.76rem; font-weight: 600; color: #111827;">{display_name}</div>
                <div style="font-size: 0.65rem; color: #6B7280; font-weight: 500;">{user.role}</div>
            </div>
        </div>
    </div>
    """, unsafe_allow_html=True)

st.markdown("<div style='margin-bottom: 25px;'></div>", unsafe_allow_html=True)

# 8. Main Tab Routing Workspace
try:
    if st.session_state.current_tab == "Dashboard":
        render_dashboard()
    elif st.session_state.current_tab == "Resume Screening":
        render_screening()
    elif st.session_state.current_tab == "Candidates":
        render_candidates()
    elif st.session_state.current_tab == "Analytics":
        render_analytics()
    elif st.session_state.current_tab == "Reports":
        render_reports()
    elif st.session_state.current_tab == "Settings":
        render_settings()
except Exception as e:
    st.error(f"An error occurred loading the workspace component: {e}")
    st.exception(e)
