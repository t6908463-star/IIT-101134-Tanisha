# 3. Design a Streamlit-based application with a sidebar to switch between Groq and Ollama. The app should accept a user question and display responses using Groq’s cloud LLM and a locally running Ollama model.

import streamlit as st
import requests
import os
from dotenv import load_dotenv

load_dotenv()

st.set_page_config(
    page_title="LLM Comparison APP",
    page_icon="🤖"
)

st.title("LLM application")
st.write("Ask question using Groq or Ollama")

st.sidebar.title("Select LLM")

choice=st.sidebar.radio(
    "Choose your model: ",
    ["Groq","Ollama"]
)
question = st.text_area("Enter your question: ")
if st.button("Submit"):
    if question.strip()=="":
        st.warning("Please enter a question")
    else:
        if choice == "Groq":
            st.subheader("Groq response")

            url="https://api.groq.com/openai/v1/chat/completions"

            headers={
                "Authorization": "Bearer " + os.getenv("GROQ_API_KEY"),
                "Content-Type": "application/json"
            }
            data = {
                "model":"openai/gpt-oss-20b",
                "messages": [
                    {"role":"user","content":question}
                ]
            }
            try:
                response = requests.post(
                    url,
                    headers=headers,
                    json=data
                )

                response.raise_for_status()

                result = response.json()

                answer = result["choices"][0]["message"]["content"]

                st.success(answer)

            except requests.exceptions.RequestException as e:
                st.error(f"Groq Error: {e}")

        # OLLAMA LOCAL LLM
        elif choice == "Ollama":

            st.subheader("Ollama Response")

            url = "http://localhost:11434/api/chat"

            data = {
                "model": "llama3.2",
                "messages": [
                    {"role": "user", "content": question}
                ],
                "stream": False
            }

            try:
                response = requests.post(
                    url,
                    json=data
                )

                response.raise_for_status()

                result = response.json()

                answer = result["message"]["content"]

                st.success(answer)

            except requests.exceptions.RequestException as e:
                st.error(f"Ollama Error: {e}")

            