from services.gemini_service import ask_gemini

def image_search_query(destination):
    prompt = f"""
    You are a travel expert.

    A traveler wants beautiful photos of {destination}.

    Return ONLY a list of the 10 most famous tourist attractions.

    Do not explain anything.
    Return only the place names.
    One place per line.
    """

    return ask_gemini(prompt)