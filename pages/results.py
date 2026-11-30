# pages/results.py — CareerAI Career Results Page
# Purpose: Clear, honest, and actionable recommendation report for Pakistani students

import os
import sys
import streamlit as st

# Ensure project root is in sys.path
PROJECT_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if PROJECT_ROOT not in sys.path:
    sys.path.insert(0, PROJECT_ROOT)

import career_logic
import university_data
from modules import ui

# Safe page config (if run standalone)
try:
    st.set_page_config(
        page_title="CareerAI — Assessment Results",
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

# Check if assessment is completed
if not st.session_state.get("assessment_completed") or not st.session_state.get("analysis"):
    st.markdown(
"""<div class="glass-card" style="text-align: center; padding: 3rem 1.5rem; margin-top: 1.5rem;">
<div style="font-size: 2.8rem; margin-bottom: 0.5rem;">📋</div>
<h2>No Assessment Results Found</h2>
<p style="color: #64748B; max-width: 520px; margin: 0 auto 1.5rem auto;">
You haven't completed the 6-question career diagnostic assessment yet. 
Answer the questions to generate your tailored recommendations.
</p>
</div>""",
        unsafe_allow_html=True
    )
    col1, col2, col3 = st.columns([1, 1, 1])
    with col2:
        if st.button("Take Career Assessment Now →", type="primary", use_container_width=True):
            st.switch_page("pages/assessment.py")
    st.stop()

analysis = st.session_state.analysis
recommendations = st.session_state.recommendations or []
feedback = st.session_state.feedback or ""

cs_pct = analysis.get("cs_percentage", 0)
med_pct = analysis.get("medical_percentage", 0)
both_pct = analysis.get("both_percentage", 0)

# Header Section
st.markdown(
"""<div style="margin-bottom: 1.75rem;">
<div class="pill-badge pill-emerald" style="margin-bottom: 0.5rem;">DIAGNOSTIC REPORT</div>
<h1 style="margin-bottom: 0.35rem;">Your Career Guidance Results</h1>
<p style="color: #64748B; font-size: 0.98rem; margin-bottom: 0;">
Based on your problem-solving style, preferred study subjects, and work environments, 
here is your structured academic analysis and compatibility breakdown.
</p>
</div>""",
    unsafe_allow_html=True
)

# Student Feedback & Strengths Banner
st.markdown(
f"""<div class="callout-emerald" style="margin-bottom: 2rem;">
<div style="display: flex; align-items: flex-start; gap: 0.75rem;">
<span style="font-size: 1.4rem;">💡</span>
<div>
<strong style="font-size: 1.05rem; color: #065F46;">Aptitude Summary:</strong>
<p style="margin: 0.25rem 0 0 0; color: #047857; font-size: 0.95rem; line-height: 1.5;">
{feedback} This diagnostic assessment matches your answer patterns against undergraduate program requirements in Pakistan.
</p>
</div>
</div>
</div>""",
    unsafe_allow_html=True
)

# Compatibility Score Breakdown
st.markdown("### 📊 Compatibility Score Breakdown")
mcol1, mcol2, mcol3 = st.columns(3)

with mcol1:
    st.markdown(
f"""<div class="stat-box">
<div class="stat-value">{cs_pct}%</div>
<div class="stat-label">Computer & Technology</div>
<div style="margin-top: 0.65rem; background: #F1F5F9; border-radius: 9999px; height: 8px; overflow: hidden;">
<div style="background: linear-gradient(90deg, #10B981, #059669); width: {cs_pct}%; height: 100%; border-radius: 9999px;"></div>
</div>
</div>""",
        unsafe_allow_html=True
    )

with mcol2:
    st.markdown(
f"""<div class="stat-box">
<div class="stat-value">{med_pct}%</div>
<div class="stat-label">Medical & Healthcare</div>
<div style="margin-top: 0.65rem; background: #F1F5F9; border-radius: 9999px; height: 8px; overflow: hidden;">
<div style="background: linear-gradient(90deg, #10B981, #059669); width: {med_pct}%; height: 100%; border-radius: 9999px;"></div>
</div>
</div>""",
        unsafe_allow_html=True
    )

with mcol3:
    st.markdown(
f"""<div class="stat-box">
<div class="stat-value">{both_pct}%</div>
<div class="stat-label">Interdisciplinary & Engineering</div>
<div style="margin-top: 0.65rem; background: #F1F5F9; border-radius: 9999px; height: 8px; overflow: hidden;">
<div style="background: linear-gradient(90deg, #10B981, #059669); width: {both_pct}%; height: 100%; border-radius: 9999px;"></div>
</div>
</div>""",
        unsafe_allow_html=True
    )

st.write("")
st.markdown("---")

# Primary Career Recommendations
st.markdown("### 💼 Primary Career Recommendations")
st.markdown(
    "<p style='color: #64748B;'>High-affinity roles suited to your specific answers with representative Pakistani entry-level salary ranges:</p>",
    unsafe_allow_html=True
)

primary_recs = recommendations[:2] if len(recommendations) >= 2 else recommendations
alt_recs = recommendations[2:] if len(recommendations) > 2 else []

for rec in primary_recs:
    cat = rec.get("category", "General")
    career_title = rec.get("career", "Specialist")
    desc = rec.get("description", "")
    salary = rec.get("average_salary", "Market Competitive")
    
    st.markdown(
f"""<div class="glass-card" style="margin-bottom: 1.25rem; border-left: 4px solid var(--emerald-600);">
<div class="card-title">
<span>{career_title}</span>
<span class="pill-badge pill-emerald">{cat}</span>
</div>
<div class="card-body" style="font-size: 0.95rem; margin-bottom: 1rem;">
{desc}
</div>
<div style="display: flex; gap: 0.75rem; align-items: center; flex-wrap: wrap;">
<div class="salary-tag">
<span>💰 Est. Starting Salary:</span> <strong>{salary}</strong>
</div>
<span style="font-size: 0.8rem; color: #64748B;">• Local industry standard for fresh graduates in Pakistan</span>
</div>
</div>""",
        unsafe_allow_html=True
    )

# Alternative Recommendations (if available)
if alt_recs:
    st.write("")
    st.markdown("### 🔄 Alternative Career Pathways")
    st.markdown(
        "<p style='color: #64748B;'>Secondary options where your quantitative or analytical skills remain valuable:</p>",
        unsafe_allow_html=True
    )
    for rec in alt_recs:
        cat = rec.get("category", "General")
        career_title = rec.get("career", "Specialist")
        desc = rec.get("description", "")
        salary = rec.get("average_salary", "Market Competitive")
        
        st.markdown(
f"""<div class="glass-card" style="margin-bottom: 1rem;">
<div class="card-title">
<span>{career_title}</span>
<span class="pill-badge pill-navy">{cat}</span>
</div>
<div class="card-body" style="margin-bottom: 0.75rem;">
{desc}
</div>
<div class="salary-tag">
<span>💰 Est. Salary:</span> <strong>{salary}</strong>
</div>
</div>""",
            unsafe_allow_html=True
        )

st.write("")
st.markdown("---")

# Matched Pakistani Universities Preview
st.markdown("### 🏛️ Matched Higher Education Institutions")
st.markdown(
    "<p style='color: #64748B;'>A selection of top accredited Pakistani universities offering degrees in your recommended disciplines:</p>",
    unsafe_allow_html=True
)

matched_unis = []
rec_categories = {r.get("category", "") for r in recommendations}

for uni in university_data.UNIVERSITIES:
    matching_programs = []
    for prog in uni.get("programs", []):
        p_name = prog.get("name", "").lower()
        if any(c in ["Computer Science", "Interdisciplinary"] for c in rec_categories) and \
           any(k in p_name for k in ["computer", "software", "artificial intelligence", "data"]):
            matching_programs.append(prog)
        elif any(c in ["Medical", "Interdisciplinary"] for c in rec_categories) and \
             any(k in p_name for k in ["medicine", "surgery", "dental", "pharmacy", "nursing", "biological"]):
            matching_programs.append(prog)
    if matching_programs:
        matched_unis.append((uni, matching_programs))

if matched_unis:
    ucol1, ucol2 = st.columns(2)
    for i, (uni, progs) in enumerate(matched_unis[:4]):
        target_col = ucol1 if i % 2 == 0 else ucol2
        with target_col:
            prog_badges = "".join([f"<span class='program-tag highlight'>{p['degree']} - {p['name']}</span>" for p in progs[:3]])
            st.markdown(
f"""<div class="uni-card" style="margin-bottom: 1rem; height: 100%;">
<div class="uni-header">
<div>
<div class="uni-name">{uni['name']}</div>
<div class="uni-city">📍 {uni['city']}, {uni.get('province', 'Pakistan')}</div>
</div>
<span class="pill-badge pill-emerald">HEC Verified</span>
</div>
<div class="programs-list">
{prog_badges}
</div>
</div>""",
                unsafe_allow_html=True
            )
else:
    st.info("Browse our full university directory to explore every institution and program.")

st.write("")
st.markdown("---")

# Action Row: Explore Universities, Reassess, Reject Recommendation
st.markdown("### 🧭 Next Steps")
act_col1, act_col2, act_col3 = st.columns(3)

with act_col1:
    if st.button("🏛️ Explore Matching Universities", key="res_explore_unis_btn", type="primary", use_container_width=True):
        st.switch_page("pages/university_directory.py")

with act_col2:
    if st.button("🔄 Retake Assessment", key="res_retake_btn", type="secondary", use_container_width=True):
        st.session_state.assessment_step = 0
        st.session_state.user_responses = [None] * len(st.session_state.user_responses)
        st.switch_page("pages/assessment.py")

with act_col3:
    if st.button("🚫 Reject Recommendation / Feedback", key="res_reject_btn", type="secondary", use_container_width=True):
        st.switch_page("pages/reassessment.py")

# Footer
ui.render_footer()
