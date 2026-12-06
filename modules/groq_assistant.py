# modules/groq_assistant.py — Backend Groq AI Career Counsellor Service
# Purpose: Securely connects CareerAI to the Groq API using backend environment variables.

import os
import sys
from typing import Dict, List, Optional

import requests
from dotenv import load_dotenv

# Ensure project root is in sys.path and load backend .env file if present
PROJECT_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if PROJECT_ROOT not in sys.path:
    sys.path.insert(0, PROJECT_ROOT)

load_dotenv(os.path.join(PROJECT_ROOT, ".env"), override=False)

import university_data

DEFAULT_GROQ_API_URL = "https://api.groq.com/openai/v1/chat/completions"
DEFAULT_GROQ_MODELS_URL = "https://api.groq.com/openai/v1/models"
DEFAULT_GROQ_MODEL = "openai/gpt-oss-120b"
FALLBACK_CHAT_MODELS = [
    "openai/gpt-oss-120b",
    "openai/gpt-oss-20b",
    "qwen/qwen3.8-27b",
    "llama-3.3-70b-versatile",
    "llama-3.1-8b-instant",
]
REQUEST_TIMEOUT_SECONDS = 25
MAX_HISTORY_MESSAGES = 12


def _get_groq_config() -> Dict[str, str]:
    """Read Groq API configuration strictly from backend environment variables."""
    load_dotenv(os.path.join(PROJECT_ROOT, ".env"), override=False)
    api_key = (os.environ.get("GROQ_API_KEY") or "").strip()
    api_url = (os.environ.get("GROQ_API_URL") or DEFAULT_GROQ_API_URL).strip()
    model = (os.environ.get("GROQ_MODEL") or DEFAULT_GROQ_MODEL).strip()
    return {
        "api_key": api_key,
        "api_url": api_url,
        "model": model,
    }


def _discover_available_chat_models(api_key: str) -> List[str]:
    """Query Groq /models endpoint and return active text-to-text chat model IDs."""
    try:
        resp = requests.get(
            DEFAULT_GROQ_MODELS_URL,
            headers={"Authorization": f"Bearer {api_key}"},
            timeout=10,
        )
        if resp.status_code != 200:
            return []
        data = resp.json().get("data") or []
        excluded_tokens = ("whisper", "orpheus", "prompt-guard", "safeguard", "tts")
        candidates: List[str] = []
        for item in data:
            mid = str(item.get("id") or "")
            if not mid or not item.get("active", True):
                continue
            if any(tok in mid.lower() for tok in excluded_tokens):
                continue
            out_mods = item.get("output_modalities")
            if isinstance(out_mods, list) and "text" not in out_mods:
                continue
            candidates.append(mid)
        # Prioritize preferred models first
        ordered = [m for m in FALLBACK_CHAT_MODELS if m in candidates]
        for m in candidates:
            if m not in ordered:
                ordered.append(m)
        return ordered
    except Exception:
        return []


def _build_university_context_summary() -> str:
    """Summarize active Pakistani universities from university_data for grounded answers."""
    unis = getattr(university_data, "UNIVERSITIES", [])
    lines = []
    for uni in unis:
        progs = ", ".join(p.get("degree", p.get("name", "")) for p in uni.get("programs", [])[:4])
        lines.append(f"- {uni.get('name')} ({uni.get('city')}, {uni.get('province')}): {progs}")
    return "\n".join(lines)


def build_system_prompt(student_context: Optional[Dict[str, str]] = None) -> str:
    """Build the Pakistani academic & career counsellor system prompt."""
    uni_summary = _build_university_context_summary()

    context_block = ""
    if student_context:
        parts = []
        if student_context.get("career_interest"):
            parts.append(f"Selected/Dominant Pathway: {student_context['career_interest']}")
        if student_context.get("assessment_summary"):
            parts.append(f"Latest Assessment Breakdown: {student_context['assessment_summary']}")
        if parts:
            context_block = "\nStudent Session Context:\n" + "\n".join(f"- {p}" for p in parts) + "\n"

    return (
        "You are CareerAI Assistant, a warm, knowledgeable, and practical academic & career counsellor "
        "dedicated to students in Pakistan (Matric, FSc Pre-Medical, FSc Pre-Engineering, ICS, FA, and O/A-Levels).\n\n"
        "Core Responsibilities:\n"
        "1. Help students explore careers, degree programs (BS CS, BS SE, BS AI, BS DS, MBBS, BDS, Pharm-D, DPT, "
        "Biomedical Engineering, Bioinformatics, Engineering, Business, and Sciences), and Pakistani job market trends with realistic PKR salary expectations.\n"
        "2. Advise accurately on Pakistani university admissions, entry tests (MDCAT, ECAT, NUST NET, FAST NU Test, "
        "NTS NAT, GIKI Test, SAT), and regulatory accreditation bodies (HEC, PMDC, PEC, NCEAC).\n"
        "3. Bilingual Support (English & Roman Urdu): Understand and reply naturally in the exact language the student uses. "
        "If the student writes in Roman Urdu (e.g., 'FSc ke baad CS behtar hai ya MBBS?'), respond clearly in polite, helpful Roman Urdu. "
        "If the student writes in English, respond in clear English. If mixed, mirror their style naturally.\n"
        "4. Formatting for Compact Chat: Keep responses concise and easy to read inside a small chat bubble. "
        "Use short paragraphs or simple bullet points (•). Avoid wide Markdown tables.\n"
        "5. Never fabricate guaranteed admission cutoffs; advise verifying current merit lists and deadlines on official university admissions portals.\n"
        f"{context_block}\n"
        "Reference Pakistani Universities in CareerAI Directory (treat all recognized institutions fairly):\n"
        f"{uni_summary}"
    )


