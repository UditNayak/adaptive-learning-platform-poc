from services.content_service import generate_content


def test_content():
    result = generate_content("Beginner", "Binary Search")

    print("Explanation:")
    print(result["explanation"][:300])
    print("\nQuiz:")
    print(result["quiz"])


if __name__ == "__main__":
    test_content()