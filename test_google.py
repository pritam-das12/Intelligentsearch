"""Test Google API functionality"""
import sys
sys.path.append('.')

from utils.llm_handler import LLMHandler
from config.api_config import APIConfig

def test_google_api():
    # Test with dummy keys first
    print("Testing Google API initialization...")

    # Ask for Google API key
    google_key = input("Enter your Google API key (or press Enter to skip): ").strip()

    if not google_key:
        print("No Google API key provided. Skipping test.")
        return

    # Set up config
    config = APIConfig()
    config.set_api_keys(google_key=google_key)

    print("Initializing LLM Handler...")
    try:
        handler = LLMHandler(config)
        print("✓ LLM Handler initialized successfully")

        # Test Google response
        print("\nTesting Google API call...")
        response = handler.generate_response_google("What is machine learning?", "Machine learning is a subset of artificial intelligence.")

        if response:
            print("✓ Google API response received:")
            print(response[:200] + "..." if len(response) > 200 else response)
        else:
            print("✗ No response from Google API")

    except Exception as e:
        print(f"✗ Error: {e}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    test_google_api()