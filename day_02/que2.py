
# Q2: Create a weather app that takes city input and displays forecast

import requests
import json
import os
from dotenv import load_dotenv

load_dotenv()

try:
    weather_url = "https://api.openweathermap.org/data/2.5/forecast"

    weather_api_key = os.getenv("OpenWeatherKey")

    if not weather_api_key:
        raise ValueError("API key not found in .env file.")

    city = input("Enter city name: ")

    params = {
        "q": city,
        "appid": weather_api_key,
        "units": "metric"
    }

    resp = requests.get(weather_url, params=params, timeout=10)
    resp.raise_for_status()

    result = resp.json()

    print("\nWeather forecast for:", result["city"]["name"])
    print("--------------------------------------")

    for item in result["list"][:4]:
        print("Date and Time:", item["dt_txt"])
        print("Temperature:", item["main"]["temp"], "°C")
        print("Humidity:", item["main"]["humidity"], "%")
        print("Weather:", item["weather"][0]["description"])
        print("Wind Speed:", item["wind"]["speed"], "m/s")
        print("--------------------------------------")

except Exception as err:
    print("Error:", err)
