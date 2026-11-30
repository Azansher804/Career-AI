# pages/career_selection.py — Career Selection Page
# Purpose: Interactive glassmorphism pathway selector with unselected & selected state details

import os
import sys
import streamlit as st

# Ensure project root is in sys.path
PROJECT_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if PROJECT_ROOT not in sys.path:
    sys.path.insert(0, PROJECT_ROOT)

from modules import ui

# Safe page config
try:
    st.set_page_config(
        page_title="CareerAI — Select Career Field",
        page_icon="🎯",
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

# Header (Zero leading whitespace on all lines)
st.markdown(
"""<div style="margin-bottom: 2rem;">
<div class="pill-badge pill-emerald" style="margin-bottom: 0.5rem;">STEP 1 OF 3 • FIELD EXPLORATION</div>
<h1 style="margin-bottom: 0.35rem;">Explore & Select Your Preferred Pathway</h1>
<p style="color: #64748B; font-size: 1rem; max-width: 820px; margin-bottom: 0;">
Choose the academic field that best matches your curiosity and strengths. 
Select a pathway to view detailed Pakistani market insights, or validate your fit with our diagnostic assessment.
</p>
</div>""",
    unsafe_allow_html=True
)

current_selection = st.session_state.get("career_selection")

# 3 Selection Cards in Columns
col1, col2, col3 = st.columns(3, gap="large")

# Card 1: Computer & Technology
with col1:
    is_active_cs = current_selection == "cs"
    card_class = "career-card selected-glow" if is_active_cs else "career-card"
    badge_html = "<span class='pill-badge pill-emerald'>✓ Selected</span>" if is_active_cs else ""

    st.markdown(
f"""<div class="{card_class}" style="height: 100%; display: flex; flex-direction: column; justify-content: space-between;">
<div>
<div style="display: flex; justify-content: space-between; align-items: center; margin-bottom: 0.75rem;"><div class="feature-icon" style="margin-bottom: 0;">💻</div>{badge_html}</div>
<h3 style="margin-top: 0.5rem; margin-bottom: 0.5rem;">Computer & Technology</h3>
<p style="color: #475569; font-size: 0.9rem; line-height: 1.62;">
Computational problem-solving, software engineering, AI systems, and cloud infrastructure. 
Ideal for students who enjoy mathematical logic, coding, and analytical reasoning.
</p>
<div style="margin-top: 1rem; margin-bottom: 1.25rem;">
<strong style="font-size: 0.78rem; color: #0F172A; text-transform: uppercase; letter-spacing: 0.05em;">Degrees & Careers:</strong>
<div style="display: flex; flex-wrap: wrap; gap: 0.35rem; margin-top: 0.45rem;">
<span class="program-tag highlight">BS Computer Science</span>
<span class="program-tag highlight">Software Engineering</span>
<span class="program-tag highlight">Artificial Intelligence</span>
<span class="program-tag highlight">Data Science</span>
<span class="program-tag highlight">Cybersecurity</span>
</div>
</div>
</div>
</div>""",
        unsafe_allow_html=True
    )
    st.write("")
    if st.button("Select Computer & Tech", key="select_cs_btn", use_container_width=True, type="primary" if is_active_cs else "secondary"):
        st.session_state.career_interest = "Computer Science"
        st.session_state.career_selection = "cs"
        st.rerun()

# Card 2: Medical & Healthcare
with col2:
    is_active_med = current_selection == "medical"
    card_class_med = "career-card selected-glow" if is_active_med else "career-card"
    badge_html_med = "<span class='pill-badge pill-emerald'>✓ Selected</span>" if is_active_med else ""

    st.markdown(
f"""<div class="{card_class_med}" style="height: 100%; display: flex; flex-direction: column; justify-content: space-between;">
<div>
<div style="display: flex; justify-content: space-between; align-items: center; margin-bottom: 0.75rem;"><div class="feature-icon" style="margin-bottom: 0;">🩺</div>{badge_html_med}</div>
<h3 style="margin-top: 0.5rem; margin-bottom: 0.5rem;">Medical & Healthcare</h3>
<p style="color: #475569; font-size: 0.9rem; line-height: 1.62;">
Clinical healing, surgical practices, pharmacology, and physiological patient care. 
Ideal for students with strong empathy, biological recall, and dedication to saving lives.
</p>
<div style="margin-top: 1rem; margin-bottom: 1.25rem;">
<strong style="font-size: 0.78rem; color: #0F172A; text-transform: uppercase; letter-spacing: 0.05em;">Degrees & Careers:</strong>
<div style="display: flex; flex-wrap: wrap; gap: 0.35rem; margin-top: 0.45rem;">
<span class="program-tag highlight">MBBS (Medicine)</span>
<span class="program-tag highlight">BDS (Dental)</span>
<span class="program-tag highlight">Pharm-D (Pharmacy)</span>
<span class="program-tag highlight">DPT (Physical Therapy)</span>
<span class="program-tag highlight">BS Nursing</span>
</div>
</div>
</div>
</div>""",
        unsafe_allow_html=True
    )
    st.write("")
    if st.button("Select Medical & Healthcare", key="select_med_btn", use_container_width=True, type="primary" if is_active_med else "secondary"):
        st.session_state.career_interest = "Medical"
        st.session_state.career_selection = "medical"
        st.rerun()

# Card 3: Explore Both / Not Sure
with col3:
    is_active_both = current_selection == "both"
    card_class_both = "career-card selected-glow" if is_active_both else "career-card"
    badge_html_both = "<span class='pill-badge pill-emerald'>✓ Selected</span>" if is_active_both else ""

    st.markdown(
f"""<div class="{card_class_both}" style="height: 100%; display: flex; flex-direction: column; justify-content: space-between;">
<div>
<div style="display: flex; justify-content: space-between; align-items: center; margin-bottom: 0.75rem;"><div class="feature-icon" style="margin-bottom: 0;">🧬</div>{badge_html_both}</div>
<h3 style="margin-top: 0.5rem; margin-bottom: 0.5rem;">Explore Both / Not Sure</h3>
<p style="color: #475569; font-size: 0.9rem; line-height: 1.62;">
Interdisciplinary technology bridging computing and biological systems, or exploratory analysis 
for students weighing Pre-Engineering and Pre-Medical.
</p>
<div style="margin-top: 1rem; margin-bottom: 1.25rem;">
<strong style="font-size: 0.78rem; color: #0F172A; text-transform: uppercase; letter-spacing: 0.05em;">Degrees & Careers:</strong>
<div style="display: flex; flex-wrap: wrap; gap: 0.35rem; margin-top: 0.45rem;">
<span class="program-tag highlight">Biomedical Engineering</span>
<span class="program-tag highlight">Bioinformatics</span>
<span class="program-tag highlight">Biotechnology</span>
<span class="program-tag highlight">Health Data Analyst</span>
<span class="program-tag highlight">Genomic Science</span>
</div>
</div>
</div>
</div>""",
        unsafe_allow_html=True
    )
    st.write("")
    if st.button("Select Explore Both", key="select_both_btn", use_container_width=True, type="primary" if is_active_both else "secondary"):
        st.session_state.career_interest = "Interdisciplinary"
        st.session_state.career_selection = "both"
        st.rerun()

st.write("")
st.markdown("---")

# Dynamic Detail Section (Displayed when a selection has been made)
if current_selection == "cs":
    st.markdown(
"""<div class="glass-card" style="margin-top: 1.25rem; margin-bottom: 1.5rem; border-left: 4px solid #059669;">
<div style="display: flex; justify-content: space-between; align-items: center; margin-bottom: 1rem;">
<h3 style="margin: 0; color: #0F172A;">💻 Career Pathway Details: Computer & Technology</h3>
<span class="salary-tag">💰 Fresh Graduate Salary: PKR 50,000 – 90,000 / month</span>
</div>
<div style="display: grid; grid-template-columns: repeat(auto-fit, minmax(280px, 1fr)); gap: 1.25rem; margin-top: 1rem;">
<div>
<strong style="color: #0F172A; font-size: 0.9rem;">Core Specializations:</strong>
<p style="color: #475569; font-size: 0.88rem; margin-top: 0.35rem;">
Software Architecture, Machine Learning & AI, Cloud & Distributed Systems, Cybersecurity, Data Science, and Full-Stack Engineering.
</p>
</div>
<div>
<strong style="color: #0F172A; font-size: 0.9rem;">Pakistan Job Market Outlook:</strong>
<p style="color: #475569; font-size: 0.88rem; margin-top: 0.35rem;">
Fastest-growing employment sector in Pakistan. Excellent opportunities with local tech enterprises, software export houses, and remote international contracts.
</p>
</div>
<div>
<strong style="color: #0F172A; font-size: 0.9rem;">Top Target Universities:</strong>
<p style="color: #475569; font-size: 0.88rem; margin-top: 0.35rem;">
NUST Islamabad, FAST-NUCES, LUMS Lahore, COMSATS, GIKI Swabi, UET Lahore, and ITU.
</p>
</div>
</div>
</div>""",
        unsafe_allow_html=True
    )
elif current_selection == "medical":
    st.markdown(
"""<div class="glass-card" style="margin-top: 1.25rem; margin-bottom: 1.5rem; border-left: 4px solid #059669;">
<div style="display: flex; justify-content: space-between; align-items: center; margin-bottom: 1rem;">
<h3 style="margin: 0; color: #0F172A;">🩺 Career Pathway Details: Medical & Healthcare</h3>
<span class="salary-tag">💰 House Officer & Medical Officer: PKR 60,000 – 150,000 / month</span>
</div>
<div style="display: grid; grid-template-columns: repeat(auto-fit, minmax(280px, 1fr)); gap: 1.25rem; margin-top: 1rem;">
<div>
<strong style="color: #0F172A; font-size: 0.9rem;">Core Specializations:</strong>
<p style="color: #475569; font-size: 0.88rem; margin-top: 0.35rem;">
General Medicine (MBBS), Dental Surgery (BDS), Clinical Pharmacology (Pharm-D), Physical Rehabilitation (DPT), and Public Health.
</p>
</div>
<div>
<strong style="color: #0F172A; font-size: 0.9rem;">Pakistan Job Market Outlook:</strong>
<p style="color: #475569; font-size: 0.88rem; margin-top: 0.35rem;">
Respected, vital service sector. Admissions governed by PMDC and provincial MDCAT exams with options in public and private medical colleges.
</p>
</div>
<div>
<strong style="color: #0F172A; font-size: 0.9rem;">Top Target Universities:</strong>
<p style="color: #475569; font-size: 0.88rem; margin-top: 0.35rem;">
King Edward Medical University (KEMU), Aga Khan University (AKU), Dow University of Health Sciences (DUHS), and KMU Peshawar.
</p>
</div>
</div>
</div>""",
        unsafe_allow_html=True
    )
elif current_selection == "both":
    st.markdown(
"""<div class="glass-card" style="margin-top: 1.25rem; margin-bottom: 1.5rem; border-left: 4px solid #059669;">
<div style="display: flex; justify-content: space-between; align-items: center; margin-bottom: 1rem;">
<h3 style="margin: 0; color: #0F172A;">🧬 Career Pathway Details: Interdisciplinary Innovation</h3>
<span class="salary-tag">💰 Entry Level: PKR 55,000 – 100,000 / month</span>
</div>
<div style="display: grid; grid-template-columns: repeat(auto-fit, minmax(280px, 1fr)); gap: 1.25rem; margin-top: 1rem;">
<div>
<strong style="color: #0F172A; font-size: 0.9rem;">Core Specializations:</strong>
<p style="color: #475569; font-size: 0.88rem; margin-top: 0.35rem;">
Biomedical Engineering, Bioinformatics, Health Informatics, Computational Biology, and Healthcare Robotics.
</p>
</div>
<div>
<strong style="color: #0F172A; font-size: 0.9rem;">Pakistan Job Market Outlook:</strong>
<p style="color: #475569; font-size: 0.88rem; margin-top: 0.35rem;">
Rapidly expanding niche in hospital biomedical engineering departments, diagnostic labs, pharmaceutical R&D, and health-tech startups.
</p>
</div>
<div>
<strong style="color: #0F172A; font-size: 0.9rem;">Top Target Universities:</strong>
<p style="color: #475569; font-size: 0.88rem; margin-top: 0.35rem;">
NUST Islamabad, NED Karachi, UET Lahore, QAU Islamabad, and COMSATS.
</p>
</div>
</div>
</div>""",
        unsafe_allow_html=True
    )

# Action Navigation Row
action_col1, action_col2, action_col3 = st.columns([1, 1.8, 1])
with action_col2:
    if current_selection:
        st.markdown(
"""<div style="text-align: center; margin-bottom: 0.75rem;">
<span style="color: #059669; font-weight: 600; font-size: 0.95rem;">
✓ Selection active. Proceed to validate your compatibility with the 6-question assessment.
</span>
</div>""",
            unsafe_allow_html=True
        )
        if st.button("Continue to Career Assessment →", key="continue_to_assessment_btn", type="primary", use_container_width=True):
            st.switch_page("pages/assessment.py")
    else:
        st.markdown(
"""<div style="text-align: center; color: #64748B; font-size: 0.92rem; margin-bottom: 0.75rem;">
Select one of the 3 pathways above to preview career details, or jump directly to the assessment:
</div>""",
            unsafe_allow_html=True
        )
        if st.button("Skip to Assessment Directly", key="skip_to_assessment_btn", type="secondary", use_container_width=True):
            st.switch_page("pages/assessment.py")

# Footer
ui.render_footer()
