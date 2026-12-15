r"""Python Zero-to-Practice | A1 Python projects | Lesson 05: 05. Weather Information App

Look up the current weather for any city with the free Open-Meteo service. No
API key is needed.

Run:  python A1_05_weather_information_app.py

Expected output:
    Example output:
    Tokyo, Tokyo (Japan): 12.4°C, Wind speed: 7.8 km/h (Updated: 2026-12-13T15:00)
"""

# pip install requests
# Uses Open-Meteo: free, and no API key needed
# requests calls web services
import requests

def get_weather_open_meteo(city_name):
    # Step 1: Translate city name to coordinates (latitude & longitude) using a free geocoding service
    geocode_url = f"https://geocoding-api.open-meteo.com/v1/search?name={city_name}&count=1&language=en&format=json"
    geo_response = requests.get(geocode_url, timeout=10)
    geo_response.raise_for_status()
    geo_data = geo_response.json()

    # No results means the city name was not found
    if not geo_data.get("results"):
        return f"Could not find coordinates for city: {city_name}"

    # Take the first match and read its position and name
    location = geo_data["results"][0]
    lat = location["latitude"]
    lon = location["longitude"]
    resolved_name = f"{location['name']}, {location.get('admin1', '')} ({location.get('country', '')})"

    # Step 2: Query Open-Meteo for the weather at these coordinates
    weather_url = "https://api.open-meteo.com/v1/forecast"
    params = {
        "latitude": lat,
        "longitude": lon,
        "current_weather": "true"
    }
    weather_response = requests.get(weather_url, params=params, timeout=10)
    weather_response.raise_for_status()
    weather_data = weather_response.json()

    current = weather_data["current_weather"]

    # Keep only the values we want to show
    return {
        "city": resolved_name,
        "temp": current["temperature"],
        "windspeed": current["windspeed"],
        "time": current["time"]
    }

# Run the code for a different city (e.g., Tokyo)
try:
    weather = get_weather_open_meteo("Tokyo")
    # A dictionary means success; a string is an error message
    if isinstance(weather, dict):
        print(f"{weather['city']}: {weather['temp']}°C, Wind speed: {weather['windspeed']} km/h (Updated: {weather['time']})")
    else:
        print(weather)
except Exception as e:
    print(f"An error occurred: {e}")
