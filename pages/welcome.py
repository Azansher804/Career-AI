# pages/welcome.py — CareerAI Welcome & Landing Page
# Purpose: Clean visitor-only landing page introducing CareerAI Pakistan with glassmorphic cards and clear Get Started flow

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
        page_title="CareerAI — Student Career Guidance Pakistan",
        page_icon="🎓",
        layout="wide"
    )
except Exception:
    pass

# Apply styling and state
ui.load_custom_css()
ui.init_session_state()

# If already authenticated
if st.session_state.get("logged_in") and st.session_state.get("username"):
    st.info("You are currently signed in.")
    if st.button("Go to Dashboard", type="primary"):
        st.rerun()
    st.stop()

# Top Branding Navbar (Visitor Mode)
ui.render_navbar()

# Hero Section (Flush HTML to prevent code block parsing)
st.markdown(
"""<div class="hero-banner">
<div class="hero-badge">✦ ACADEMIC GUIDANCE FOR STUDENTS IN PAKISTAN</div>
<div class="hero-title">
Discover Your Ideal Career Pathway in <span class="emerald">Pakistan</span>
</div>
<p class="hero-subtitle">
Tailored specifically for Matric, FSc Pre-Medical, Pre-Engineering, ICS, and O/A-Level students. 
Evaluate your natural strengths, compare Computer Science, Medical, and Interdisciplinary disciplines, 
and discover the right degree programs across 25+ top Pakistani universities.
</p>
</div>""",
    unsafe_allow_html=True
)

# Primary Call-To-Action Row (Get Started & Sign In)
col_cta1, col_cta2, col_spacer = st.columns([1.6, 1.4, 3.5])
with col_cta1:
    if st.button("🚀 Get Started Now", key="welcome_get_started_btn", type="primary", use_container_width=True):
        st.switch_page("pages/login.py")
with col_cta2:
    if st.button("🔐 Student Sign In", key="welcome_signin_btn", type="secondary", use_container_width=True):
        st.switch_page("pages/login.py")

st.write("")
st.markdown("---")

# Feature Highlights: 3 Distinct Educational Pathways
st.markdown("### 🧭 Core Academic Pathways")
st.markdown(
    "<p style='color: #64748B; margin-bottom: 1.25rem;'>Explore structured roadmaps tailored to Pakistan's higher education system and market opportunities.</p>",
    unsafe_allow_html=True
)

fcol1, fcol2, fcol3 = st.columns(3)
with fcol1:
    st.markdown(
"""<div class="feature-card">
<div class="feature-icon">💻</div>
<div class="feature-title">Computer & Technology</div>
<div class="feature-desc">
High-demand fields including Software Engineering, Artificial Intelligence, Data Science, and Cybersecurity. 
Learn about starting salaries, remote freelancing potential, and fast-growing Pakistani tech firms.
</div>
<div style="margin-top: 1rem;">
<span class="pill-badge pill-emerald">BS CS • BS SE • BS AI • BS DS</span>
</div>
</div>""",
        unsafe_allow_html=True
    )
with fcol2:
    st.markdown(
"""<div class="feature-card">
<div class="feature-icon">🩺</div>
<div class="feature-title">Medical & Healthcare</div>
<div class="feature-desc">
Prestigious life sciences careers covering Clinical Medicine, Dental Surgery, Pharmacy, and Allied Health Sciences. 
Understand MDCAT requirements, residency paths, and hospital practices across Pakistan.
</div>
<div style="margin-top: 1rem;">
<span class="pill-badge pill-emerald">MBBS • BDS • Pharm-D • DPT</span>
</div>
</div>""",
        unsafe_allow_html=True
    )
with fcol3:
    st.markdown(
"""<div class="feature-card">
<div class="feature-icon">🧬</div>
<div class="feature-title">Interdisciplinary & Engineering</div>
<div class="feature-desc">
The cutting edge where biology meets computing and engineering: Biomedical Engineering, Bioinformatics, 
and Health Informatics. Perfect for students evaluating both technology and health sciences.
</div>
<div style="margin-top: 1rem;">
<span class="pill-badge pill-emerald">Biomedical • Bioinformatics</span>
</div>
</div>""",
        unsafe_allow_html=True
    )

st.write("")
st.markdown("---")

# Section: Career Assessment & University Discovery Explanations
col_info1, col_info2 = st.columns(2)

with col_info1:
    st.markdown(
"""<div class="glass-card" style="border-left: 4px solid var(--emerald-600); height: 100%;">
<div class="card-title">
<span>🎯 Interactive Career Assessment</span>
<span class="pill-badge pill-navy">6 Questions</span>
</div>
<div class="card-body" style="margin-top: 0.5rem;">
Our focused diagnostic assessment gauges your genuine aptitude, study preferences, and daily work inclinations. 
Rather than generic quizzes, each question relates directly to practical scenarios faced by Pakistani students 
evaluating intermediate and university majors.
</div>
<ul style="color: #475569; font-size: 0.88rem; padding-left: 1.25rem; line-height: 1.6; margin-top: 0.75rem;">
<li>Step-by-step single-question experience</li>
<li>Clear percentage breakdown (CS vs Medical vs Interdisciplinary)</li>
<li>Actionable starting salary estimates in Pakistani Rupees (PKR)</li>
</ul>
</div>""",
        unsafe_allow_html=True
    )

with col_info2:
    st.markdown(
"""<div class="glass-card" style="border-left: 4px solid var(--navy-800); height: 100%;">
<div class="card-title">
<span>🏛️ Nationwide University Discovery</span>
<span class="pill-badge pill-navy">26 Institutions</span>
</div>
<div class="card-body" style="margin-top: 0.5rem;">
Access an up-to-date catalog of accredited Pakistani universities across Punjab, Sindh, Khyber Pakhtunkhwa, 
Balochistan, Islamabad, AJK, and Gilgit-Baltistan. Explore programs, campus locations, and HEC verification criteria.
</div>
<ul style="color: #475569; font-size: 0.88rem; padding-left: 1.25rem; line-height: 1.6; margin-top: 0.75rem;">
<li>Filter by province, city, and academic degree</li>
<li>Accreditation guidelines from HEC, PMDC, PEC, and NCEAC</li>
<li>Direct program matching based on your assessment results</li>
</ul>
</div>""",
        unsafe_allow_html=True
    )

# Bottom Callout Banner
st.markdown(
"""<div class="callout-emerald" style="text-align: center; padding: 1.75rem; margin-top: 2rem;">
<h3 style="margin: 0 0 0.5rem 0; color: #065F46;">Ready to discover your ideal educational pathway?</h3>
<p style="margin: 0 0 1rem 0; color: #047857; font-size: 0.95rem;">
Sign in or create your student account to access the complete assessment and university database.
</p>
</div>""",
    unsafe_allow_html=True
)

col_b1, col_b2, col_b3 = st.columns([1.5, 1.2, 1.5])
with col_b2:
    if st.button("Get Started Now →", key="welcome_bottom_cta_btn", type="primary", use_container_width=True):
        st.switch_page("pages/login.py")

# Footer
ui.render_footer()
