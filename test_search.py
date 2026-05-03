"""Quick test of search functionality"""
import sys
sys.path.append('.')

from utils.search_engine import SearchEngine

def test_search():
    engine = SearchEngine()

    # Test Arxiv with different queries
    test_queries = ['machine learning', 'artificial intelligence', 'neural networks', 'deep learning']

    print("Testing Arxiv search with different queries...")
    for query in test_queries:
        try:
            arxiv_results = engine.search_arxiv(query, 3)
            print(f"Arxiv results for '{query}': {len(arxiv_results)}")
            if arxiv_results:
                for i, paper in enumerate(arxiv_results[:1]):
                    print(f"  {i+1}. {paper['title'][:60]}...")
        except Exception as e:
            print(f"Error searching Arxiv for '{query}': {e}")

    # Test Wikipedia
    print("\nTesting Wikipedia search...")
    wiki_results = engine.search_wikipedia('machine learning', 3)
    print(f"Wikipedia results for 'machine learning': {len(wiki_results)}")

    for i, article in enumerate(wiki_results[:2]):
        print(f"{i+1}. {article['title'][:60]}...")

if __name__ == "__main__":
    test_search()