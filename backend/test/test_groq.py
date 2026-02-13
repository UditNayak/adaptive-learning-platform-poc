from llm.factory import get_llm

def test_groq():
    llm = get_llm()
    response = llm.generate("Say hello in one sentence.")
    print("Groq response:")
    print(response)


if __name__ == "__main__":
    test_groq()