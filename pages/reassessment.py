# pages/reassessment.py — CareerAI Reassessment Page
# Purpose: Dedicated reassessment experience allowing students to reject recommendations and recalibrate

import os
import sys
import streamlit as st

# Ensure project root is in sys.path
PROJECT_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if PROJECT_ROOT not in sys.path:
    sys.path.insert(0, PROJECT_ROOT)

from modules import ui

# Safe page config (if run standalone)
try:
    st.set_page_config(
        page_title="CareerAI — Reassessment & Feedback",
        page_icon="🔄",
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
"""<div style="margin-bottom: 1.75rem;">
<div class="pill-badge pill-emerald" style="margin-bottom: 0.5rem;">STUDENT FEEDBACK & RECALIBRATION</div>
<h1 style="margin-bottom: 0.35rem;">Reassessment & Alternative Guidance</h1>
<p style="color: #64748B; font-size: 0.98rem; margin-bottom: 0;">
Career exploration is an evolving process. If your initial diagnostic results didn't reflect your 
genuine academic passions, target universities, or study background, you can recalibrate here.
</p>
</div>""",
    unsafe_allow_html=True
)

current_recs = st.session_state.get("recommendations", [])
current_analysis = st.session_state.get("analysis")

# Show current recommendations summary if available
if current_recs:
    top_career = current_recs[0].get("career", "Selected Field")
    top_cat = current_recs[0].get("category", "")
    st.markdown(
f"""<div class="glass-card" style="margin-bottom: 1.75rem; border-left: 4px solid var(--navy-800);">
<div class="card-title">
<span>Current Recommendation Under Review</span>
<span class="pill-badge pill-navy">{top_cat}</span>
</div>
<div class="card-body">
Primary suggested career: <strong style="color: #0F172A;">{top_career}</strong>.
</div>
</div>""",
        unsafe_allow_html=True
    )
else:
    st.info("You do not have an active assessment to review. You can take the assessment fresh anytime.")

# Form for Reassessment & Reason Capture
st.markdown(
"""<div class="glass-card" style="margin-bottom: 1.5rem; border-left: 4px solid var(--emerald-600);">
<h3 style="margin-top: 0; margin-bottom: 0.25rem;">Why are you reconsidering your recommendation?</h3>
<p style="color: #64748B; font-size: 0.88rem; margin-bottom: 1rem;">
Your feedback helps us understand where the initial diagnostic differed from your expectations.
</p>
</div>""",
    unsafe_allow_html=True
)

with st.form("reassessment_feedback_form"):
    reason_options = [
        "The recommended field does not match my genuine interests or passions.",
        "I want to explore both Computer Science and Medical disciplines concurrently.",
        "My FSc/Intermediate subjects or entry test preparation (MDCAT/ECAT) align better with another field.",
        "I rushed through some questions and want to re-answer more thoughtfully.",
        "Market salary or job opportunities in another domain appeal to me more.",
        "Other (please elaborate below)."
    ]
    
    selected_reason = st.radio(
        "Primary reason for reconsideration:",
        reason_options,
        index=0,
        key="reassessment_reason_radio"
    )
    
    st.write("")
    feedback_notes = st.text_area(
        "Additional Comments or Desired Career Direction (Optional)",
        placeholder="e.g. I prefer software development over clinical medicine, or I am looking for biomedical engineering specifically...",
        height=100,
        key="reassessment_notes_input"
    )
    
    st.write("")
    col_submit1, col_submit2 = st.columns(2)
    with col_submit1:
        submit_reassess = st.form_submit_button("🔄 Reset & Retake Assessment", type="primary", use_container_width=True)
    with col_submit2:
        explore_unis = st.form_submit_button("🏛️ Browse All Universities Instead", type="secondary", use_container_width=True)

if submit_reassess:
    # Save feedback into session state
    st.session_state.reassessment_reason = selected_reason
    
    # Reset assessment quiz state to allow clean retake
    st.session_state.assessment_step = 0
    st.session_state.user_responses = [None] * 6
    st.session_state.assessment_completed = False
    
    st.toast("Ready for recalibration! Loading question 1...", icon="🔄")
    st.switch_page("pages/assessment.py")

if explore_unis:
    st.switch_page("pages/university_directory.py")

# Navigation Links
st.write("")
nav_col1, nav_col2, nav_col3 = st.columns(3)
with nav_col1:
    if st.button("← Back to Results", key="reassess_back_results_btn", use_container_width=True):
        st.switch_page("pages/results.py")
with nav_col2:
    if st.button("Student Dashboard", key="reassess_to_dash_btn", use_container_width=True):
        st.switch_page("pages/dashboard.py")
with nav_col3:
    if st.button("Field Selection", key="reassess_to_fields_btn", use_container_width=True):
        st.switch_page("pages/career_selection.py")

# Footer
ui.render_footer()
