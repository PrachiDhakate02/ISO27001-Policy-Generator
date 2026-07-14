import requests, os
from dotenv import load_dotenv
load_dotenv()
api_key = os.getenv("GEMINI_API_KEY")
res = requests.get(f'https://generativelanguage.googleapis.com/v1beta/models?key={api_key}')
print([m.get("name") for m in res.json().get("models", [])])
