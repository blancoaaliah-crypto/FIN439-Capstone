import os
import requests

from pathlib import Path
from dotenv import load_dotenv

load_dotenv(Path(__file__).resolve().parent / ".env")

api_key = os.getenv("GENAI_API_KEY")
base_url = os.getenv("GENAI_BASE_URL")
model = os.getenv("GENAI_MODEL")

if not all([api_key, base_url, model]):
    raise ValueError("Missing API configuration in .env")

headers = {
    "Authorization": f"Bearer {api_key}",
    "Content-Type": "application/json",
}

payload = {
    "model": model,
    "messages": [
        {
            "role": "user",
            "content": "Reply with: API connection successful."
        }
    ],
    "stream": False,
}

print("Testing Purdue GenAI Studio...")
print("Model:", model)

try:
    response = requests.post(
        f"{base_url.rstrip('/')}/chat/completions",
        headers=headers,
        json=payload,
        timeout=120,
    )

    print("Status code:", response.status_code)

    if response.status_code == 200:
        result = response.json()
        print("AI response:")
        print(result["choices"][0]["message"]["content"])
    else:
        print("API request failed. Check configuration.")

except requests.RequestException as error:
    print("Connection failed:", type(error).__name__)

except (KeyError, IndexError, ValueError):
    print("Unexpected API response format.")