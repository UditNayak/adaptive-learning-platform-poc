from services.chat_service import generate_chat_response


def test_chat():
    response = generate_chat_response(
        level="Beginner",
        topic="Binary Search",
        question="Why does it need to be sorted?"
    )

    print("Chat Response:")
    print(response)


if __name__ == "__main__":
    test_chat()