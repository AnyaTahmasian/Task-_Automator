import os
from openai import OpenAI
from dotenv import load_dotenv

# 1. Load the secret key from the .env file
load_dotenv()
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

# 2. Send a tiny request to the AI
try:
    response = client.chat.completions.create(
        model="gpt-4o-mini", # This is the cheapest and fastest model
        messages=[{"role": "user", "content": "Say 'System Online' if you can hear me."}]
    )
    print(response.choices[0].message.content)
except Exception as e:
    print(f"Connection failed: {e}")