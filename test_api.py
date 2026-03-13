from google import genai
from config import GEMINI_API_KEY

client = genai.Client(api_key=GEMINI_API_KEY)

models_to_try = [
    "gemini-2.5-flash",
    "gemini-2.5-pro",
    "gemini-1.5-flash",
    "gemini-1.5-flash-latest",
    "gemini-1.5-pro",
    "gemini-1.5-pro-latest",
]

for model in models_to_try:
    try:
        r = client.models.generate_content(model=model, contents="say hello")
        print(f"✅ WORKS: {model}")
        print(f"Response: {r.text}")
        break
    except Exception as e:
        print(f"❌ {model}: {str(e)[:80]}")