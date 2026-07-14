from services.gemini_service import ask_gemini

def recommend_destination(preferences):
    prompt = f"""
    You are an expert travel planner.

    Recommend 5 travel destinations based on:
    {preferences}

    For each destination include:
    - Why visit
    - Best time
    - Estimated budget
    """

    return ask_gemini(prompt)