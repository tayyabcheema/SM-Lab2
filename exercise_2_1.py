import requests
import os
from dotenv import load_dotenv

load_dotenv()
api_key = os.getenv("OPENAI_API_KEY")
if not api_key:
    raise ValueError("OPENAI_API_KEY not found in .env")

endpoint = "https://api.openai.com/v1/chat/completions"

headers = {
    "Authorization": f"Bearer {api_key}",
    "Content-Type": "application/json"
}

body = {
    "model": "gpt-3.5-turbo",
    "messages": [
        {"role": "system", "content": "You are a precise assistant."},
        {"role": "user", "content": "What is the capital of France?"}
    ],
    "temperature": 0.1,
    "max_tokens": 20
}

response = requests.post(endpoint, headers=headers, json=body)

if response.status_code == 200:
    data = response.json()
    answer = data["choices"][0]["message"]["content"]
    print("Answer:", answer)
else:
    print("Error:", response.status_code, response.text)