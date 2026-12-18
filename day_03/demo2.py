
import streamlit as st
import os
from dotenv import load_dotenv
import requests

# Load API key from .env
load_dotenv()

st.title("My Weather App")

# Get API key
api_key = os.getenv("OPENWEATHER_API_KEY")

city = st.text_input("City")

if st.button("Get Weather"):

    if not city.strip():
        st.warning("Please enter a city name.")

    elif not api_key:
        st.error("API key not found. Check your .env file.")

    else:
        WEATHER_URL = "https://api.openweathermap.org/data/2.5/weather"

        weather_params = {
            "q": city.strip(),
            "appid": api_key,
            "units": "metric"
        }

        try:
            resp = requests.get(
                WEATHER_URL,
                params=weather_params,
                timeout=10
            )

            resp.raise_for_status()

            result = resp.json()

            st.success("Weather fetched successfully!")
            st.json(result)

        except requests.RequestException as err:
            st.error("Error: " + str(err))
