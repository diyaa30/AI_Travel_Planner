from services.gemini_service import ask_gemini

def flight_recommendation(destination,budget,number_of_travelers,travel_purpose):
    prompt = f"""
    You are an expert flight travel assistant.

    A traveler wants to fly to {destination}.

    Provide:

    1. Major International Airports
    2. Best Time to Book Flights
    3. Average Flight Cost (Budget, Mid-range, Premium)
    4. Popular Airlines
    5. Money Saving Tips for Flight Booking
    6. Travel Tips for First-Time Visitors

    Rules:
    - Use headings and bullet points.
    - Keep the response under 250 words.
    - Do not write long introductions or conclusions.
    """

    return ask_gemini(prompt)