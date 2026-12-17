
from app.llm import get_groq_chat_model


def main():

    print("Connecting to Groq...")

    llm = get_groq_chat_model()

    prompt = """
    You are assisting with a cybersecurity compliance project.

    Explain NIST SP 800-53 IA-2 (Identification and
    Authentication).

    Provide:
    1. Purpose of the control.
    2. Three examples of evidence from a Java
       Spring Boot application.
    3. Explain why evidence is important for
       compliance assessment.

    Do not claim that an application is compliant
    without reviewing actual evidence.
    """

    response = llm.invoke(prompt)

    print("\nGroq connection successful!")
    print(f"Model: {llm.model_name}")

    print("\nModel response:")
    print(response.content)


if __name__ == "__main__":
    main()
