from services.gemini_service import ask_gemini


def budget_recommendation(destination):

    prompt = f"""
You are an expert travel budget planner.

The traveler is visiting {destination}.

Give a SHORT and PROFESSIONAL budget summary.

Include only:

• Average Daily Budget
• Budget Traveler
• Mid-range Traveler
• Luxury Traveler
• Hotel Cost per Night
• Food Cost per Day
• Local Transport Cost
• 3 Money Saving Tips

Use bullet points only.

Keep the response under 200 words.
"""

    return ask_gemini(prompt)