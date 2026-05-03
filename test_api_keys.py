"""Quick API key validation test"""
import sys
sys.path.append('.')

from groq import Groq
import requests

def test_api_keys():
    print("API Key Validation Test")
    print("=" * 50)

    # Test Groq API key
    groq_key = input("Enter your Groq API key: ").strip()
    if groq_key:
        try:
            client = Groq(api_key=groq_key)
            # Simple test request
            response = client.chat.completions.create(
                messages=[{"role": "user", "content": "Hello"}],
                model="llama-3.1-8b-instant",
                max_tokens=10
            )
            print("✅ Groq API key is VALID")
        except Exception as e:
            print(f"❌ Groq API key is INVALID: {e}")
    else:
        print("⚠️ No Groq API key provided")

    # Test Google API key
    google_key = input("Enter your Google API key (optional): ").strip()
    if google_key:
        try:
            # Simple test request to Google's API
            url = f"https://generativelanguage.googleapis.com/v1beta/models/gemini-pro:generateContent?key={google_key}"
            headers = {'Content-Type': 'application/json'}
            data = {
                "contents": [{"parts": [{"text": "Hello"}]}],
                "generationConfig": {"maxOutputTokens": 10}
            }
            response = requests.post(url, headers=headers, json=data, timeout=10)
            if response.status_code == 200:
                print("✅ Google API key is VALID")
            else:
                print(f"❌ Google API key is INVALID: HTTP {response.status_code}")
        except Exception as e:
            print(f"❌ Google API key test failed: {e}")
    else:
        print("⚠️ No Google API key provided")

if __name__ == "__main__":
    test_api_keys()