from services.gemini_service import ask_gemini

def packing_recommendation(destination):
    prompt = f"""
    You are an expert travel packing assistant.

    A traveler is visiting {destination}.

    Recommend:

    1. Essential Clothing
    2. Travel Documents
    3. Electronics to Carry
    4. Medicines and First Aid
    5. Weather-Specific Items
    6. Things to Avoid Packing
    7. Packing Tips

    Rules:
    - Use headings and bullet points.
    - Keep the response under 200 words.
    - Do not write introductions or conclusions.
    """

    return ask_gemini(prompt)