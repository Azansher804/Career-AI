# modules/ui.py - Shared UI Components and Helpers for CareerAI
# Purpose: Provides consistent styling, auth guard, navigation, and headers across all pages

import os
import sys
import streamlit as st

# Ensure project root is in sys.path
PROJECT_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if PROJECT_ROOT not in sys.path:
    sys.path.insert(0, PROJECT_ROOT)


def load_custom_css():
    """Load custom CSS styling from assets/style.css."""
    css_path = os.path.join(PROJECT_ROOT, "assets", "style.css")
    if os.path.exists(css_path):
        with open(css_path, "r", encoding="utf-8") as f:
            css_content = f.read()
        st.markdown(f"<style>{css_content}</style>", unsafe_allow_html=True)


def init_session_state():
    """Initialize Streamlit session state variables across all pages."""
    defaults = {
        "logged_in": False,
        "user_id": None,
        "username": None,
        "full_name": None,
        "career_interest": None,
        "career_selection": None,
        "assessment_completed": False,
        "assessment_step": 0,
        "user_responses": [None] * 6,
        "analysis": None,
        "recommendations": [],
        "feedback": "",
        "reassessment_reason": None,
        "groq_chat_open": False,
    }
    for key, value in defaults.items():
        if key not in st.session_state:
            st.session_state[key] = value


def require_auth():
    """Ensure student is authenticated; redirect to welcome page if not."""
    if not st.session_state.get("logged_in") or not st.session_state.get("username"):
        st.session_state.logged_in = False
        st.session_state.user_id = None
        st.session_state.username = None
        st.rerun()
        st.stop()


def render_navbar():
    """Render a clean top header with branding and session status."""
    col1, col2 = st.columns([3, 2])
    with col1:
        st.markdown(
"""<div style="display: flex; align-items: center; gap: 0.6rem; margin-bottom: 0.75rem;">
<span style="font-size: 1.6rem;">🎓</span>
<span style="font-size: 1.35rem; font-weight: 800; color: #0F172A; letter-spacing: -0.02em;">
Career<span style="color: #059669;">AI</span>
</span>
<span style="background: rgba(16, 185, 129, 0.12); color: #065F46; border: 1px solid rgba(16, 185, 129, 0.3); 
border-radius: 9999px; font-size: 0.72rem; font-weight: 700; padding: 2px 9px; margin-left: 0.25rem;">
PAKISTAN
</span>
</div>""",
            unsafe_allow_html=True
        )
    with col2:
        if st.session_state.get("logged_in") and st.session_state.get("username"):
            user = st.session_state.get("username", "Student")
            st.markdown(
f"""<div style="text-align: right; padding-top: 0.25rem;">
<span style="color: #64748B; font-size: 0.85rem;">Logged in: </span>
<strong style="color: #0F172A; font-size: 0.88rem;">👤 {user}</strong>
</div>""",
                unsafe_allow_html=True
            )
        else:
            st.markdown(
"""<div style="text-align: right; padding-top: 0.25rem;">
<span style="color: #64748B; font-size: 0.85rem;">🎓 Student Guidance Portal</span>
</div>""",
                unsafe_allow_html=True
            )


def render_footer():
    """Render a clean, professional educational footer."""
    st.markdown(
"""<div style="margin-top: 3.5rem; padding: 1.75rem 1rem 1rem 1rem; border-top: 1px solid rgba(226, 232, 240, 0.8); text-align: center;">
<div style="display: flex; justify-content: center; align-items: center; gap: 1.5rem; flex-wrap: wrap; margin-bottom: 0.75rem;">
<span style="font-weight: 700; color: #0F172A; font-size: 0.95rem;">🎓 CareerAI Pakistan</span>
<span style="color: #94A3B8;">•</span>
<span style="color: #64748B; font-size: 0.85rem;">Higher Education Commission (HEC) Aligned</span>
<span style="color: #94A3B8;">•</span>
<span style="color: #64748B; font-size: 0.85rem;">FSc / Matric / A-Level Guidance</span>
<span style="color: #94A3B8;">•</span>
<span style="color: #64748B; font-size: 0.85rem;">26 Top Pakistani Universities</span>
</div>
<p style="font-size: 0.78rem; color: #94A3B8; margin-bottom: 0;">
© 2026 CareerAI. Dedicated to empowering the next generation of Pakistani engineers, doctors, and innovators.
</p>
</div>""",
        unsafe_allow_html=True
    )
