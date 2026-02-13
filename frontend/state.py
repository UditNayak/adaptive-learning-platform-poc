"""
Session State Management
Handles Streamlit session state initialization and updates.
"""

import streamlit as st


def initialize_state():
    """
    Initialize session state variables if they don't exist.
    This should be called at the start of the app.
    """
    if 'level' not in st.session_state:
        st.session_state.level = "Beginner"
    
    if 'topic' not in st.session_state:
        st.session_state.topic = ""
    
    if 'content' not in st.session_state:
        st.session_state.content = None
    
    if 'show_quiz' not in st.session_state:
        st.session_state.show_quiz = False
    
    if 'quiz_state' not in st.session_state:
        st.session_state.quiz_state = {
            'answered': False,
            'selected_option': None,
            'is_correct': None
        }
    
    if 'show_hint' not in st.session_state:
        st.session_state.show_hint = False
    
    if 'show_remediation' not in st.session_state:
        st.session_state.show_remediation = False
    
    if 'remediation_content' not in st.session_state:
        st.session_state.remediation_content = None
    
    if 'chat_history' not in st.session_state:
        st.session_state.chat_history = []


def reset_quiz_state():
    """Reset quiz-related state when generating new content."""
    st.session_state.show_quiz = False
    st.session_state.quiz_state = {
        'answered': False,
        'selected_option': None,
        'is_correct': None
    }
    st.session_state.show_hint = False
    st.session_state.show_remediation = False
    st.session_state.remediation_content = None


def reset_chat_history():
    """Reset chat history when generating new content."""
    st.session_state.chat_history = []


def update_level(new_level: str):
    """Update user level and reset content."""
    if st.session_state.level != new_level:
        st.session_state.level = new_level
        st.session_state.content = None
        reset_quiz_state()
        reset_chat_history()


def set_content(content: dict):
    """Store generated content in session state."""
    st.session_state.content = content
    reset_quiz_state()
    reset_chat_history()


def show_quiz_section():
    """Show the quiz section."""
    st.session_state.show_quiz = True


def submit_answer(selected_option: str, correct_answer: str):
    """Process answer submission."""
    st.session_state.quiz_state['answered'] = True
    st.session_state.quiz_state['selected_option'] = selected_option
    st.session_state.quiz_state['is_correct'] = (selected_option == correct_answer)


def retry_quiz():
    """Reset quiz state to allow reattempt."""
    st.session_state.quiz_state = {
        'answered': False,
        'selected_option': None,
        'is_correct': None
    }
    st.session_state.show_hint = False
    st.session_state.show_remediation = False
    st.session_state.remediation_content = None


def toggle_hint():
    """Show or hide hint."""
    st.session_state.show_hint = not st.session_state.show_hint


def set_remediation(remediation_data: dict):
    """Store remediation content."""
    st.session_state.remediation_content = remediation_data
    st.session_state.show_remediation = True


def add_to_chat_history(role: str, message: str):
    """Add a message to chat history."""
    st.session_state.chat_history.append({
        "role": role,
        "message": message
    })
