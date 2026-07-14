from agents.master_agent import master_plan
from agents.destination_agent import recommend_destination
from services.image_service import get_place_images
from services.map_service import create_map
from agents.weather_agent import weather_recommendation
from services.pdf_service import create_pdf

from streamlit_folium import folium_static 
import streamlit as st


def plan_trip(
    destination,
    preferences,
    days,
    budget,
    food_preference,
    destination_known,
    travel_purpose,
    travel_with,
    number_of_travelers,
    hotel_preference,
    transport_mode
):

    st.title("✈️ Your AI Travel Planner")

    # ---------------- Destination Recommendation ---------------- #

    if destination_known == "No":

        st.header("🌍 Recommended Destinations")

        recommendations = recommend_destination(preferences)

        st.write(recommendations)

        return

    # ---------------- Trip Summary ---------------- #

    st.subheader("📋 Trip Summary")

    col1, col2 = st.columns(2)

    with col1:
        st.write(f"📍 Destination: {destination}")
        st.write(f"🗓 Days: {days}")
        st.write(f"💰 Budget: ₹{budget}")
        st.write(f"👥 Travelers: {number_of_travelers}")

    with col2:
        st.write(f"🎯 Purpose: {travel_purpose}")
        st.write(f"🚶 Travelling With: {travel_with}")
        st.write(f"🏨 Hotel: {hotel_preference}")
        st.write(f"🚗 Transport: {transport_mode}")

    st.divider()

    # ---------------- Destination Gallery ---------------- #

    st.subheader(f"📸 Explore {destination}")

    images = get_place_images(destination)

    if images:

        col1, col2 = st.columns(2)

        for i, image in enumerate(images):

            if i % 2 == 0:
                with col1:
                    st.image(
                        image,
                        use_container_width=True
                    )

            else:
                with col2:
                    st.image(
                        image,
                        use_container_width=True
                    )

    st.divider()
    
    st.subheader("🌦️ Live Weather")

    weather = weather_recommendation(destination)

    st.markdown(weather)

    st.divider()
    
    st.divider()

# ---------------- Interactive Map ---------------- #

    st.subheader("🗺️ Destination Map")

    travel_map = create_map(destination)

    if travel_map:
 
      folium_static(
        travel_map,
        width=1000,
        height=500,
        
  )
    

    else:

     st.warning("Unable to load the destination map.")
    
    # ---------------- AI Travel Plan ---------------- #

    st.info("🤖 AI is creating your personalized travel plan...")

    plan = master_plan(
        destination=destination,
        days=days,
        budget=budget,
        food_preference=food_preference,
        travel_purpose=travel_purpose,
        travel_with=travel_with,
        number_of_travelers=number_of_travelers,
        hotel_preference=hotel_preference,
        transport_mode=transport_mode
    )




    st.markdown(plan)

    pdf_file = create_pdf(plan)

    with open(pdf_file, "rb") as file:
     pdf_data = file.read()

    st.download_button(
      label="📄 Download Travel Plan (PDF)",
      data=pdf_data,
      file_name="AI_Travel_Plan.pdf",
      mime="application/pdf",
      on_click="ignore"
)






    st.success("✅ Trip Planning Completed!")
    
    