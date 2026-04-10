import streamlit as st
from utils.logger import get_logger


# Logger Setup

logger = get_logger(__name__)


def init_memory():
    """
    Initializes session-based memory for chat history.
    Runs once per Streamlit session.
    """
    if "chat_history" not in st.session_state:
        st.session_state.chat_history = []
        logger.info("Chat memory initialized")


def add_message(role, content):
    """
    Adds a new message to session memory.

    Args:
        role (str): 'user' or 'model'
        content (str): message content
    """
    if "chat_history" not in st.session_state:
        init_memory()

    st.session_state.chat_history.append({
        "role": role,
        "parts": [content]
    })

    logger.info(f"Added message to memory | role={role}")


def get_history(limit=8):
    """
    Returns the latest N chat messages to preserve context
    while avoiding excessive token usage.

    Args:
        limit (int): number of latest messages to keep

    Returns:
        list: trimmed chat history
    """
    if "chat_history" not in st.session_state:
        init_memory()

    return st.session_state.chat_history[-limit:]


def clear_memory():
    """
    Clears the current session chat history.
    """
    st.session_state.chat_history = []
    logger.info("Chat memory cleared")


def get_full_history():
    """
    Returns the full chat history.
    Useful for debugging or optional future features.
    """
    if "chat_history" not in st.session_state:
        init_memory()

    return st.session_state.chat_history


def get_chat_count():
    """
    Returns the total number of stored chat messages.
    """
    if "chat_history" not in st.session_state:
        init_memory()

    return len(st.session_state.chat_history)