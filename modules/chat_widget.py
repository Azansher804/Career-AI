# modules/chat_widget.py — Floating Groq AI Career Assistant Chat Bubble
# Purpose: Renders a minimal fixed bottom-right emerald chat bubble and compact responsive chat window across all pages.

import html
import re
from typing import Dict, List
import streamlit as st

from modules import groq_assistant

INITIAL_GREETING = (
    "Assalam-o-Alaikum! I'm your CareerAI Assistant. Ask me in English or Roman Urdu "
    "about Pakistani universities, degree programs (CS, MBBS, Engineering), entry tests "
    "(MDCAT, ECAT, NET), or career guidance!"
)


def init_chat_state() -> None:
    """Initialize chat widget state keys in session_state."""
    if "groq_chat_open" not in st.session_state:
        st.session_state.groq_chat_open = False
    if "groq_chat_messages" not in st.session_state:
        st.session_state.groq_chat_messages = [
            {"role": "assistant", "content": INITIAL_GREETING, "is_error": False}
        ]


def _toggle_chat() -> None:
    """Toggle compact chat window open/closed when floating bubble is clicked."""
    st.session_state.groq_chat_open = not st.session_state.get("groq_chat_open", False)


def _close_chat() -> None:
    """Close compact chat window when header close button is clicked."""
    st.session_state.groq_chat_open = False


def _get_student_context() -> Dict[str, str]:
    """Build non-sensitive student context from current session for tailored counselling."""
    ctx: Dict[str, str] = {}
    interest = st.session_state.get("career_interest")
    if interest:
        ctx["career_interest"] = str(interest)
    analysis = st.session_state.get("analysis")
    if isinstance(analysis, dict) and analysis:
        cs = analysis.get("cs_percentage", 0)
        med = analysis.get("medical_percentage", 0)
        both = analysis.get("both_percentage", 0)
        ctx["assessment_summary"] = f"CS {cs}%, Medical {med}%, Interdisciplinary {both}%"
    return ctx


def _format_message_html(msg: Dict[str, object]) -> str:
    """Render a single user, assistant, or error message bubble with safe HTML escaping."""
    role = msg.get("role", "assistant")
    is_error = bool(msg.get("is_error", False))
    safe_text = html.escape(str(msg.get("content", "")))
    safe_text = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", safe_text)
    safe_text = safe_text.replace("\n", "<br>")

    if role == "user":
        return f'<div class="careerai-msg-row careerai-msg-user"><div class="careerai-bubble careerai-bubble-user">{safe_text}</div></div>'
    if is_error:
        return f'<div class="careerai-msg-row careerai-msg-assistant"><div class="careerai-bubble careerai-bubble-error">⚠️ {safe_text}</div></div>'
    return f'<div class="careerai-msg-row careerai-msg-assistant"><div class="careerai-bubble careerai-bubble-assistant">{safe_text}</div></div>'


def _typing_indicator_html() -> str:
    """Return animated 3-dot typing indicator HTML."""
    return (
        '<div class="careerai-msg-row careerai-msg-assistant">'
        '<div class="careerai-bubble careerai-bubble-assistant careerai-typing-bubble" aria-label="Assistant is typing">'
        '<span class="careerai-dot"></span>'
        '<span class="careerai-dot"></span>'
        '<span class="careerai-dot"></span>'
        '</div>'
        '</div>'
    )


@st.fragment
def render_floating_chat() -> None:
    """Render the fixed bottom-right floating chat bubble and compact Groq AI chat window."""
    init_chat_state()
    is_open = bool(st.session_state.get("groq_chat_open", False))

    with st.container(key="careerai_chat_dock"):
        # Compact chat window placed directly above the floating bubble
        with st.container(key="careerai_chat_window"):
            state_class = "careerai-chat-state-open" if is_open else "careerai-chat-state-closed"
            st.markdown(f'<div class="{state_class}" style="display:none;"></div>', unsafe_allow_html=True)

            # Compact emerald header with close button
            with st.container(key="careerai_chat_header"):
                h_col1, h_col2 = st.columns([5.2, 1], gap="small")
                with h_col1:
                    st.markdown(
                        '<div class="careerai-header-info">'
                        '<div class="careerai-header-title">🎓 CareerAI Assistant</div>'
                        '<div class="careerai-header-subtitle">Pakistani Career & Admission Guide</div>'
                        '</div>',
                        unsafe_allow_html=True,
                    )
                with h_col2:
                    st.button(
                        "",
                        icon=":material/close:",
                        key="careerai_chat_close_btn",
                        on_click=_close_chat,
                        help="Close chat",
                        use_container_width=True,
                    )

            # Scrollable message history area
            messages_box = st.container(
                height=295,
                border=False,
                key="careerai_chat_messages",
                autoscroll=True,
            )
            with messages_box:
                history: List[Dict[str, object]] = st.session_state.get("groq_chat_messages", [])
                if history:
                    rendered = "".join(_format_message_html(m) for m in history)
                    st.markdown(f'<div class="careerai-msg-list">{rendered}</div>', unsafe_allow_html=True)
                live_turn_slot = st.empty()

            # Input bar with explicit Send button
            with st.container(key="careerai_chat_form"):
                with st.form("careerai_chat_input_form", clear_on_submit=True, border=False):
                    in_col, btn_col = st.columns([4.1, 1.35], gap="small")
                    with in_col:
                        user_input = st.text_input(
                            "Ask CareerAI",
                            placeholder="Ask in English or Roman Urdu...",
                            key="careerai_chat_text_input",
                            label_visibility="collapsed",
                        )
                    with btn_col:
                        submitted = st.form_submit_button(
                            "Send",
                            type="primary",
                            use_container_width=True,
                        )

            if submitted:
                prompt_text = (user_input or "").strip()
                if not prompt_text:
                    live_turn_slot.markdown(
                        _format_message_html({
                            "role": "assistant",
                            "content": "Please type a question first (English or Roman Urdu).",
                            "is_error": True,
                        }),
                        unsafe_allow_html=True,
                    )
                else:
                    user_msg = {"role": "user", "content": prompt_text, "is_error": False}
                    st.session_state.groq_chat_messages.append(user_msg)

                    # Immediately show user message + animated typing indicator while Groq API runs
                    user_html = _format_message_html(user_msg)
                    live_turn_slot.markdown(
                        f'<div class="careerai-msg-list">{user_html}{_typing_indicator_html()}</div>',
                        unsafe_allow_html=True,
                    )

                    result = groq_assistant.generate_career_reply(
                        user_message=prompt_text,
                        chat_history=st.session_state.groq_chat_messages,
                        student_context=_get_student_context(),
                    )

                    if result.get("ok") and result.get("reply"):
                        assistant_msg = {
                            "role": "assistant",
                            "content": str(result["reply"]),
                            "is_error": False,
                        }
                    else:
                        assistant_msg = {
                            "role": "assistant",
                            "content": str(result.get("error") or "Something went wrong. Please try again."),
                            "is_error": True,
                        }

                    st.session_state.groq_chat_messages.append(assistant_msg)
                    live_turn_slot.markdown(
                        f'<div class="careerai-msg-list">{user_html}{_format_message_html(assistant_msg)}</div>',
                        unsafe_allow_html=True,
                    )

        # Minimal circular emerald green floating chat bubble
        with st.container(key="careerai_chat_fab"):
            st.button(
                "",
                icon=":material/chat:",
                key="careerai_chat_fab_btn",
                on_click=_toggle_chat,
                help="CareerAI Assistant",
            )
