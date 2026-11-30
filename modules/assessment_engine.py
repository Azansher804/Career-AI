# modules/assessment_engine.py — CareerAI Assessment Engine
# Purpose: Dynamic question selection and assessment management.
# Concepts: Question bank selection, randomization, deduplication, session tracking.
# Preserved from original design - enhanced for dynamic question selection.

import random
from modules.question_bank import QUESTION_BANK, BANK_METADATA, CATEGORY_DIMENSION_MAP, CAREER_DIMENSION_MAP

# Ensure question bank is loaded
if not QUESTION_BANK:
    raise ValueError("Question bank is empty. Please check question_bank.py.")

# Minimum questions per assessment
MIN_QUESTIONS = 6

# Track recently used question sets per session (in-memory)
_recently_used_sets = []


def get_question_bank():
    """Return the global question bank."""
    return QUESTION_BANK


def get_bank_metadata():
    """Return metadata about the question bank."""
    return BANK_METADATA


def select_questions(num_questions=None, avoid_recent=True, recent_count=3):
    """
    Select a balanced set of questions for a new assessment.
    
    Args:
        num_questions: Number of questions to select (6-10 preferred).
        avoid_recent: Whether to avoid questions used in recent assessments.
        recent_count: Number of recent assessments to check for avoidance.
    
    Returns:
        list: Selected question dictionaries.
    """
    if num_questions is None:
        num_questions = min(10, max(MIN_QUESTIONS, len(QUESTION_BANK) // 5))
    
    num_questions = min(num_questions, len(QUESTION_BANK))
    
    # Filter questions by available categories to ensure balance
    available_questions = QUESTION_BANK[:]
    
    # Avoid recently used questions if possible
    if avoid_recent and recently_used_sets:
        recently_used_ids = set()
        for recent_set in recent_count:
            if recent_set:
                recently_used_ids.update(recent_set)
        available_questions = [q for q in available_questions if q["id"] not in recently_used_ids]
    
    # If we've exhausted unique questions, allow reuse after clearing the recent track
    if len(available_questions) < num_questions:
        available_questions = QUESTION_BANK[:]
        recently_used_sets = []
    
    # Select random questions without replacement
    selected = random.sample(available_questions, min(num_questions, len(available_questions)))
    
    # Shuffle the order for this assessment
    random.shuffle(selected)
    
    # Track this set for future deduplication
    global _recently_used_sets
    _recently_used_sets.append([q["id"] for q in selected])
    
    # Keep only recent sets (last 3 assessments)
    if len(_recently_used_sets) > 3:
        _recently_used_sets = _recently_used_sets[-3:]
    
    return selected


def get_question_by_id(question_id):
    """Retrieve a question from the bank by its unique ID."""
    for q in QUESTION_BANK:
        if q["id"] == question_id:
            return q
    return None


def get_dimension_for_tag(tag):
    """Map a career tag to its corresponding dimension."""
    return CAREER_DIMENSION_MAP.get(tag, "both")


def calculate_career_scores(user_responses):
    """
    Calculate career compatibility scores from user responses.
    
    Args:
        user_responses: List of answer tuples (tag, weight) from the assessment.
    
    Returns:
        dict: Scores for cs (Computer Science) and medical dimensions.
    """
    cs_score = 0
    medical_score = 0
    
    for tag, weight in user_responses:
        dimension = CAREER_DIMENSION_MAP.get(tag, "both")
        if dimension == "cs":
            cs_score += weight
        elif dimension == "medical":
            medical_score += weight
        else:  # both
            cs_score += weight // 2
            medical_score += weight // 2
    
    total = cs_score + medical_score
    if total == 0:
        cs_score = medical_score = 50  # Default split
    
    return {
        "cs_percentage": round((cs_score / total) * 100, 2),
        "medical_percentage": round((medical_score / total) * 100, 2),
        "both_percentage": round(100 - (cs_percentage + medical_percentage), 2)
    }


def validate_question_set(question_set):
    """
    Validate that a selected question set meets quality criteria.
    
    Args:
        question_set: List of question dictionaries.
    
    Returns:
        bool: True if the set is valid, False otherwise.
    """
    if not question_set:
        return False
    
    if len(question_set) < MIN_QUESTIONS:
        return False
    
    # Check for duplicates
    ids = [q["id"] for q in question_set]
    if len(ids) != len(set(ids)):
        return False
    
    # Check that all questions have required fields
    for q in question_set:
        if not all(k in q for k in ["id", "question", "options", "career_tags"]):
            return False
    
    return True