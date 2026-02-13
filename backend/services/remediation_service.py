from llm.factory import get_llm


def generate_remediation(level: str, topic: str, selected_answer: str) -> str:
    llm = get_llm()

    prompt = f"""
    A student answered a quiz question incorrectly.

    Topic: {topic}
    Level: {level}
    Selected wrong answer: {selected_answer}

    Provide a clear explanation correcting the misunderstanding.
    Focus on clarifying the concept and why the chosen answer is incorrect.
    """

    return llm.generate(prompt)
