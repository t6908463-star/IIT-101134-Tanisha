#Q3:Create a Streamlit application that takes a city name as input from the user. Fetch the current weather using a Weather API and use an LLM to explain the weather conditions in simple English.
import streamlit as st
import requests
import os
from dotenv import load_dotenv

# Load API keys from .env file
load_dotenv()

WEATHER_API_KEY = os.getenv("OPENWEATHER_API_KEY")
GROQ_API_KEY = os.getenv("GROQ_API_KEY")

# Streamlit page configuration
st.set_page_config(
    page_title="Weather AI App",
    page_icon="🌤️"
)

st.title("🌤️ AI Weather Assistant")
st.write("Enter a city name to check its current weather.")

# Take city name from user
city = st.text_input("Enter City Name")

# When user clicks the button
if st.button("Get Weather"):

    if city.strip() == "":
        st.warning("Please enter a city name.")

    elif not WEATHER_API_KEY or not GROQ_API_KEY:
        st.error("API keys are missing. Check your .env file.")

    else:
        try:
            # Step 1: Fetch weather using OpenWeatherMap API

            weather_url = "https://api.openweathermap.org/data/2.5/weather"

            params = {
                "q": city,
                "appid": WEATHER_API_KEY,
                "units": "metric"
            }

            response = requests.get(
                weather_url,
                params=params,
                timeout=15
            )

            # Check whether API request was successful
            if response.status_code != 200:
                st.error("Unable to fetch weather. Check city name or API key.")

            else:
                weather_data = response.json()

                # Extract weather details
                temperature = weather_data["main"]["temp"]
                feels_like = weather_data["main"]["feels_like"]
                humidity = weather_data["main"]["humidity"]
                wind_speed = weather_data["wind"]["speed"]
                condition = weather_data["weather"][0]["description"]

                # Display weather information
                st.subheader(f"Weather in {city.title()}")

                col1, col2 = st.columns(2)

                col1.metric("Temperature", f"{temperature} °C")
                col2.metric("Feels Like", f"{feels_like} °C")

                col1.metric("Humidity", f"{humidity}%")
                col2.metric("Wind Speed", f"{wind_speed} m/s")

                st.write("Weather Condition:", condition)

                # Step 2: Send weather details to Groq LLM

                groq_url = "https://api.groq.com/openai/v1/chat/completions"

                headers = {
                    "Authorization": f"Bearer {GROQ_API_KEY}",
                    "Content-Type": "application/json"
                }

                payload = {
                    "model": "openai/gpt-oss-120b",
                    "messages": [
                        {
                            "role": "system",
                            "content": (
                                "You are a helpful weather assistant. "
                                "Explain weather conditions in very simple English."
                            )
                        },
                        {
                            "role": "user",
                            "content": f"""
                            Explain the current weather in {city}.

                            Temperature: {temperature} degree Celsius
                            Feels Like: {feels_like} degree Celsius
                            Humidity: {humidity} percent
                            Wind Speed: {wind_speed} meter per second
                            Condition: {condition}

                            Explain:
                            1. What the weather is like.
                            2. Whether it is hot, cold or pleasant.
                            3. What clothes or precautions are suitable.

                            Use simple English.
                            """
                        }
                    ],
                    "temperature": 0.7
                }

                # Call Groq API
                with st.spinner("AI is explaining the weather..."):

                    llm_response = requests.post(
                        groq_url,
                        headers=headers,
                        json=payload,
                        timeout=60
                    )

                # Display LLM explanation
                if llm_response.status_code == 200:

                    result = llm_response.json()

                    explanation = result["choices"][0]["message"]["content"]

                    st.subheader("🤖 AI Weather Explanation")
                    st.write(explanation)

                else:
                    st.error(f"Groq API Error: {llm_response.text}")

        except requests.exceptions.RequestException as e:
            st.error(f"Network Error: {e}")

        except Exception as e:
            st.error(f"Error: {e}")
