from geopy.geocoders import Nominatim
import folium


def create_map(destination):

    try:

        geolocator = Nominatim(user_agent="ai_travel_planner")

        location = geolocator.geocode(destination)

        if not location:
            return None

        travel_map = folium.Map(
            location=[location.latitude, location.longitude],
            zoom_start=12
        )

        folium.Marker(
            [location.latitude, location.longitude],
            popup=f"📍 {destination}",
            tooltip=destination,
            icon=folium.Icon(color="red", icon="info-sign")
        ).add_to(travel_map)

        return travel_map

    except Exception:
        return None