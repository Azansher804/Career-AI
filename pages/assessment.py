# pages/assessment.py — CareerAI Career Assessment Page
# Purpose: Focused, interactive one-question-at-a-time diagnostic assessment with answer preservation

import os
import sys
import streamlit as st

# Ensure project root is in sys.path
PROJECT_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if PROJECT_ROOT not in sys.path:
    sys.path.insert(0, PROJECT_ROOT)

import database
import career_logic
from modules import ui

# Safe page config (if run standalone)
try:
    st.set_page_config(
        page_title="CareerAI — Student Assessment",
        page_icon="📝",
        layout="centered"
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

# Questions Definition
QUESTIONS = [
    {
        "id": 1,
        "title": "Problem-Solving Style",
        "question": "When confronted with a challenging problem, which type of task excites you the most?",
        "options": [
            ("cs", "Building a logical algorithm, debugging software code, or automating processes with scripts."),
            ("medical", "Diagnosing biological symptoms, understanding disease pathology, and helping living patients heal."),
            ("both", "Designing cutting-edge medical devices or software algorithms to solve healthcare challenges.")
        ]
    },
    {
        "id": 2,
        "title": "Daily Work Setting",
        "question": "What kind of daily work atmosphere feels most natural and inspiring to you?",
        "options": [
            ("cs", "Working on computers, code repositories, high-performance tech workstations, and collaborative developer teams."),
            ("medical", "A hospital, clinical ward, patient consultation room, or biochemistry laboratory."),
            ("both", "A biomedical engineering lab or health-tech startup testing diagnostic hardware and biological data.")
        ]
    },
    {
        "id": 3,
        "title": "Academic Subject Preference",
        "question": "Which subjects in matriculation, FSc, or O/A-Levels did you enjoy studying the most?",
        "options": [
            ("cs", "Mathematics, Computer Science, Logic, Physics, and algorithmic problem sets."),
            ("medical", "Biology, Human Anatomy, Physiology, Organic Chemistry, and Genetics."),
            ("both", "Both equally: I enjoy biological sciences and quantitative analytical computing.")
        ]
    },
    {
        "id": 4,
        "title": "Core Career Aspirations",
        "question": "What kind of long-term impact do you want your professional work to have?",
        "options": [
            ("cs", "Creating scalable software applications, AI models, and cloud systems utilized by thousands globally."),
            ("medical", "Delivering compassionate clinical care, saving lives directly, and relieving patient suffering."),
            ("both", "Developing innovative biomedical instruments, neural interfaces, or AI-assisted diagnostic tools.")
        ]
    },
    {
        "id": 5,
        "title": "Practical Tools & Instruments",
        "question": "Which set of practical tools would you rather spend hours mastering?",
        "options": [
            ("cs", "Programming languages (Python, C++, Java), IDEs, database query engines, and development frameworks."),
            ("medical", "Medical diagnostic equipment, surgical instruments, patient vitals monitoring, and pharmacology protocols."),
            ("both", "Medical imaging software, bioinformatics databases, electronic biosensors, and robotic surgical assistants.")
        ]
    },
    {
        "id": 6,
        "title": "Future Industry Vision",
        "question": "Which technology or healthcare breakthrough inspires your curiosity the most?",
        "options": [
            ("cs", "Artificial Intelligence, Cloud Computing, SaaS platforms, and global remote engineering opportunities."),
            ("medical", "Specialized surgery, clinical research, eradicating infectious diseases, and advanced patient wellness."),
            ("both", "Computational genomics, robotic prosthetics, telemedicine systems, and AI-driven radiology scanners.")
        ]
    }
]

TOTAL_QUESTIONS = len(QUESTIONS)

# Ensure assessment state variables exist
if "assessment_step" not in st.session_state:
    st.session_state.assessment_step = 0

if "user_responses" not in st.session_state or len(st.session_state.user_responses) != TOTAL_QUESTIONS:
    st.session_state.user_responses = [None] * TOTAL_QUESTIONS

step = st.session_state.assessment_step
current_q = QUESTIONS[step]

# Progress Header
progress_ratio = (step + 1) / TOTAL_QUESTIONS
st.markdown(
f"""<div style="margin-bottom: 1rem;">
<div style="display: flex; justify-content: space-between; align-items: center; margin-bottom: 0.5rem;">
<span class="pill-badge pill-emerald">Question {step + 1} of {TOTAL_QUESTIONS}</span>
<span style="font-size: 0.88rem; font-weight: 600; color: #059669;">{int(progress_ratio * 100)}% Completed</span>
</div>
</div>""",
    unsafe_allow_html=True
)

st.progress(progress_ratio)

# Question Glass Card
st.markdown(
f"""<div class="glass-card" style="margin-top: 1.25rem; margin-bottom: 1.5rem; padding: 2rem 2.25rem;">
<div class="question-number" style="font-size: 0.82rem; font-weight: 700; color: #059669; text-transform: uppercase; letter-spacing: 0.05em; margin-bottom: 0.4rem;">
Part {step + 1} • {current_q['title']}
</div>
<div class="question-text" style="font-size: 1.25rem; font-weight: 700; color: #0F172A; line-height: 1.45; margin-bottom: 1.25rem;">
{current_q['question']}
</div>
<div style="font-size: 0.88rem; color: #64748B; margin-bottom: 0.25rem;">
Select the option that most genuinely aligns with you:
</div>
</div>""",
    unsafe_allow_html=True
)

# Extract options and existing saved response
option_values = [opt[0] for opt in current_q["options"]]
option_labels = [opt[1] for opt in current_q["options"]]

saved_value = st.session_state.user_responses[step]
default_index = option_values.index(saved_value) if saved_value in option_values else None

selected_idx = st.radio(
    f"q_{current_q['id']}_radio",
    options=range(len(option_labels)),
    format_func=lambda idx, opts=option_labels: opts[idx],
    index=default_index,
    key=f"assessment_radio_step_{step}",
    label_visibility="collapsed"
)

# Navigation Action Buttons
st.write("")
nav_col1, nav_col2, nav_col3 = st.columns([1, 1, 1.6])

# Previous Button
with nav_col1:
    if step > 0:
        if st.button("← Previous", key="btn_prev_q", use_container_width=True, type="secondary"):
            if selected_idx is not None:
                st.session_state.user_responses[step] = option_values[selected_idx]
            st.session_state.assessment_step -= 1
            st.rerun()
    else:
        if st.button("← Dashboard", key="btn_exit_to_dash", use_container_width=True, type="secondary"):
            st.switch_page("pages/dashboard.py")

# Next or Submit Button
with nav_col3:
    if step < TOTAL_QUESTIONS - 1:
        if st.button("Next Question →", key="btn_next_q", use_container_width=True, type="primary"):
            if selected_idx is None:
                st.warning("Please choose one answer before proceeding to the next question.")
            else:
                st.session_state.user_responses[step] = option_values[selected_idx]
                st.session_state.assessment_step += 1
                st.rerun()
    else:
        # Final question completion button
        if st.button("Complete Assessment & View Results 🎉", key="btn_submit_q", use_container_width=True, type="primary"):
            if selected_idx is None:
                st.warning("Please choose your answer for the final question to complete the assessment.")
            else:
                st.session_state.user_responses[step] = option_values[selected_idx]
                
                # Verify all questions answered
                final_responses = st.session_state.user_responses
                if any(r is None for r in final_responses):
                    st.error("Some questions appear incomplete. Please review your answers.")
                else:
                    # Execute scoring logic via career_logic
                    analysis = career_logic.analyze_answers(final_responses)
                    recommendations = career_logic.get_career_recommendations(analysis)
                    feedback = career_logic.generate_feedback(analysis)
                    
                    # Determine dominant field
                    cs_pct = analysis.get("cs_percentage", 0)
                    med_pct = analysis.get("medical_percentage", 0)
                    both_pct = analysis.get("both_percentage", 0)
                    
                    if cs_pct > med_pct and cs_pct >= both_pct:
                        dominant_field = "Computer Science"
                    elif med_pct > cs_pct and med_pct >= both_pct:
                        dominant_field = "Medical"
                    elif both_pct > cs_pct and both_pct > med_pct:
                        dominant_field = "Interdisciplinary"
                    else:
                        dominant_field = "Balanced"
                    
                    # Save results in session state
                    st.session_state.analysis = analysis
                    st.session_state.recommendations = recommendations
                    st.session_state.feedback = feedback
                    st.session_state.assessment_completed = True
                    st.session_state.career_interest = dominant_field
                    
                    # Save into database for logged in student
                    if st.session_state.get("logged_in") and st.session_state.get("user_id"):
                        try:
                            database.save_result(st.session_state.user_id, dominant_field, analysis)
                            st.toast("Assessment results successfully saved to your profile!", icon="💾")
                        except Exception as e:
                            st.warning(f"Could not save results to database: {e}")
                    
                    # Navigate directly to results page
                    st.switch_page("pages/results.py")

# Footer
ui.render_footer()
