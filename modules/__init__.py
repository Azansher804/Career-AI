# CareerAI modules package
# Purpose: Shared modular backend and UI utilities for CareerAI

from modules import database
from modules import career_logic
from modules import university_data
from modules import ui
from modules import groq_assistant
from modules import chat_widget

__all__ = [
    "database",
    "career_logic",
    "university_data",
    "ui",
    "groq_assistant",
    "chat_widget",
]