from services.gemini_service import ask_gemini


def safety_recommendation(destination):
    prompt = f"""
    You are an expert travel safety advisor.

    A traveler is visiting {destination}.

    Provide:

    1. Overall Safety Level
    2. Common Tourist Scams
    3. Safe Areas to Stay
    4. Areas to Avoid (if any)
    5. Emergency Contact Information
    6. Local Laws and Etiquette
    7. Health and Medical Tips
    8. Safety Tips for Solo Travelers

    Rules:
    - Use headings and bullet points.
    - Keep the response under 250 words.
    - Do not write long introductions or conclusions.
    """

    return ask_gemini(prompt)