# pages/dashboard.py — CareerAI Student Dashboard
# Purpose: Central desktop-first student workspace connecting assessment, exploration, and history

import os
import sys
import ast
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
        page_title="CareerAI — Student Dashboard",
        page_icon="📊",
        layout="wide"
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

username = st.session_state.get("username", "Student")
full_name = st.session_state.get("full_name") or username
user_id = st.session_state.get("user_id")

# Fetch user's previous assessment records
past_results = database.get_user_results(user_id) if user_id else []

# Header & Personalized Greeting
st.markdown(
f"""<div style="margin-bottom: 1.75rem;">
<div class="pill-badge pill-emerald" style="margin-bottom: 0.5rem;">STUDENT WORKSPACE</div>
<h1 style="margin-bottom: 0.35rem;">Welcome back, {full_name}! 👋</h1>
<p style="color: #64748B; font-size: 1rem; margin-bottom: 0;">
Track your diagnostic assessments, explore Pakistani career pathways, and connect with universities.
</p>
</div>""",
    unsafe_allow_html=True
)

# Top Summary Stats Row (Desktop 3-Column Glass Metric Cards)
if past_results:
    latest = past_results[0]
    dominant_field = latest["career_interest"]
    date_str = latest["created_at"]
    
    try:
        scores_data = ast.literal_eval(latest["scores"]) if latest["scores"] else {}
    except Exception:
        scores_data = {}
    
    cs_score = scores_data.get("cs_percentage", 0)
    med_score = scores_data.get("medical_percentage", 0)
    both_score = scores_data.get("both_percentage", 0)

    # Latest Assessment Glass Banner
    st.markdown(
f"""<div class="glass-card highlight" style="margin-bottom: 2rem; border-left: 4px solid #059669;">
<div class="card-title">
<span>🎯 Latest Diagnostic: <strong style="color: #0F172A;">{dominant_field}</strong></span>
<span class="pill-badge pill-navy">Completed: {date_str}</span>
</div>
<div class="card-body" style="margin-top: 0.5rem;">
Your latest assessment indicates a primary affinity towards <strong>{dominant_field}</strong>.
Review your calculated compatibility breakdown:
</div>
<div style="display: flex; gap: 1rem; flex-wrap: wrap; margin-top: 1rem;">
<span class="salary-tag">💻 Computer Science: {cs_score}%</span>
<span class="salary-tag">🩺 Medical & Health: {med_score}%</span>
<span class="salary-tag">🧬 Interdisciplinary: {both_score}%</span>
</div>
</div>""",
        unsafe_allow_html=True
    )
else:
    st.markdown(
"""<div class="callout-emerald" style="margin-bottom: 2rem;">
<div style="display: flex; align-items: center; gap: 0.75rem;">
<span style="font-size: 1.5rem;">🚀</span>
<div>
<strong style="font-size: 1rem; color: #065F46;">New to CareerAI?</strong>
<p style="margin: 0.2rem 0 0 0; color: #047857; font-size: 0.92rem;">
Take the 6-question career diagnostic to unlock your personalized pathway recommendations and matched Pakistani universities.
</p>
</div>
</div>
</div>""",
        unsafe_allow_html=True
    )

# 3 Core Action Cards (Desktop Multi-Column Grid)
st.markdown("### 📌 Action Center")
col1, col2, col3 = st.columns(3, gap="large")

with col1:
    st.markdown(
"""<div class="feature-card">
<div class="feature-icon">📝</div>
<div class="feature-title">Career Assessment</div>
<div class="feature-desc">
Take our focused 6-question diagnostic quiz evaluating your problem-solving style, preferred subjects, and career vision.
</div>
</div>""",
        unsafe_allow_html=True
    )
    st.write("")
    if st.button("Start Assessment →", key="dash_start_assessment_btn", type="primary", use_container_width=True):
        st.switch_page("pages/assessment.py")

