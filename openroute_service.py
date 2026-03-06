import os
from dotenv import load_dotenv
import openrouteservice

# Load env variables
load_dotenv()

API_KEY = os.getenv("OPENROUTE_API_KEY")
# print(f"Using OpenRouteService API Key: {API_KEY}")
# Create client
client = openrouteservice.Client(key=API_KEY)


def get_route_distance_duration(start_coords, end_coords):
    coords = [start_coords, end_coords]
    try:
        routes = client.directions(coords)

    except Exception as e:
        print(f"Error occurred: {e}")
        return None

    distance = routes["routes"][0]["summary"]["distance"] / 1000
    duration = routes["routes"][0]["summary"]["duration"] / 60

    return {
        "distance_km": round(distance, 2),
        "duration_min": round(duration, 2)
    }