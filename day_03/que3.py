
import streamlit as st
import pandas as pd
import os
from datetime import datetime
from pandasql import sqldf

# Page configuration
st.set_page_config(page_title="CSV SQL App", layout="wide")

# CSV file names
USER_FILE = "users.csv"
HISTORY_FILE = "userfiles.csv"

# Initialize CSV files
if not os.path.exists(USER_FILE):
    pd.DataFrame(columns=["userid", "username", "password"]).to_csv(
        USER_FILE, index=False
    )

if not os.path.exists(HISTORY_FILE):
    pd.DataFrame(columns=["userid", "filename", "datetime"]).to_csv(
        HISTORY_FILE, index=False
    )


# Read users
def read_users():
    return pd.read_csv(USER_FILE)


# Initialize session state
if "logged_in" not in st.session_state:
    st.session_state.logged_in = False

if "userid" not in st.session_state:
    st.session_state.userid = None

if "username" not in st.session_state:
    st.session_state.username = None


# Sidebar menu
st.sidebar.title("Menu")

if not st.session_state.logged_in:

    menu = st.sidebar.radio(
        "Select Menu",
        ["Home", "Login", "Register"]
    )

else:

    menu = st.sidebar.radio(
        "Select Menu",
        ["Explore CSV", "See History", "Logout"]
    )


# HOME PAGE
if menu == "Home":

    st.title("Welcome to CSV SQL App")
    st.write("Please Login or Register to continue.")


# REGISTER PAGE
elif menu == "Register":

    st.title("User Registration")

    username = st.text_input("Enter Username")
    password = st.text_input("Enter Password", type="password")

    if st.button("Register"):

        users = read_users()

        if username.strip() == "" or password == "":
            st.error("Please enter all details.")

        elif username in users["username"].values:
            st.error("Username already exists.")

        else:
            new_user = pd.DataFrame({
                "userid": [len(users) + 1],
                "username": [username],
                "password": [password]
            })

            users = pd.concat([users, new_user], ignore_index=True)
            users.to_csv(USER_FILE, index=False)

            st.success("Registration successful! Please Login.")


# LOGIN PAGE
elif menu == "Login":

    st.title("User Login")

    username = st.text_input("Username")
    password = st.text_input("Password", type="password")

    if st.button("Login"):

        users = read_users()

        user = users[
            (users["username"] == username) &
            (users["password"] == password)
        ]

        if not user.empty:

            st.session_state.logged_in = True
            st.session_state.userid = int(user.iloc[0]["userid"])
            st.session_state.username = username

            st.success("Login successful!")

            st.rerun()

        else:
            st.error("Invalid username or password.")


# EXPLORE CSV PAGE
elif menu == "Explore CSV":

    st.title("Explore CSV and Execute SQL")

    st.write("Welcome,", st.session_state.username)

    uploaded_file = st.file_uploader(
        "Upload CSV File",
        type=["csv"]
    )

    if uploaded_file is not None:

        df = pd.read_csv(uploaded_file)

        st.subheader("Uploaded CSV Data")
        st.dataframe(df)

        # Save upload history only once per uploaded file
        upload_key = (
            st.session_state.userid,
            uploaded_file.name
        )

        if st.session_state.get("last_upload") != upload_key:

            history = pd.read_csv(HISTORY_FILE)

            new_record = pd.DataFrame({
                "userid": [st.session_state.userid],
                "filename": [uploaded_file.name],
                "datetime": [datetime.now().strftime("%Y-%m-%d %H:%M:%S")]
            })

            history = pd.concat(
                [history, new_record],
                ignore_index=True
            )

            history.to_csv(HISTORY_FILE, index=False)

            st.session_state.last_upload = upload_key

        # SQL query
        query = st.text_area(
            "Enter SQL Query",
            "SELECT * FROM df"
        )

        if st.button("Execute Query"):

            try:
                result = sqldf(query, {"df": df})

                st.subheader("Query Result")
                st.dataframe(result)

            except Exception as e:
                st.error(f"SQL Error: {e}")


# SEE HISTORY PAGE
elif menu == "See History":

    st.title("CSV Upload History")

    history = pd.read_csv(HISTORY_FILE)

    user_history = history[
        history["userid"] == st.session_state.userid
    ]

    if user_history.empty:

        st.info("No CSV files uploaded yet.")

    else:

        st.dataframe(
            user_history,
            use_container_width=True
        )


# LOGOUT PAGE
elif menu == "Logout":

    st.session_state.logged_in = False
    st.session_state.userid = None
    st.session_state.username = None
    st.session_state.pop("last_upload", None)

    st.success("Logged out successfully!")

    st.rerun()
