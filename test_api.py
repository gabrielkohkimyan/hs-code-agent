import os
import requests
from dotenv import load_dotenv

load_dotenv()
api_key = os.getenv("GOOGLE_API_KEY")

print(f"API Key: {api_key[:20]}...")

# Try to list available models
url = f"https://generativelanguage.googleapis.com/v1/models?key={api_key}"
try:
    response = requests.get(url, timeout=10)
    print(f"Status: {response.status_code}")
    data = response.json()
    
    if "models" in data:
        print("Available models:")
        for model in data.get("models", [])[:5]:
            print(f"  - {model.get('name')}")
    else:
        print("Response:", data)
except Exception as e:
    print(f"Error: {e}")
