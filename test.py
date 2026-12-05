
import requests
from dotenv import load_dotenv
import os

load_dotenv()

api_key = os.getenv("HackClub_Key").strip()

response = requests.post(
    "https://ai.hackclub.com/proxy/v1/chat/completions",
    headers={
        "Authorization": f"Bearer {api_key}",
        "Content-Type": "application/json"
    },
    json={
        "model": "qwen/qwen3-32b",
        "messages": [
            {"role": "user", "content": "Hello!"}
        ]
    }
)

print("Status:", response.status_code)
print("Response:", response.text)