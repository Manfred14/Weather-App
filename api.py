import requests
from src.config import API_KEY, BASE_URL

def get_current_weather(city):
    """Fetch current weather data for a given city."""
    url = f"{BASE_URL}weather?q={city}&appid={API_KEY}&units=metric"
    response = requests.get(url)
    if response.status_code != 200:
        return None
    return response.json()
