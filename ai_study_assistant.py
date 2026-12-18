from google import genai
import os

api_key = os.getenv("from google import genai
import os

api_key = os.getenv("AQ.Ab8RN6Lt_sQoeigp8Y-jVmZNOrHHcDUoyJ4qbv6mmi2Gm-isOA")

if not api_key:
    raise ValueError("Please set your GEMINI_API_KEY environment variable.")

client = genai.Client(api_key=api_key)

def ai_study_assistant(question):
    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=f"""
        You are a friendly AI Study Assistant.
        Explain the following question in simple language
        with examples wherever useful.

        Question: {question}
        """
    )

    return response.text


print("Welcome to AI Study Assistant!")

while True:
    question = input("\nEnter your question (or type exit): ")

    if question.lower() == "exit":
        print("Thank you for using AI Study Assistant!")
        break

    answer = ai_study_assistant(question)
    print("\nAI Response:")
    print(answer)")

if not api_key:
    raise ValueError("Please set your GEMINI_API_KEY environment variable.")

client = genai.Client(api_key=api_key)

def ai_study_assistant(question):
    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=f"""
        You are a friendly AI Study Assistant.
        Explain the following question in simple language
        with examples wherever useful.

        Question: {question}
        """
    )

    return response.text


print("Welcome to AI Study Assistant!")

while True:
    question = input("\nEnter your question (or type exit): ")

    if question.lower() == "exit":
        print("Thank you for using AI Study Assistant!")
        break

    answer = ai_study_assistant(question)
    print("\nAI Response:")
    print(answer)