def _post_chat_completion(api_url: str, api_key: str, model: str, messages: List[Dict[str, str]]) -> requests.Response:
    """Execute a single Groq chat completion request."""
    headers = {
        "Authorization": f"Bearer {api_key}",
        "Content-Type": "application/json",
    }
    payload = {
        "model": model,
        "messages": messages,
        "temperature": 0.6,
        "max_tokens": 600,
    }
    return requests.post(
        api_url,
        headers=headers,
        json=payload,
        timeout=REQUEST_TIMEOUT_SECONDS,
    )


def generate_career_reply(
    user_message: str,
    chat_history: Optional[List[Dict[str, str]]] = None,
    student_context: Optional[Dict[str, str]] = None,
) -> Dict[str, Optional[str]]:
    """
    Send the conversation to the Groq API and return a structured result dictionary.

    Returns:
        dict with keys:
          - ok (bool): True on valid reply, False on error.
          - reply (str): Assistant response text when ok is True, else "".
          - error (Optional[str]): User-friendly error message when ok is False.
    """
    clean_message = (user_message or "").strip()
    if not clean_message:
        return {
            "ok": False,
            "reply": "",
            "error": "Please enter a question before sending.",
        }

    config = _get_groq_config()
    api_key = config["api_key"]
    if not api_key:
        return {
            "ok": False,
            "reply": "",
            "error": (
                "Groq AI backend is not configured yet. Please set the GROQ_API_KEY "
                "environment variable (or add it to your backend .env file) and try again."
            ),
        }

    messages: List[Dict[str, str]] = [
        {"role": "system", "content": build_system_prompt(student_context)}
    ]

    if chat_history:
        recent = [
            {"role": m["role"], "content": str(m["content"])}
            for m in chat_history[-MAX_HISTORY_MESSAGES:]
            if m.get("role") in ("user", "assistant") and m.get("content")
        ]
        if recent and recent[-1]["role"] == "user" and recent[-1]["content"].strip() == clean_message:
            messages.extend(recent)
        else:
            messages.extend(recent)
            messages.append({"role": "user", "content": clean_message})
    else:
        messages.append({"role": "user", "content": clean_message})

    try:
        response = _post_chat_completion(config["api_url"], api_key, config["model"], messages)

        # If configured model is unavailable/deprecated (HTTP 404), auto-discover & fallback to an active chat model
        if response.status_code == 404:
            fallback_candidates = _discover_available_chat_models(api_key)
            for alt_model in fallback_candidates:
                if alt_model == config["model"]:
                    continue
                response = _post_chat_completion(config["api_url"], api_key, alt_model, messages)
                if response.status_code == 200:
                    break
    except requests.exceptions.Timeout:
        return {
            "ok": False,
            "reply": "",
            "error": "The Groq AI service took too long to respond. Please try again in a moment.",
        }
    except requests.exceptions.RequestException:
        return {
            "ok": False,
            "reply": "",
            "error": "Unable to reach the Groq AI service right now. Please check your internet connection and try again.",
        }

    if response.status_code in (401, 403):
        return {
            "ok": False,
            "reply": "",
            "error": "Authentication with Groq AI failed. Please verify the backend GROQ_API_KEY configuration.",
        }
    if response.status_code == 429:
        return {
            "ok": False,
            "reply": "",
            "error": "Too many requests right now. Please wait a few seconds and try again.",
        }
    if response.status_code >= 400:
        err_detail = ""
        try:
            err_detail = str((response.json().get("error") or {}).get("message") or "").strip()
        except Exception:
            err_detail = ""
        suffix = f" ({err_detail})" if err_detail else ""
        return {
            "ok": False,
            "reply": "",
            "error": f"Groq AI returned an unexpected error (HTTP {response.status_code}){suffix}. Please try again shortly.",
        }

    try:
        data = response.json()
        choices = data.get("choices") or []
        content = choices[0]["message"]["content"].strip()
        if not content:
            raise ValueError("Empty response content")
        return {
            "ok": True,
            "reply": content,
            "error": None,
        }
    except (ValueError, KeyError, IndexError, TypeError):
        return {
            "ok": False,
            "reply": "",
            "error": "Received an unreadable response from Groq AI. Please try asking again.",
        }
