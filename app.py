# app.py — CareerAI Application Router & Navigation Controller
# Purpose: Enforces strict navigation flow between unauthenticated visitor experience and authenticated student workspace

import os
import sys
import streamlit as st

# Ensure project root is in sys.path
PROJECT_ROOT = os.path.dirname(os.path.abspath(__file__))
if PROJECT_ROOT not in sys.path:
    sys.path.insert(0, PROJECT_ROOT)

import database
from modules import ui
from modules import chat_widget

# Configure global page appearance
st.set_page_config(
    page_title="CareerAI — Student Career Guidance Pakistan",
    page_icon="🎓",
    layout="wide"
)

# Initialize database
database.init_db()

# Load custom styling and session state
ui.load_custom_css()
ui.init_session_state()

is_authenticated = bool(st.session_state.get("logged_in") and st.session_state.get("username"))

if not is_authenticated:
    # --------------------------------------------------------------------------
    # Unauthenticated Visitor Experience:
    # Navigation position is 'hidden' so visitors see ONLY the Welcome page
    # with Get Started leading to dedicated Login/Register pages.
    # --------------------------------------------------------------------------
    unauthenticated_pages = [
        st.Page("pages/welcome.py", title="CareerAI", icon="🎓", default=True),
        st.Page("pages/login.py", title="Sign In", icon="🔐"),
        st.Page("pages/register.py", title="Create Account", icon="📝"),
    ]
    pg = st.navigation(unauthenticated_pages, position="hidden")
else:
    # --------------------------------------------------------------------------
    # Authenticated Student Workspace:
    # Sidebar navigation displays the internal student tools and status.
    # --------------------------------------------------------------------------
    with st.sidebar:
        st.markdown(
"""<div class="sidebar-brand">
<div class="sidebar-brand-title">
🎓 Career<span class="emerald">AI</span>
</div>
<div class="sidebar-brand-subtitle">Pakistan Student Portal</div>
</div>""",
            unsafe_allow_html=True
        )
        
        username = st.session_state.get("username", "Student")
        st.markdown(
f"""<div class="sidebar-user-card">
<div class="sidebar-user-name">👤 {username}</div>
<div class="sidebar-user-status">● Active Session</div>
</div>""",
            unsafe_allow_html=True
        )
        
        if st.button("Sign Out", key="app_sidebar_signout_btn", use_container_width=True):
            st.session_state.logged_in = False
            st.session_state.user_id = None
            st.session_state.username = None
            st.session_state.assessment_completed = False
            st.session_state.analysis = None
            st.session_state.recommendations = []
            st.session_state.feedback = ""
            st.rerun()

        st.markdown("<hr style='margin: 1rem 0; border: none; border-top: 1px solid rgba(226, 232, 240, 0.7);' />", unsafe_allow_html=True)

    authenticated_pages = [
        st.Page("pages/dashboard.py", title="Dashboard", icon="📊", default=True),
        st.Page("pages/career_selection.py", title="Career Selection", icon="🧭"),
        st.Page("pages/assessment.py", title="Career Assessment", icon="📝"),
        st.Page("pages/results.py", title="Career Results", icon="🎯"),
        st.Page("pages/reassessment.py", title="Reassessment", icon="🔄"),
        st.Page("pages/university_directory.py", title="University Discovery", icon="🏛️"),
        st.Page("pages/assessment_history.py", title="Assessment History", icon="📜"),
        st.Page("pages/account.py", title="Account Profile", icon="👤"),
    ]
    pg = st.navigation(authenticated_pages, position="sidebar")

# Render floating Groq AI assistant chat bubble across all pages
chat_widget.render_floating_chat()

# Execute active page
pg.run()
