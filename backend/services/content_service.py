from llm.factory import get_llm


def generate_explanation(level: str, topic: str) -> str:
    llm = get_llm()

    prompt = f"""
    You are an adaptive learning assistant.

    Generate a {level} level explanation for the topic: {topic}.

    Keep it clear, structured, and educational.
    """

    return llm.generate(prompt)


def generate_quiz(level: str, topic: str) -> dict:
    llm = get_llm()

    prompt = f"""
    Create one multiple choice question for {level} level about {topic}.

    Return strictly in this JSON format:

    {{
      "question": "...",
      "options": ["A", "B", "C", "D"],
      "correct_answer": "...",
      "hint": "..."
    }}
    """

    response = llm.generate(prompt)

    # For now we assume LLM returns valid JSON.
    # We will improve parsing robustness later.
    import json
    return json.loads(response)


def generate_content(level: str, topic: str) -> dict:
    explanation = generate_explanation(level, topic)
    quiz = generate_quiz(level, topic)

    return {
        "explanation": explanation,
        "resources": {
            "videos": [],
            "articles": []
        },
        "quiz": quiz
    }
