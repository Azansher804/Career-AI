# pages/register.py — CareerAI Student Registration Page
# Purpose: Dedicated registration screen replacing the landing page with glassmorphism design and validation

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
        page_title="CareerAI — Student Registration",
        page_icon="📝",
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
if st.button("← Return to Welcome Page", key="reg_back_to_welcome_btn", type="secondary"):
    st.switch_page("pages/welcome.py")
st.markdown('</div>', unsafe_allow_html=True)

# Glassmorphism Register Card
st.markdown(
"""<div class="glass-card" style="max-width: 620px; margin: 0 auto 2rem auto; padding: 2.5rem 2.25rem; text-align: center;">
<div style="display: inline-flex; align-items: center; justify-content: center; width: 60px; height: 60px; 
background: linear-gradient(135deg, rgba(16, 185, 129, 0.15), rgba(5, 150, 105, 0.25)); 
border-radius: 16px; font-size: 1.85rem; margin-bottom: 1rem; border: 1px solid rgba(16, 185, 129, 0.35);
box-shadow: 0 4px 14px rgba(16, 185, 129, 0.18);">
📝
</div>
<h2 style="margin-bottom: 0.35rem; font-size: 1.75rem; font-weight: 700; color: #0F172A;">Create Your Student Account</h2>
<p style="color: #64748B; font-size: 0.95rem; margin-bottom: 0;">
Join CareerAI to unlock your diagnostic career assessment and university roadmaps.
</p>
</div>""",
    unsafe_allow_html=True
)

# Registration Form Container
form_col1, form_col2, form_col3 = st.columns([1, 6, 1])
with form_col2:
    with st.form("student_registration_form"):
        full_name = st.text_input(
            "Full Name",
            placeholder="e.g. Fatima Zahra",
            key="reg_full_name"
        )
        
        col_u, col_e = st.columns(2)
        with col_u:
            reg_username = st.text_input(
                "Choose Username *",
                placeholder="e.g. fatima_z",
                key="reg_username_input"
            )
        with col_e:
            reg_email = st.text_input(
                "Email Address (Optional)",
                placeholder="e.g. student@edu.pk",
                key="reg_email_input"
            )
        
        col_p1, col_p2 = st.columns(2)
        with col_p1:
            reg_password = st.text_input(
                "Password *",
                type="password",
                placeholder="At least 6 characters",
                key="reg_password_input"
            )
        with col_p2:
            reg_password_confirm = st.text_input(
                "Confirm Password *",
                type="password",
                placeholder="Re-enter password",
                key="reg_password_confirm_input"
            )
        
        st.markdown(
"""<div style="font-size: 0.8rem; color: #64748B; margin-top: 0.25rem; margin-bottom: 0.75rem;">
🔒 Passwords are cryptographically salted and hashed using SHA-256.
</div>""",
            unsafe_allow_html=True
        )
        
        submit_btn = st.form_submit_button("Create Account & Access Dashboard", type="primary", use_container_width=True)
        
        if submit_btn:
            u_clean = reg_username.strip() if reg_username else ""
            p_val = reg_password if reg_password else ""
            p_conf = reg_password_confirm if reg_password_confirm else ""
            e_clean = reg_email.strip() if reg_email else None
            
            if not u_clean or not p_val:
                st.error("Username and password are required fields.")
            elif len(u_clean) < 3:
                st.error("Username must be at least 3 characters long.")
            elif len(p_val) < 6:
                st.error("Password must be at least 6 characters long.")
            elif p_val != p_conf:
                st.error("Passwords do not match. Please re-enter them carefully.")
            else:
                user_id = database.register_user(u_clean, p_val, e_clean)
                if user_id:
                    st.session_state.logged_in = True
                    st.session_state.user_id = user_id
                    st.session_state.username = u_clean
                    st.session_state.full_name = full_name.strip() if full_name else u_clean
                    st.toast("Account created successfully! Welcome to CareerAI.", icon="🎉")
                    st.rerun()
                else:
                    st.error(f"The username '{u_clean}' is already registered. Please choose another username.")

# Login Link Row
st.markdown(
"""<div style="text-align: center; margin-top: 1.5rem; margin-bottom: 0.75rem;">
<span style="color: #64748B; font-size: 0.95rem;">Already registered with CareerAI?</span>
</div>""",
    unsafe_allow_html=True
)

col_log1, col_log2, col_log3 = st.columns([1, 2, 1])
with col_log2:
    if st.button("Sign In to Existing Account", key="reg_to_login_btn", type="secondary", use_container_width=True):
        st.switch_page("pages/login.py")

# Footer
ui.render_footer()
