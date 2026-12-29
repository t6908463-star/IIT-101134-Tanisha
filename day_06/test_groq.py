
import requests
import os
from dotenv import load_dotenv

load_dotenv()

key = os.getenv("GROQ_API_KEY")

url = "https://api.groq.com/openai/v1/chat/completions"

headers = {
    "Authorization": f"Bearer {key}",
    "Content-Type": "application/json"
}

data = {
    "model": "openai/gpt-oss-120b",
    "messages": [
        {
            "role": "user",
            "content": "What is Artificial Intelligence?"
        }
    ],
    "temperature": 0
}

response = requests.post(
    url,
    headers=headers,
    json=data,
    timeout=120
)

print("Status:", response.status_code)
print("Response:", response.text)
