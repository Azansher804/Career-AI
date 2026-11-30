# pages/login.py — CareerAI Student Login Page
# Purpose: Dedicated login screen replacing the landing page with glassmorphism design and clean auth

import os
import sys
import streamlit as st

# Ensure project root is in sys.path
PROJECT_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if PROJECT_ROOT not in sys.path:
    sys.path.insert(0, PROJECT_ROOT)

import database
from modules import ui

# Safe page config
try:
    st.set_page_config(
        page_title="CareerAI — Student Sign In",
        page_icon="🔐",
        layout="centered"
    )
except Exception:
    pass

# Apply styling and state
ui.load_custom_css()
ui.init_session_state()

# Top Navbar
ui.render_navbar()

# If already authenticated
if st.session_state.get("logged_in") and st.session_state.get("username"):
    st.info("You are already signed in.")
    if st.button("Go to Dashboard", type="primary"):
        st.rerun()
    st.stop()

# Return to Welcome Page Row
st.markdown('<div style="margin-bottom: 1.25rem;">', unsafe_allow_html=True)
if st.button("← Return to Welcome Page", key="login_back_to_welcome_btn", type="secondary"):
    st.switch_page("pages/welcome.py")
st.markdown('</div>', unsafe_allow_html=True)

# Glassmorphism Login Card
st.markdown(
"""<div class="glass-card" style="max-width: 520px; margin: 0 auto 2rem auto; padding: 2.5rem 2.25rem; text-align: center;">
<div style="display: inline-flex; align-items: center; justify-content: center; width: 60px; height: 60px; 
background: linear-gradient(135deg, rgba(16, 185, 129, 0.15), rgba(5, 150, 105, 0.25)); 
border-radius: 16px; font-size: 1.85rem; margin-bottom: 1rem; border: 1px solid rgba(16, 185, 129, 0.35);
box-shadow: 0 4px 14px rgba(16, 185, 129, 0.18);">
🔐
</div>
<h2 style="margin-bottom: 0.35rem; font-size: 1.75rem; font-weight: 700; color: #0F172A;">Sign In to CareerAI</h2>
<p style="color: #64748B; font-size: 0.95rem; margin-bottom: 0;">
Access your personalized student dashboard, career assessment, and university guidance.
</p>
</div>""",
    unsafe_allow_html=True
)

# Login Form Container
form_col1, form_col2, form_col3 = st.columns([1, 4, 1])
with form_col2:
    with st.form("student_login_form"):
        username = st.text_input(
            "Username or Student Handle",
            placeholder="e.g. ahmad_ali",
            key="login_username"
        )
        
        show_password = st.checkbox("Show password", key="login_show_pwd")
        password = st.text_input(
            "Password",
            type="text" if show_password else "password",
            placeholder="Enter your account password",
            key="login_password"
        )
        
        st.write("")
        submit_btn = st.form_submit_button("Sign In to Account", type="primary", use_container_width=True)
        
        if submit_btn:
            clean_username = username.strip() if username else ""
            if not clean_username or not password:
                st.error("Please enter both your username and password.")
            else:
                user_id = database.authenticate_user(clean_username, password)
                if user_id:
                    st.session_state.logged_in = True
                    st.session_state.user_id = user_id
                    st.session_state.username = clean_username
                    st.toast(f"Welcome back, {clean_username}!", icon="🎉")
                    st.rerun()
                else:
                    st.error("Incorrect username or password. Please verify your credentials and try again.")

# Registration Link Row
st.markdown(
"""<div style="text-align: center; margin-top: 1.5rem; margin-bottom: 0.75rem;">
<span style="color: #64748B; font-size: 0.95rem;">Don't have a CareerAI account yet?</span>
</div>""",
    unsafe_allow_html=True
)

col_reg1, col_reg2, col_reg3 = st.columns([1, 2, 1])
with col_reg2:
    if st.button("Create New Student Account", key="login_to_register_btn", type="secondary", use_container_width=True):
        st.switch_page("pages/register.py")

# Footer
ui.render_footer()
