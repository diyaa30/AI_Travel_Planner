import sys
import os

sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import streamlit as st
from planner.trip_planner import plan_trip

# ---------------- Page Configuration ---------------- #

st.set_page_config(
    page_title="AI Travel Planner",
    page_icon="🌍",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# ---------------- Load CSS ---------------- #

def load_css():
    css_path = os.path.join(
        os.path.dirname(__file__),
        "styles",
        "style.css"
    )

    with open(css_path) as f:
        st.markdown(
            f"<style>{f.read()}</style>",
            unsafe_allow_html=True
        )

#load_css()

# ---------------- Hero ---------------- #

st.markdown(
    """
    <h1 class='main-title'>✈️ AI Travel Planner</h1>
    """,
    unsafe_allow_html=True
)

st.markdown(
    """
    <p class='subtitle'>
    Discover • Plan • Explore
    </p>
    """,
    unsafe_allow_html=True
)

st.info(
    "🌎 Create personalized travel plans with AI, beautiful attractions, smart budgeting and more."
)

st.image(
    "https://images.pexels.com/photos/3155666/pexels-photo-3155666.jpeg",
    use_container_width=True
)

st.divider()

# ---------------- Quick Info ---------------- #

col1, col2, col3, col4 = st.columns(4)

with col1:
    st.metric("🌍 Destinations", "100+")

with col2:
    st.metric("🏨 Hotels", "1000+")

with col3:
    st.metric("📸 Attractions", "5000+")

with col4:
    st.metric("⭐ AI Powered", "24/7")

st.divider()

# ---------------- User Inputs ---------------- #

st.header("🧳 Plan Your Trip")

destination_known = st.radio(
    "Do you already know your destination?",
    ["Yes", "No"],
    horizontal=True
)

destination = ""
preferences = ""

if destination_known == "Yes":

    destination = st.text_input(
        "📍 Destination",
        placeholder="Example: Paris, France"
    )

else:

    preferences = st.text_area(
        "✨ Describe your dream trip",
        placeholder="Example: Budget trip with mountains, cafes, nature and good food."
    )

col1, col2 = st.columns(2)

with col1:
    days = st.number_input(
        "🗓 Days",
        min_value=1,
        max_value=30,
        value=5
    )

with col2:
    budget = st.number_input(
        "💰 Budget (₹)",
        min_value=1000,
        value=50000,
        step=1000
    )

food_preference = st.selectbox(
    "🍽 Food Preference",
    [
        "Vegetarian",
        "Vegan",
        "Non-Vegetarian",
        "No Preference"
    ]
)

travel_purpose = st.selectbox(
    "🎯 Purpose of Travel",
    [
        "Vacation",
        "Adventure",
        "Honeymoon",
        "Business",
        "Family Trip",
        "Solo Exploration",
        "Pilgrimage"
    ]
)

travel_with = st.selectbox(
    "👥 Who are you travelling with?",
    [
        "Solo",
        "Partner",
        "Family",
        "Friends",
        "Business Colleagues"
    ]
)

number_of_travelers = st.number_input(
    "👤 Number of Travelers",
    min_value=1,
    max_value=20,
    value=1
)

hotel_preference = st.selectbox(
    "🏨 Preferred Accommodation",
    [
        "Budget Hotel",
        "Luxury Hotel",
        "Hostel",
        "Resort",
        "Apartment",
        "No Preference"
    ]
)

transport_mode = st.selectbox(
    "🚗 Preferred Transport",
    [
        "Flight",
        "Train",
        "Bus",
        "Car",
        "No Preference"
    ]
)

st.divider()

# ---------------- Generate Button ---------------- #

if st.button("🚀 Generate Travel Plan", use_container_width=True):

    with st.spinner("🤖 Creating your personalized travel experience..."):

        plan_trip(
            destination=destination,
            preferences=preferences,
            days=days,
            budget=budget,
            food_preference=food_preference,
            destination_known=destination_known,
            travel_purpose=travel_purpose,
            travel_with=travel_with,
            number_of_travelers=number_of_travelers,
            hotel_preference=hotel_preference,
            transport_mode=transport_mode
        )