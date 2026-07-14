from services.gemini_service import ask_gemini

def itinerary_recommendation(destination, days):
    prompt = f"""
    You are an expert travel itinerary planner.

    A traveler is visiting {destination} for {days} days.

    Create a day-wise itinerary.

    For each day include:
    1. Morning Activity
    2. Afternoon Activity
    3. Evening Activity
    4. Recommended Food
    5. Travel Tips

    Rules:
    - Make the itinerary realistic.
    - Avoid repeating places.
    - Use headings and bullet points.
    - Keep the response concise.
    """

    return ask_gemini(prompt)