
import streamlit as st
import os
from dotenv import load_dotenv
import requests

load_dotenv()
API_KEY = os.getenv("OPENWEATHER_API_KEY")

st.title("Login and Weather Application")

# Initialize session states
if "logged_in" not in st.session_state:
    st.session_state.logged_in = False

if "logged_out" not in st.session_state:
    st.session_state.logged_out = False


# LOGIN PAGE
if not st.session_state.logged_in:

    if st.session_state.logged_out:
        st.success("Thank you for using our Weather App!")

    st.title("Login Page")

    with st.form("login_form"):

        username = st.text_input("Username")
        password = st.text_input("Password", type="password")

        submitted = st.form_submit_button("Login")

        if submitted:

            if username and username == password:
                st.session_state.logged_in = True
                st.session_state.logged_out = False
                st.rerun()

            else:
                st.error("Invalid username or password")


# WEATHER PAGE
else:

    st.title("Weather Page")

    city = st.text_input("Enter city name:")

    if st.button("Get Weather"):

        if not city:
            st.warning("Please enter a city name")

        elif not API_KEY:
            st.error("API key not found. Check your .env file.")

        else:

            WEATHER_URL = "https://api.openweathermap.org/data/2.5/weather"

            weather_params = {
                "q": city,
                "appid": API_KEY,
                "units": "metric"
            }

            try:
                response = requests.get(
                    WEATHER_URL,
                    params=weather_params,
                    timeout=15
                )

                if response.status_code == 200:

                    data = response.json()

                    st.subheader(f"Weather in {data['name']}")

                    st.write("Temperature:", data["main"]["temp"], "°C")

                    st.write("Feels Like:", data["main"]["feels_like"], "°C")

                    st.write("Humidity:", data["main"]["humidity"], "%")

                    st.write("Weather:", data["weather"][0]["description"])

                    st.write("Wind Speed:", data["wind"]["speed"], "m/s")

                else:
                    st.error("City not found or API request failed.")

            except requests.exceptions.RequestException as e:
                st.error(f"Network Error: {e}")


    # LOGOUT BUTTON (outside Get Weather condition)
    if st.button("Logout"):

        st.session_state.logged_in = False
        st.session_state.logged_out = True

        st.rerun()
