from services.gemini_service import ask_gemini

def food_recommendation(destination, food_preference):
    prompt = f"""
    You are an expert food and travel guide.

    A traveler is visiting {destination}.

    Food Preference:
    {food_preference}

    Based on the preference, provide:

    1. Famous local dishes
    2. Best restaurants or food streets
    3. Average meal price
    4. Must-try desserts
    5. Popular local drinks
    6. Food tips for travelers

    Rules:
    - If preference is Vegetarian, recommend only vegetarian food.
    - If preference is Vegan, recommend only vegan food.
    - If preference is Non-Vegetarian, recommend only non-vegetarian food.
    - If preference is No Preference, include Vegetarian, Vegan, and Non-Vegetarian options.

    Use headings and bullet points.
    Keep the response under 250 words.
    Do not write long introductions or conclusions.
    """

    return ask_gemini(prompt)