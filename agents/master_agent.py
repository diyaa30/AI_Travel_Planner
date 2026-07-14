from services.gemini_service import ask_gemini


def master_plan(
    destination,
    days,
    budget,
    food_preference,
    travel_purpose,
    travel_with,
    number_of_travelers,
    hotel_preference,
    transport_mode
):
    budget_per_person = budget / max(number_of_travelers, 1)
    prompt = f"""
You are an expert luxury AI travel planner.

Create a COMPLETE personalized travel plan.

Trip Details

📍 Destination: {destination}

🗓 Duration: {days} Days

💰 Total Budget: ₹{budget}

👤 Number of Travelers: {number_of_travelers}

💵 Budget Per Person: ₹{budget_per_person:.2f}

🍽 Food Preference: {food_preference}

🎯 Purpose of Travel: {travel_purpose}

👥 Travelling With: {travel_with}

🏨 Preferred Accommodation: {hotel_preference}

🚗 Preferred Transport: {transport_mode}

Use all the above information while planning.

Format exactly like this:


# 💰 Budget Breakdown

Using the total budget of ₹{budget} for {number_of_travelers} traveler(s):

- Budget Per Person
- Hotel Cost
- Food Cost
- Local Transport Cost
- Activities Cost
- Shopping Budget (Optional)
- Money Saving Tips

# 🏨 Hotels
Recommend 3 hotels according to:
- Budget
- Number of Travelers
- Hotel Preference

# 🍽 Food
- Breakfast
- Lunch
- Dinner
- Famous Dessert
- Famous Drink
- Must Try Local Food

# 🚗 Transportation
Recommend the best local transportation.

# 🗓 Day Wise Itinerary

Create a detailed itinerary considering:
- Purpose of Travel
- Number of Travelers
- Travel Companion

Day 1
- Morning
- Afternoon
- Evening

Day 2
...

# 🎒 Packing Guide

# 🛡 Safety Tips

# 📸 Top Tourist Attractions

List the Top 8 Attractions with one-line descriptions.

# 💡 Extra Travel Tips

Keep the response beautiful, professional, well-structured and under 700 words.
"""

    return ask_gemini(prompt)