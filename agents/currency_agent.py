from services.gemini_service import ask_gemini

def currency_information(destination):
    prompt = f"""
    You are an expert travel currency assistant.

    A traveler is visiting {destination}.

    Provide:

    1. Currency Name
    2. Currency Symbol
    3. Exchange Rate (against USD and INR)
    4. Payment Methods (Cash/Card/UPI if available)
    5. ATM Availability
    6. Currency Exchange Tips
    7. Common Money Scams to Avoid

    Rules:
    - Use headings and bullet points.
    - Keep the response under 200 words.
    - Do not write introductions or conclusions.
    """

    return ask_gemini(prompt)