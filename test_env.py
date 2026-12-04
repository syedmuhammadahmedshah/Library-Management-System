import os
import sys
from groq import Groq
from dotenv import load_dotenv

print("--- DIAGNOSTIC START ---")

# 1. Load Environment Variables
load_dotenv()
GROQ_API_KEY = os.getenv("GROQ_API_KEY")

if not GROQ_API_KEY:
    print("FATAL: API Key is not loaded. Check .env file.")
    sys.exit(1)

# 2. Initialize Client
try:
    print("Attempting Groq Client Initialization...")
    client = Groq(api_key=GROQ_API_KEY)
except Exception as e:
    print(f"FATAL: Client Initialization Failed (Key Error). Error: {e}")
    sys.exit(1)

# 3. Test API Call
try:
    print("Testing external API connection (Llama 3.1)...")
    
    response = client.chat.completions.create(
        model="llama-3.1-8b-instant",
        messages=[
            {"role": "user", "content": "Just say the word 'Connected'"},
        ],
        max_tokens=20
    )
    
    # 4. Success Output
    if "connected" in response.choices[0].message.content.lower():
        print("✅ SUCCESS: Groq API is ACTIVE and connected.")
    else:
        print(f"⚠️ WARNING: API replied but did not connect. Response: {response.choices[0].message.content}")

except Exception as e:
    # 5. Network/Quota Failure Output
    print(f"❌ FAILURE: Network or API Quota Error. Full Error: {e}")
    print("Please check network connectivity or renew your Groq API key.")

print("--- DIAGNOSTIC END ---")