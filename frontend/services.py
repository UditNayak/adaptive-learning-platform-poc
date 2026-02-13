import requests
import os

API_BASE_URL = os.getenv("API_BASE_URL", "http://backend:8000/api")


def generate_content(level: str, topic: str) -> dict:
    response = requests.post(
        f"{API_BASE_URL}/content",
        json={
            "level": level,
            "topic": topic
        }
    )

    response.raise_for_status()
    return response.json()


def remediate(level: str, topic: str, selected_answer: str) -> dict:
    response = requests.post(
        f"{API_BASE_URL}/remediate",
        json={
            "level": level,
            "topic": topic,
            "selected_answer": selected_answer
        }
    )

    response.raise_for_status()
    return response.json()


def ask_doubt(level: str, topic: str, question: str) -> dict:
    response = requests.post(
        f"{API_BASE_URL}/chat",
        json={
            "level": level,
            "topic": topic,
            "question": question
        }
    )

    response.raise_for_status()
    return response.json()
