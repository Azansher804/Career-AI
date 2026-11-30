# modules/question_bank.py — CareerAI Question Bank
# Purpose: Store a diverse collection of assessment questions.
# Concepts: Unique question IDs, categorization, career tags, scoring weights.

QUESTION_BANK = [
    {
        "id": "q01",
        "category": "interests",
        "dimension": "problem-solving",
        "question": "When confronted with a complex problem, which type of challenge excites you more?",
        "options": [
            ("cs", "Building a logical algorithm, debugging code, or designing a step-by-step automated script."),
            ("medical", "Diagnosing root symptoms, understanding biological causes, and helping a living organism recover."),
            ("both", "Creating tech-driven devices or software tools specifically designed to solve medical problems.")
        ],
        "career_tags": ["cs", "medical", "both"],
        "scoring_weights": {"cs": 1, "medical": 1, "both": 2}
    },
    {
        "id": "q02",
        "category": "environment",
        "dimension": "work_preference",
        "question": "What kind of daily work setting feels most natural and appealing to you?",
        "options": [
            ("cs", "Working on computers, high-performance workstations, code repositories, and collaborative tech teams."),
            ("medical", "A hospital, clinical ward, patient consultation room, or biochemistry research laboratory."),
            ("both", "A biomedical engineering lab or biotech firm testing diagnostic hardware and software.")
        ],
        "career_tags": ["cs", "medical", "both"],
        "scoring_weights": {"cs": 1, "medical": 1, "both": 2}
    }
]

CATEGORY_DIMENSION_MAP = {
    "interests": "problem-solving",
    "environment": "work_preference"
}

CAREER_DIMENSION_MAP = {
    "cs": "cs",
    "medical": "medical",
    "both": "both"
}

BANK_METADATA = {
    "total_questions": 2,
    "categories": ["interests", "environment"],
    "dimensions": ["problem-solving", "work_preference"],
    "career_tags": ["cs", "medical", "both"]
}
