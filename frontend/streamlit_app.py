"""
Adaptive Learning Platform - Main Application
Interactive learning assistant with adaptive content.
"""

import streamlit as st
from components import (
    render_header,
    render_level_selector,
    render_topic_input,
    render_explanation,
    render_resources_section,
    render_test_understanding_button,
    render_quiz,
    render_answer_feedback,
    render_hint_section,
    render_retry_button,
    render_remediation_section,
    render_remediation_content,
    render_chat_history,
    render_loading
)
from services import generate_content, remediate, ask_doubt
from state import (
    initialize_state,
    update_level,
    set_content,
    show_quiz_section,
    submit_answer,
    retry_quiz,
    toggle_hint,
    set_remediation,
    add_to_chat_history
)


def inject_custom_css():
    """Inject theme-compatible custom CSS for sticky elements."""
    st.markdown(
        """
        <style>
        /* Sticky level selector at top center - theme compatible */
        .stRadio {
            position: sticky;
            top: 0;
            z-index: 999;
            background-color: var(--background-color);
            padding: 1rem 0;
            display: flex;
            justify-content: center;
            box-shadow: 0 2px 6px rgba(0, 0, 0, 0.05);
            margin-bottom: 1rem;
        }
        
        /* Center radio buttons */
        .stRadio > div {
            display: flex;
            justify-content: center;
        }
        
        /* Clean chat input positioning - theme compatible */
        .stChatInput {
            position: sticky;
            bottom: 0;
            background-color: var(--background-color);
            padding: 1rem 0;
            box-shadow: 0 -2px 6px rgba(0, 0, 0, 0.05);
        }
        </style>
        """,
        unsafe_allow_html=True
    )


def main():
    """
    Main application entry point.
    Orchestrates the UI flow and state management.
    """
    # Configure page
    st.set_page_config(
        page_title="Adaptive Learning Platform",
        page_icon="🎓",
        layout="centered",
        initial_sidebar_state="collapsed"
    )
    
    # Initialize session state
    initialize_state()
    
    # Inject custom CSS
    inject_custom_css()
    
    # Level selection (sticky at top center)
    selected_level = render_level_selector()
    if selected_level != st.session_state.level:
        update_level(selected_level)
        st.rerun()
    
    # Render header
    render_header()
    st.markdown("---")
    
    # Topic input
    topic = render_topic_input()
    st.session_state.topic = topic
    
    # Generate content button
    col1, col2, col3 = st.columns([1, 2, 1])
    with col2:
        generate_clicked = st.button(
            "🚀 Generate Content",
            type="primary",
            disabled=not topic.strip(),
            use_container_width=True
        )
    
    # Handle content generation
    if generate_clicked and topic.strip():
        render_loading()
        
        # Mock API call
        content = generate_content(st.session_state.level, topic)
        set_content(content)
        st.rerun()
    
    # Display content if available
    if st.session_state.content:
        st.markdown("---")
        content = st.session_state.content
        
        # Show explanation
        render_explanation(content['explanation'])
        
        # Show resources section (placeholder for future)
        if content.get('resources'):
            render_resources_section(content['resources'])
        
        # Show chat history if any
        if st.session_state.chat_history:
            render_chat_history(st.session_state.chat_history)
        
        # Show "Test My Understanding" button if quiz not shown yet
        if not st.session_state.show_quiz:
            test_clicked = render_test_understanding_button()
            if test_clicked:
                show_quiz_section()
                st.rerun()
        
        # Show quiz if requested
        if st.session_state.show_quiz:
            st.markdown("---")
            quiz_data = content['quiz']
            selected_option, submit_clicked = render_quiz(quiz_data)
            
            # Hint section (always visible when quiz is shown)
            hint_clicked = render_hint_section(quiz_data['hint'])
            if hint_clicked:
                toggle_hint()
                st.rerun()
            
            # Handle quiz submission
            if submit_clicked and selected_option:
                submit_answer(selected_option, quiz_data['correct_answer'])
                st.rerun()
            
            # Show feedback if answered
            if st.session_state.quiz_state['answered']:
                st.markdown("---")
                is_correct = st.session_state.quiz_state['is_correct']
                render_answer_feedback(is_correct, quiz_data['correct_answer'])
                
                # Retry button
                retry_clicked = render_retry_button()
                if retry_clicked:
                    retry_quiz()
                    st.rerun()
                
                # For incorrect answers, show remediation option
                if not is_correct:
                    remediate_clicked = render_remediation_section()
                    if remediate_clicked:
                        # Mock API call for remediation
                        remediation_data = remediate(
                            st.session_state.level,
                            topic,
                            st.session_state.quiz_state['selected_option']
                        )
                        set_remediation(remediation_data)
                        st.rerun()
                    
                    # Display remediation if requested
                    if st.session_state.show_remediation and st.session_state.remediation_content:
                        st.markdown("---")
                        render_remediation_content(st.session_state.remediation_content)
        
        # Chat input (always available after content is generated)
        st.markdown("---")
        user_question = st.chat_input("Have some doubt? Ask here...")
        
        if user_question:
            # Add user question to chat history
            add_to_chat_history("user", user_question)
            
            # Get response from mock API
            response_data = ask_doubt(
                st.session_state.level,
                topic,
                user_question
            )
            
            # Add assistant response to chat history
            add_to_chat_history("assistant", response_data['response'])
            
            st.rerun()


if __name__ == "__main__":
    main()
