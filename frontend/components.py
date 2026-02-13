"""
Reusable UI Components
Contains modular Streamlit UI components for the learning platform.
"""

import streamlit as st


def render_header():
    """Render the application header."""
    st.title("🎓 Adaptive Learning Platform")
    st.markdown(
        "*Personalized learning experience that adapts to your skill level*"
    )


def render_level_selector():
    """
    Render minimal level selection toggle.
    Returns selected level.
    """
    level = st.radio(
        "level_selector",
        options=["Beginner", "Pro"],
        index=0 if st.session_state.level == "Beginner" else 1,
        horizontal=True,
        label_visibility="collapsed"
    )
    return level


def render_topic_input():
    """
    Render topic input field.
    
    Returns:
        str: Entered topic
    """
    st.subheader("📚 What would you like to learn?")
    topic = st.text_input(
        "Topic",
        value=st.session_state.topic,
        placeholder="e.g., Binary Search, Merge Sort, Hash Tables...",
        label_visibility="collapsed"
    )
    return topic


def render_explanation(explanation: str):
    """Render the explanation section."""
    with st.container():
        st.markdown("### 📖 Explanation")
        st.markdown(explanation)


def render_resources_section(resources: dict):
    """
    Render resources section (videos and articles).
    Currently shows placeholder for future content.
    
    Args:
        resources: Dictionary with 'videos' and 'articles' lists
    """
    if resources and (resources.get('videos') or resources.get('articles')):
        st.markdown("---")
        st.markdown("### 📎 Recommended Resources")
        
        if resources.get('videos'):
            st.markdown("**Videos:**")
            for video in resources['videos']:
                st.markdown(f"- [{video['title']}]({video['url']})")
        
        if resources.get('articles'):
            st.markdown("**Articles:**")
            for article in resources['articles']:
                st.markdown(f"- [{article['title']}]({article['url']})")


def render_test_understanding_button():
    """
    Render button to show quiz section.
    
    Returns:
        bool: Whether button was clicked
    """
    st.markdown("---")
    col1, col2, col3 = st.columns([1, 2, 1])
    with col2:
        clicked = st.button(
            "📝 Test My Understanding",
            type="primary",
            use_container_width=True
        )
    return clicked


def render_quiz(quiz_data: dict):
    """
    Render the quiz section with MCQ.
    
    Args:
        quiz_data: Dictionary containing question, options, correct_answer, hint
    
    Returns:
        tuple: (selected_option, submit_clicked)
    """
    with st.container():
        st.markdown("### ✏️ Quiz")
        st.markdown(f"**{quiz_data['question']}**")
        st.markdown("")
        
        # Radio buttons for options
        selected_option = st.radio(
            "Select your answer:",
            options=quiz_data['options'],
            key="quiz_options",
            label_visibility="collapsed",
            index=None if not st.session_state.quiz_state['answered'] else 
                  quiz_data['options'].index(st.session_state.quiz_state['selected_option'])
                  if st.session_state.quiz_state['selected_option'] in quiz_data['options'] else None
        )
        
        st.markdown("")
        
        # Submit button
        submit_clicked = st.button(
            "Submit Answer",
            type="primary",
            disabled=selected_option is None or st.session_state.quiz_state['answered'],
            use_container_width=True
        )
        
        return selected_option, submit_clicked


def render_answer_feedback(is_correct: bool, correct_answer: str):
    """
    Render feedback after answer submission.
    
    Args:
        is_correct: Whether the answer was correct
        correct_answer: The correct answer
    """
    if is_correct:
        st.success("🎉 Correct! Well done!")
        st.balloons()
    else:
        st.error(f"❌ Incorrect. The correct answer is: **{correct_answer}**")


def render_hint_section(hint: str):
    """
    Render hint section with toggle button.
    Always visible when quiz is shown.
    
    Args:
        hint: The hint text
    
    Returns:
        bool: Whether hint button was clicked
    """
    st.markdown("")
    
    col1, col2 = st.columns([1, 3])
    
    with col1:
        hint_clicked = st.button(
            "💡 Hint" if not st.session_state.show_hint else "🔒 Hide Hint",
            use_container_width=True
        )
    
    if st.session_state.show_hint:
        st.info(f"**Hint:** {hint}")
    
    return hint_clicked


def render_retry_button():
    """
    Render retry quiz button.
    
    Returns:
        bool: Whether retry button was clicked
    """
    st.markdown("")
    col1, col2, col3 = st.columns([1, 2, 1])
    with col2:
        retry_clicked = st.button(
            "🔁 Retry Question",
            use_container_width=True
        )
    return retry_clicked


def render_remediation_section():
    """
    Render remediation button for incorrect answers.
    
    Returns:
        bool: Whether remediation button was clicked
    """
    st.markdown("---")
    st.markdown("**Need more help?**")
    
    remediate_clicked = st.button(
        "🔄 Re-teach Missing Concept",
        type="secondary",
        use_container_width=True,
        disabled=st.session_state.show_remediation
    )
    
    return remediate_clicked


def render_remediation_content(remediation_data: dict):
    """
    Render remediation explanation.
    
    Args:
        remediation_data: Dictionary containing remediation explanation
    """
    st.markdown("### 🧠 Additional Explanation")
    st.info(remediation_data['remediation'])


def render_chat_history(chat_history: list):
    """
    Render chat conversation history.
    
    Args:
        chat_history: List of chat messages with role and message
    """
    if chat_history:
        st.markdown("---")
        st.markdown("### 💬 Your Questions")
        
        for chat in chat_history:
            if chat['role'] == 'user':
                st.markdown(f"**You:** {chat['message']}")
            else:
                st.info(chat['message'])


def render_loading():
    """Render loading spinner."""
    with st.spinner("Generating personalized content..."):
        pass
