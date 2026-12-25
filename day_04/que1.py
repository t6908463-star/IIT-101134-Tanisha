
import requests
import os
import time
from dotenv import load_dotenv

load_dotenv()

GROQ_URL = "https://api.groq.com/openai/v1/chat/completions"
GROQ_API_KEY = os.getenv("GROQ_API_KEY")
GROQ_MODEL = "openai/gpt-oss-20b"

OLLAMA_URL = "http://127.0.0.1:11434/v1/chat/completions"
OLLAMA_MODEL = "llama3.2:latest"

if not GROQ_API_KEY:
    print("Groq API key not found. Check your .env file.")
    exit()

groq_headers = {
    "Content-Type": "application/json",
    "Authorization": f"Bearer {GROQ_API_KEY.strip()}"
}

ollama_headers = {
    "Content-Type": "application/json"
}

while True:

    question = input("\nAsk any question (exit to stop): ")

    if question.lower() == "exit":
        print("Thank you!")
        break

    groq_body = {
        "model": GROQ_MODEL,
        "messages": [
            {
                "role": "user",
                "content": question
            }
        ]
    }

    ollama_body = {
        "model": OLLAMA_MODEL,
        "messages": [
            {
                "role": "user",
                "content": question
            }
        ]
    }

    try:

        # Groq API
        start_time = time.time()

        groq_response = requests.post(
            GROQ_URL,
            json=groq_body,
            headers=groq_headers,
            timeout=60
        )

        groq_response.raise_for_status()

        groq_result = groq_response.json()

        groq_answer = groq_result["choices"][0]["message"]["content"]

        groq_time = time.time() - start_time

        # Ollama API
        start_time = time.time()

        ollama_response = requests.post(
            OLLAMA_URL,
            json=ollama_body,
            headers=ollama_headers,
            timeout=120
        )

        ollama_response.raise_for_status()

        ollama_result = ollama_response.json()

        ollama_answer = ollama_result["choices"][0]["message"]["content"]

        ollama_time = time.time() - start_time

        # Display Groq response
        print("\n========== GROQ RESPONSE ==========")
        print(groq_answer)
        print("Groq Time:", round(groq_time, 2), "seconds")

        # Display Ollama response
        print("\n========== OLLAMA RESPONSE ==========")
        print(ollama_answer)
        print("Ollama Time:", round(ollama_time, 2), "seconds")

        # Compare speed
        print("\n========== SPEED COMPARISON ==========")

        if groq_time < ollama_time:
            print("Groq is faster.")

        elif ollama_time < groq_time:
            print("Ollama is faster.")

        else:
            print("Both took almost the same time.")

    except requests.exceptions.HTTPError as err:
        print("HTTP ERROR:", err)

        if 'groq_response' in locals():
            print("Groq:", groq_response.text)

        if 'ollama_response' in locals():
            print("Ollama:", ollama_response.text)

    except requests.exceptions.RequestException as err:
        print("REQUEST ERROR:", err)

    except Exception as err:
        print("ERROR:", err)
