# pages/account.py — CareerAI Student Account Page
# Purpose: Account overview, student profile, session management, and logout

import os
import sys
import streamlit as st

# Ensure project root is in sys.path
PROJECT_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if PROJECT_ROOT not in sys.path:
    sys.path.insert(0, PROJECT_ROOT)

import database
from modules import ui

# Safe page config (if run standalone)
try:
    st.set_page_config(
        page_title="CareerAI — Student Account",
        page_icon="👤",
        layout="centered"
    )
except Exception:
    pass

# Apply styling and state
ui.load_custom_css()
ui.init_session_state()

# Auth Guard: Must be authenticated
ui.require_auth()

# Top Navbar
ui.render_navbar()

st.markdown(
"""<div style="margin-bottom: 1.5rem;">
<div class="pill-badge pill-emerald" style="margin-bottom: 0.5rem;">STUDENT PROFILE</div>
<h1 style="margin-bottom: 0.35rem;">Account Overview</h1>
<p style="color: #64748B; font-size: 0.98rem; margin-bottom: 0;">
Manage your credentials, session status, and personal preferences.
</p>
</div>""",
    unsafe_allow_html=True
)

username = st.session_state.username
user_id = st.session_state.get("user_id")
past_results = database.get_user_results(user_id) if user_id else []

st.markdown(
f"""<div class="glass-card" style="padding: 2rem; margin-bottom: 1.75rem; border-left: 4px solid var(--emerald-600);">
<div class="card-title">
<span>👤 {username}</span>
<span class="pill-badge pill-emerald">Active Student</span>
</div>
<div class="card-body" style="font-size: 0.95rem; margin-top: 0.75rem;">
<div style="margin-bottom: 0.5rem;"><strong>User ID:</strong> #{user_id}</div>
<div style="margin-bottom: 0.5rem;"><strong>Completed Assessments:</strong> {len(past_results)}</div>
<div style="margin-bottom: 0.5rem;"><strong>Security:</strong> SHA-256 Salted Authentication</div>
<div><strong>System Region:</strong> Pakistan Standard (HEC Aligned)</div>
</div>
</div>""",
    unsafe_allow_html=True
)

col1, col2 = st.columns(2)
with col1:
    if st.button("← Go to Dashboard", key="acc_to_dash_btn", use_container_width=True):
        st.switch_page("pages/dashboard.py")
with col2:
    if st.button("Sign Out of CareerAI", key="acc_signout_btn", type="secondary", use_container_width=True):
        st.session_state.logged_in = False
        st.session_state.user_id = None
        st.session_state.username = None
        st.session_state.assessment_completed = False
        st.session_state.analysis = None
        st.session_state.recommendations = []
        st.session_state.feedback = ""
        st.toast("Signed out successfully.")
        st.switch_page("pages/welcome.py")

# Footer
ui.render_footer()
