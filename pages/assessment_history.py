# pages/assessment_history.py — CareerAI Assessment History Page
# Purpose: Display historical assessment results retrieved from SQLite database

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
        page_title="CareerAI — Assessment History",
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

# Header
st.markdown(
"""<div style="margin-bottom: 1.5rem;">
<div class="pill-badge pill-emerald" style="margin-bottom: 0.5rem;">ACADEMIC LOGS</div>
<h1 style="margin-bottom: 0.35rem;">My Assessment History</h1>
<p style="color: #64748B; font-size: 0.98rem; margin-bottom: 0;">
Review your past diagnostic assessment submissions, recorded pathway inclinations, and dates.
</p>
</div>""",
    unsafe_allow_html=True
)

user_id = st.session_state.get("user_id")
username = st.session_state.get("username", "Student")
results = database.get_user_results(user_id) if user_id else []

if not results:
    st.markdown(
"""<div class="glass-card" style="text-align: center; padding: 3rem 1.5rem;">
<div style="font-size: 2.8rem; margin-bottom: 0.5rem;">📈</div>
<h3>No Previous Assessments Recorded</h3>
<p style="color: #64748B; max-width: 500px; margin: 0 auto 1.5rem auto;">
You haven't completed any assessments under this account yet. 
Take your first 6-question career diagnostic to see results logged here.
</p>
</div>""",
        unsafe_allow_html=True
    )
    col1, col2, col3 = st.columns([1, 1, 1])
    with col2:
        if st.button("Start Your First Assessment →", type="primary", use_container_width=True):
            st.switch_page("pages/assessment.py")
    st.stop()

st.markdown(
f"""<div style="display: flex; justify-content: space-between; align-items: center; margin-bottom: 1.25rem;">
<span style="color: #475569; font-size: 0.95rem;">
Student: <strong>{username}</strong> • Total Recorded Tests: <strong>{len(results)}</strong>
</span>
<span class="pill-badge pill-emerald">Securely Stored</span>
</div>""",
    unsafe_allow_html=True
)

for idx, row in enumerate(results):
    c_interest = row["career_interest"]
    created_at = row["created_at"]
    scores_str = row["scores"]
    
    try:
        s_dict = ast.literal_eval(scores_str) if scores_str else {}
    except Exception:
        s_dict = {}
        
    cs_val = s_dict.get("cs_percentage", 0)
    med_val = s_dict.get("medical_percentage", 0)
    both_val = s_dict.get("both_percentage", 0)
    
    st.markdown(
f"""<div class="glass-card" style="margin-bottom: 1rem; border-left: 4px solid var(--emerald-600);">
<div class="card-title">
<span>Assessment #{len(results) - idx} • Dominant: <strong style="color: #059669;">{c_interest}</strong></span>
<span class="pill-badge pill-navy">📅 {created_at}</span>
</div>
<div class="card-body">
<div style="display: flex; gap: 0.75rem; flex-wrap: wrap; margin-top: 0.5rem;">
<span class="pill-badge pill-emerald">💻 Computer Science: {cs_val}%</span>
<span class="pill-badge pill-emerald">🩺 Medical & Health: {med_val}%</span>
<span class="pill-badge pill-emerald">🧬 Interdisciplinary: {both_val}%</span>
</div>
</div>
</div>""",
        unsafe_allow_html=True
    )

st.write("")
st.markdown("---")

col1, col2, col3 = st.columns([1, 1, 1])
with col1:
    if st.button("← Student Dashboard", key="hist_to_dash_btn", use_container_width=True):
        st.switch_page("pages/dashboard.py")
with col2:
    if st.button("Take New Assessment", key="hist_new_assess_btn", type="primary", use_container_width=True):
        st.session_state.assessment_step = 0
        st.session_state.user_responses = [None] * 6
        st.switch_page("pages/assessment.py")
with col3:
    if st.button("Explore Universities", key="hist_to_unis_btn", use_container_width=True):
        st.switch_page("pages/university_directory.py")

# Footer
ui.render_footer()
