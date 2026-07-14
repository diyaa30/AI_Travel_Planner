import os
import time
from dotenv import load_dotenv
from google import genai

# Load environment variables
load_dotenv()

# Get Gemini API key
api_key = os.getenv("GEMINI_API_KEY")

# Create Gemini client
client = genai.Client(api_key=api_key)


def ask_gemini(prompt):
    """
    Sends a prompt to Gemini and returns the generated response.
    Retries automatically if the server is temporarily unavailable.
    """

    for attempt in range(5):
        try:
            response = client.models.generate_content(
                model="gemini-2.5-flash",
                contents=prompt
            )

            return response.text

        except Exception as e:
            error_message = str(e)

            # Retry only for temporary server errors
            if "503" in error_message or "UNAVAILABLE" in error_message:
                print(f"\nGemini server is busy. Retrying ({attempt + 1}/3)...")
                time.sleep(8)
            else:
                print("\nGemini Error:")
                print(error_message)
                return "Failed to get response from Gemini."

    return "Gemini servers are currently busy. Please try again after a few minutes."