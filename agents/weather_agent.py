from services.weather_service import get_weather
from services.gemini_service import ask_gemini


def weather_recommendation(destination):

    weather = get_weather(destination)

    if weather is None:
        return "Unable to fetch live weather at the moment."

    prompt = f"""
    You are an expert travel weather assistant.

    Destination: {destination}

    Live Weather:
    - Temperature: {weather['temperature']}°C
    - Condition: {weather['condition']}
    - Description: {weather['description']}
    - Humidity: {weather['humidity']}%
    - Wind Speed: {weather['wind_speed']} m/s

    Based on the live weather above, provide:
    1. Clothes to Pack
    2. Travel Tips
    3. Outdoor Activity Suggestions

    Keep the response short and use bullet points.
    """

    advice = ask_gemini(prompt)

    return f"""
🌦️ Live Weather

🌡️ Temperature: {weather['temperature']}°C
☁️ Condition: {weather['condition']}
📝 Description: {weather['description']}
💧 Humidity: {weather['humidity']}%
🌬️ Wind Speed: {weather['wind_speed']} m/s

{advice}
"""