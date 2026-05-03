"""Direct LLM API test"""
import sys
sys.path.append('.')

from utils.llm_handler import LLMHandler
from config.api_config import APIConfig

def test_llm_directly():
    print("Direct LLM API Test")
    print("=" * 50)

    # Get API keys from user
    groq_key = input("Enter your Groq API key: ").strip()
    google_key = input("Enter your Google API key (optional): ").strip()

    if not groq_key and not google_key:
        print("❌ At least one API key required")
        return

    # Set up config
    config = APIConfig()
    config.set_api_keys(groq_key=groq_key, google_key=google_key)

    print("Initializing LLM Handler...")
    handler = LLMHandler(config)

    print("Testing with simple prompt...")
    test_prompt = "What is 2+2?"
    test_context = ""

    # Test the response generation
    try:
        responses = handler.generate_response(test_prompt, test_context)
        print("\nResults:")
        print(f"Groq: {responses.get('groq', 'None')}")
        print(f"Google: {responses.get('google', 'None')}")
        print(f"Error: {responses.get('error', 'None')}")
    except Exception as e:
        print(f"❌ Exception: {e}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    test_llm_directly()