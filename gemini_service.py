
import os

from dotenv import load_dotenv
from google import genai


# Load environment variables from the project root .env file
load_dotenv()

# Read the Gemini API key
api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    raise ValueError(
        "GEMINI_API_KEY not found. Check your .env file."
    )

# Initialize Gemini client
client = genai.Client(api_key=api_key)



def generate_response(prompt):
    """
    Send a prompt to Gemini and return its response.
    Handle API errors gracefully.
    """

    try:
        response = client.models.generate_content(
            model="gemini-3.5-flash-lite",
            contents=prompt
        )

        if not response.text:
            raise ValueError("Gemini returned an empty response.")

        return response.text

    except Exception as error:
        raise RuntimeError(
            f"Gemini API request failed: {error}"
        ) from error



if __name__ == "__main__":

    test_prompt = "Explain Retrieval-Augmented Generation in two sentences."

    print("Sending request to Gemini...")

    answer = generate_response(test_prompt)

    print("\nGemini response:\n")
    print(answer)
