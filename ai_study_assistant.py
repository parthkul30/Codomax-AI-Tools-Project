from google import genai
import os

# Get API key
api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    raise ValueError(
        "API key not found. Please set GEMINI_API_KEY."
    )

# Connect to Gemini
client = genai.Client(api_key=api_key)


def ai_study_assistant(question):
    try:
        response = client.models.generate_content(
            model="gemini-3.5-flash",
            contents=f"""
            You are a friendly AI Study Assistant.
            Explain the following question in simple language
            with examples wherever useful.

            Question: {question}
            """
        )

        return response.text

    except Exception as error:
        return f"Error: {error}"


print("Welcome to AI Study Assistant!")
print("Type 'exit' to close the assistant.")

while True:
    question = input("\nEnter your question: ").strip()

    if question.lower() == "exit":
        print("Thank you for using AI Study Assistant!")
        break

    if not question:
        print("Please enter a question.")
        continue

    print("\nThinking...")

    answer = ai_study_assistant(question)

    print("\nAI Response:")
    print(answer)
