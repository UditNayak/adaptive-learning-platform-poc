from services.remediation_service import generate_remediation


def test_remediation():
    result = generate_remediation(
        level="Beginner",
        topic="Binary Search",
        selected_answer="O(n)"
    )

    print("Remediation:")
    print(result)


if __name__ == "__main__":
    test_remediation()
