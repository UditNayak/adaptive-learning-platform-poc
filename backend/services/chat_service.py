from llm.factory import get_llm


def generate_chat_response(level: str, topic: str, question: str) -> str:
    llm = get_llm()

    prompt = f"""
    You are an adaptive learning assistant.

    The student is learning: {topic}
    Skill level: {level}

    The student asks:
    {question}

    Provide a clear, helpful explanation tailored to their level.
    Keep it concise but educational.
    """

    return llm.generate(prompt)