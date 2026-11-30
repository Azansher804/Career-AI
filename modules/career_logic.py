# modules/career_logic.py - Career Recommendation Logic
# Purpose: Analyze assessment answers and return career recommendations
# Concepts: Modular functions, dictionaries, conditional logic
# Note: Keep functions simple and modular for another AI agent to expand
# Preserved from original CareerAI project - all functionality maintained

import random


def analyze_answers(answers):
    cs_score = sum(1 for a in answers if a == "cs")
    medical_score = sum(1 for a in answers if a == "medical")
    both_score = sum(1 for a in answers if a == "both")
    total = len(answers)
    cs_percentage = (cs_score / total * 100) if total > 0 else 0
    medical_percentage = (medical_score / total * 100) if total > 0 else 0
    result = {
        "cs_percentage": round(cs_percentage, 2),
        "medical_percentage": round(medical_percentage, 2),
        "both_percentage": round(both_score / total * 100, 2) if total > 0 else 0,
    }
    return result
def generate_feedback(analysis):
    cs_pct = analysis.get("cs_percentage", 0)
    medical_pct = analysis.get("medical_percentage", 0)
    feedback_parts = []
    if cs_pct > medical_pct:
        feedback_parts.append("You show strong interest in technology and problem-solving.")
    if medical_pct > cs_pct:
        feedback_parts.append("You show strong interest in helping people and life sciences.")
    if cs_pct == medical_pct and cs_pct > 0:
        feedback_parts.append("You have balanced interests in both technology and healthcare.")
    if not feedback_parts:
        feedback_parts.append("Thank you for completing the assessment!")
    return " ".join(feedback_parts)
def match_universities_to_career(analysis, selected_province=None, selected_city=None):
    """
    Match universities to the student's career field and location preferences.
    
    Args:
        analysis (dict): Results from analyze_answers function
        selected_province (str, optional): Province key (punjab, sindh, etc.)
        selected_city (str, optional): City name
    
    Returns:
        list: List of (university, matching_programs) tuples
    """
    from university_data import UNIVERSITIES, CAREER_PROGRAM_KEYWORDS, PROGRAM_ALIASES, PROVINCE_CITIES
    cs_pct = analysis.get("cs_percentage", 0)
    medical_pct = analysis.get("medical_percentage", 0)
    both_pct = analysis.get("both_percentage", 0)
    recommended_categories = []
    if cs_pct > medical_pct and cs_pct >= both_pct:
        recommended_categories.append("Computer and Technology")
    if medical_pct > cs_pct and medical_pct >= both_pct:
        recommended_categories.append("Medical and Healthcare")
    if both_pct > cs_pct and both_pct > medical_pct:
        recommended_categories.append("Computer and Technology")
        recommended_categories.append("Medical and Healthcare")
    if not recommended_categories:
        recommended_categories = ["Computer and Technology", "Medical and Healthcare"]
    matching_keywords = {}
    for cat in recommended_categories:
        if cat in CAREER_PROGRAM_KEYWORDS:
            matching_keywords[cat] = CAREER_PROGRAM_KEYWORDS[cat]
    matched_universities = []
    for uni in UNIVERSITIES:
        province_match = True
        city_match = True
        if selected_province:
            province_match = uni.get("province") == selected_province
        if selected_city:
            city_match = uni.get("city", "").lower() == selected_city.lower()
            if province_match and selected_province:
                city_match = CITY_PROVINCE_MAP.get(selected_city.lower()) == selected_province or selected_city in PROVINCE_CITIES.get(selected_province, [])
        if not (province_match and city_match):
            continue
        matching_programs = []
        for prog in uni.get("programs", []):
            p_name = prog.get("name", "")
            for cat, keywords in matching_keywords.items():
                for kw in keywords:
                    alias = PROGRAM_ALIASES.get(p_name, p_name)
                    if kw.lower() in alias.lower():
                        matching_programs.append(prog)
                        break
                if matching_programs and any(p.get("name") == prog.get("name") for p in matching_programs):
                    break
        seen = set()
        unique_programs = []
        for p in matching_programs:
            p_key = p["name"] + " " + p["degree"]
            if p_key not in seen:
                seen.add(p_key)
                unique_programs.append(p)
        if matching_programs or not recommended_categories:
            matched_universities.append((uni, unique_programs))
def get_career_recommendations(analysis):
    recommendations = []
    cs_pct = analysis.get("cs_percentage", 0)
    medical_pct = analysis.get("medical_percentage", 0)
    if cs_pct > 50:
        recommendations.extend([
            {"category": "Computer Science", "career": "Software Developer", "description": "Build applications and software systems", "average_salary": "PKR 45,000-80,000/month"},
            {"category": "Computer Science", "career": "Data Scientist", "description": "Analyze data and build predictive models", "average_salary": "PKR 50,000-90,000/month"}
        ])
    if medical_pct > 50:
        recommendations.extend([
            {"category": "Medical", "career": "Doctor (MBBS)", "description": "Diagnose and treat patients", "average_salary": "PKR 60,000-150,000/month"},
            {"category": "Medical", "career": "Dental Surgeon", "description": "Provide dental care and treatment", "average_salary": "PKR 50,000-120,000/month"}
        ])
    if analysis.get("both_percentage", 0) > 30:
        recommendations.append({"category": "Interdisciplinary", "career": "Biomedical Engineering", "description": "Combine engineering and medical principles", "average_salary": "PKR 55,000-100,000/month"})
    if not recommendations:
        recommendations = [{"category": "Exploratory", "career": "Research Analyst", "description": "Explore multiple fields before deciding", "average_salary": "PKR 35,000-60,000/month"}]
    return recommendations
    return matched_universities