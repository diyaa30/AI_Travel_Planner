import os
import requests
from dotenv import load_dotenv

load_dotenv()

PEXELS_API_KEY = os.getenv("PEXELS_API_KEY")
def get_place_images(place_name):

    url = "https://api.pexels.com/v1/search"

    headers = {
        "Authorization": PEXELS_API_KEY
    }

    params = {
        "query": f"{place_name} famous tourist place",
        "per_page": 4,
        "orientation": "landscape"
    }

    try:
        response = requests.get(
            url,
            headers=headers,
            params=params,
            timeout=10
        )

        response.raise_for_status()

        data = response.json()

        images = []

        for photo in data.get("photos", []):
            images.append(photo["src"]["large2x"])

        return images

    except requests.exceptions.RequestException as e:
        print(f"Pexels API Error: {e}")
        return []