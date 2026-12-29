#Q1:Design a Streamlit-based ChatBot application with a sidebar to switch between Groq and Ollama. The app should accept a user question and display responses using Groq’s cloud LLM and a locally running LM Studio model. Also maintain and display the complete chat history of user questions and model responses. 

import streamlit as st
import requests
import os
from dotenv import load_dotenv

load_dotenv()

st.set_page_config(
    page_title="AI ChatBot",
    page_icon="🤖"
)

st.title("AI ChatBot")

if "messages" not in st.session_state:
    st.session_state.messages = []

# Sidebar
st.sidebar.title("Settings")

model_choice = st.sidebar.radio(
    "Select LLM",
    ["Groq", "LM Studio"]
)

st.sidebar.write("Selected Model:", model_choice)

if st.sidebar.button("Clear Chat History"):
    st.session_state.messages = []
    st.rerun()

def groq_response(question):

    url = "https://api.groq.com/openai/v1/chat/completions"

    headers = {
        "Authorization": "Bearer " + os.getenv("GROQ_API_KEY"),
        "Content-Type": "application/json"
    }

    data = {
        "model": "openai/gpt-oss-20b",
        "messages": [
            {
                "role": "user",
                "content": question
            }
        ]
    }

    response = requests.post(
        url,
        headers=headers,
        json=data
    )

    response.raise_for_status()

    result = response.json()

    return result["choices"][0]["message"]["content"]

def lmstudio_response(question):

    url = "http://localhost:1234/v1/chat/completions"

    headers = {
        "Content-Type": "application/json"
    }

    data = {
        "model": "local-model",
        "messages": [
            {
                "role": "user",
                "content": question
            }
        ],
        "temperature": 0.7
    }

    response = requests.post(
        url,
        headers=headers,
        json=data
    )

    response.raise_for_status()

    result = response.json()

    return result["choices"][0]["message"]["content"]

st.subheader("Chat History")

for message in st.session_state.messages:

    with st.chat_message(message["role"]):
        st.write(message["content"])

question = st.chat_input("Ask me anything...")

if question:

    st.session_state.messages.append({
        "role": "user",
        "content": question
    })

    with st.chat_message("user"):
        st.write(question)

    with st.chat_message("assistant"):

        with st.spinner("Generating response..."):

            try:
                if model_choice == "Groq":
                    answer = groq_response(question)
                else:
                    answer = lmstudio_response(question)

                st.write(answer)
                st.session_state.messages.append({
                    "role": "assistant",
                    "content": answer
                })

            except requests.exceptions.RequestException as e:

                st.error(f"API Error: {e}")

            except Exception as e:

                st.error(f"Error: {e}")
