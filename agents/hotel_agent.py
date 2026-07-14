from services.gemini_service import ask_gemini

def hotel_recommendation(destination):
    prompt = f"""
    You are an expert hotel recommendation assistant.

    A traveler is visiting {destination}.

    Recommend:

    1. Budget Hotels (3)
    2. Mid-range Hotels (3)
    3. Luxury Hotels (3)
    4. Best Areas to Stay
    5. Average Cost Per Night
    6. Booking Tips

    Rules:
    - Use headings and bullet points.
    - Keep the response under 250 words.
    - Do not write long introductions or conclusions.
    """

    return ask_gemini(prompt)