with col2:
    st.markdown(
"""<div class="feature-card">
<div class="feature-icon">🧭</div>
<div class="feature-title">Explore Careers</div>
<div class="feature-desc">
Compare three primary fields: Computer & Technology, Medical & Healthcare, or Interdisciplinary engineering in Pakistan.
</div>
</div>""",
        unsafe_allow_html=True
    )
    st.write("")
    if st.button("Explore Careers →", key="dash_explore_careers_btn", type="primary", use_container_width=True):
        st.switch_page("pages/career_selection.py")

with col3:
    st.markdown(
"""<div class="feature-card">
<div class="feature-icon">🏛️</div>
<div class="feature-title">Find Universities</div>
<div class="feature-desc">
Filter 25+ accredited Pakistani institutions across all provinces with degree programs recognized by HEC, PMDC, and PEC.
</div>
</div>""",
        unsafe_allow_html=True
    )
    st.write("")
    if st.button("Browse Directory →", key="dash_find_unis_btn", type="primary", use_container_width=True):
        st.switch_page("pages/university_directory.py")

st.write("")
st.markdown("---")

# Recent Activity & Account Management Section
col_hist, col_acc = st.columns([2.2, 1.2], gap="large")

with col_hist:
    st.markdown("### 📜 Recent Assessment Activity")
    if past_results:
        for idx, row in enumerate(past_results[:4]):
            p_field = row["career_interest"]
            p_date = row["created_at"]
            st.markdown(
f"""<div class="glass-card" style="padding: 1rem 1.35rem; margin-bottom: 0.75rem; display: flex; justify-content: space-between; align-items: center;">
<div>
<strong style="color: #0F172A; font-size: 0.95rem;">Assessment #{len(past_results) - idx}</strong>
<div style="color: #64748B; font-size: 0.85rem; margin-top: 0.15rem;">
Dominant Pathway: <strong style="color: #059669;">{p_field}</strong>
</div>
</div>
<span class="pill-badge pill-navy">📅 {p_date}</span>
</div>""",
                unsafe_allow_html=True
            )
        if len(past_results) > 4:
            if st.button("View Full Assessment History →", key="dash_full_history_btn"):
                st.switch_page("pages/assessment_history.py")
    else:
        st.markdown(
"""<div class="glass-card" style="text-align: center; padding: 2rem; color: #64748B;">
<div style="font-size: 2rem; margin-bottom: 0.5rem;">📋</div>
<p style="margin: 0;">No assessments taken yet. Your completed tests will be logged here.</p>
</div>""",
            unsafe_allow_html=True
        )

with col_acc:
    st.markdown("### 👤 Account Overview")
    st.markdown(
f"""<div class="glass-card" style="padding: 1.4rem;">
<div style="font-size: 0.78rem; color: #64748B; font-weight: 600; text-transform: uppercase; letter-spacing: 0.05em; margin-bottom: 0.35rem;">Authenticated Student</div>
<strong style="color: #0F172A; font-size: 1.15rem;">{username}</strong>
<div class="sidebar-user-status" style="margin-top: 0.25rem;">● Active Student Session</div>
<hr style="border: none; border-top: 1px solid rgba(226, 232, 240, 0.8); margin: 1rem 0;" />
<div style="font-size: 0.88rem; color: #64748B; margin-bottom: 0.25rem;">
Total Saved Assessments: <strong style="color: #0F172A;">{len(past_results)}</strong>
</div>
<div style="font-size: 0.88rem; color: #64748B;">
Database Status: <strong style="color: #059669;">SQLite Connected</strong>
</div>
</div>""",
        unsafe_allow_html=True
    )
    st.write("")
    col_out1, col_out2 = st.columns(2)
    with col_out1:
        if st.button("Account Profile", key="dash_account_btn", use_container_width=True):
            st.switch_page("pages/account.py")
    with col_out2:
        if st.button("Sign Out", key="dash_signout_btn", type="secondary", use_container_width=True):
            st.session_state.logged_in = False
            st.session_state.user_id = None
            st.session_state.username = None
            st.session_state.assessment_completed = False
            st.session_state.analysis = None
            st.session_state.recommendations = []
            st.session_state.feedback = ""
            st.switch_page("pages/welcome.py")

# Footer
ui.render_footer()
