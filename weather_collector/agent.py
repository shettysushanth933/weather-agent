# weather_collector/agent.py

import requests
import streamlit as st
from datetime import datetime

# The function now takes api_key as an argument
# In weather_collector/agent.py
@st.cache_data(ttl=600) # Caches the result for 10 minutes (600 seconds)
def get_weather(city: str, api_key: str):
    """Fetches weather data from the WeatherAPI."""
    if not city:
        return {"error": "City name cannot be empty."}
    if not api_key:
        return {"error": "API key is missing. Please add it to your Streamlit secrets."}

    url = f"http://api.weatherapi.com/v1/current.json?key={api_key}&q={city}&aqi=no"
    
    try:
        resp = requests.get(url)
        resp.raise_for_status()  # This will raise an HTTPError for bad responses (4xx or 5xx)
        
        data = resp.json()
        current = data["current"]
        location = data["location"]
        
        return {
            "timestamp": datetime.now().isoformat(),
            "city": location["name"],
            "region": location["region"],
            "country": location["country"],
            "temp_c": current["temp_c"],
            "humidity": current["humidity"],
            "condition": current["condition"]["text"],
            "icon": "https:" + current["condition"]["icon"]
        }
        
    except requests.exceptions.HTTPError as e:
        # Handle specific API errors, like invalid city name
        if resp.status_code == 400:
            return {"error": f"Could not find weather for '{city}'. Please check the city name."}
        return {"error": "Failed to fetch weather", "status": resp.status_code, "message": str(e)}
    except requests.exceptions.RequestException as e:
        return {"error": "A network error occurred", "message": str(e)}

class WeatherAgent:
    """A simple agent to fetch weather data."""
    def __init__(self, tool):
        self.tool = tool
        # Read the API key from Streamlit's secrets
        self.api_key = st.secrets.get("WEATHER_API_KEY")

    def get_weather(self, city: str):
        return self.tool(city=city, api_key=self.api_key)

# The root_agent is initialized with the get_weather function
root_agent = WeatherAgent(get_weather)