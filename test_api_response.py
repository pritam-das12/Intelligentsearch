"""Test script to diagnose API response issues"""
import sys
sys.path.append('.')

from agents.search_agent import SearchAgent
from utils.llm_handler import LLMHandler

def test_llm_response():
    """Test if LLM responses are being generated"""
    
    agent = SearchAgent()
    
    # Prompt for API keys
    print("Testing LLM Response Generation")
    print("=" * 60)
    
    groq_key = input("\nEnter Groq API key (or press Enter to skip): ").strip()
    google_key = input("Enter Google API key (or press Enter to skip): ").strip()
    
    if not groq_key and not google_key:
        print("Error: At least one API key is required!")
        return
    
    # Set keys
    agent.api_config.set_api_keys(
        groq_key if groq_key else None,
        google_key if google_key else None
    )
    
    # Initialize LLM handler
    agent.llm_handler = LLMHandler(agent.api_config)
    
    print(f"\nActive providers: {[p.value for p in agent.api_config.get_active_providers()]}")
    
    # Test search and response
    test_query = "What is machine learning?"
    print(f"\nTesting with query: {test_query}")
    print("-" * 60)
    
    try:
        results = agent.search_and_answer(test_query)
        
        print("\n" + "=" * 60)
        print("RESULTS:")
        print("=" * 60)
        
        # Check search results
        print(f"\nSearch Results:")
        print(f"  - Arxiv papers found: {len(results['search_results']['arxiv'])}")
        print(f"  - Wikipedia articles found: {len(results['search_results']['wikipedia'])}")
        
        # Check LLM responses
        print(f"\nLLM Responses:")
        llm_responses = results.get('llm_responses', {})
        for provider, response in llm_responses.items():
            if response:
                print(f"  ✓ {provider.upper()}: {len(response)} chars")
                print(f"    Preview: {response[:100]}...")
            else:
                print(f"  ✗ {provider.upper()}: No response")
        
        # Check if context was built
        context_len = len(results.get('context', ''))
        print(f"\nContext length: {context_len} chars")
        
        if context_len == 0:
            print("WARNING: No context was built from search results!")
        
    except Exception as e:
        import traceback
        print(f"Error: {e}")
        traceback.print_exc()

if __name__ == "__main__":
    test_llm_response()
