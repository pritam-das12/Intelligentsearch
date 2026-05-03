"""
Search Engine Module
Uses DuckDuckGo to search arxiv and Wikipedia
"""
from ddgs import DDGS
from typing import List, Dict, Optional
import arxiv as arxiv_lib

class SearchEngine:
    """Handles searching on arxiv and Wikipedia"""
    
    def __init__(self):
        self.ddgs = DDGS()
    
    def search_arxiv(self, query: str, max_results: int = 5) -> List[Dict]:
        """
        Search arxiv papers using arxiv API
        
        Args:
            query: Search query
            max_results: Maximum number of results
            
        Returns:
            List of paper information
        """
        try:
            import arxiv
            client = arxiv.Client()
            search = arxiv.Search(
                query=query,
                max_results=max_results,
                sort_by=arxiv.SortCriterion.Relevance
            )
            
            papers = []
            results = list(client.results(search))  # Convert to list to avoid iterator issues
            
            for result in results[:max_results]:  # Limit results
                papers.append({
                    'title': result.title,
                    'authors': [author.name for author in result.authors][:3],  # First 3 authors
                    'published': result.published.strftime('%Y-%m-%d'),
                    'summary': result.summary[:300] if result.summary else "",  # Handle None summary
                    'url': result.entry_id,
                    'source': 'arxiv'
                })
            
            return papers
        except Exception as e:
            # arxiv API may have issues, but we'll continue with other sources
            print(f"Arxiv search error: {e}")
            return []
    
    def search_wikipedia(self, query: str, max_results: int = 5) -> List[Dict]:
        """
        Search Wikipedia using DuckDuckGo
        
        Args:
            query: Search query
            max_results: Maximum number of results
            
        Returns:
            List of Wikipedia article information
        """
        try:
            results = []
            # Using DuckDuckGo to search Wikipedia
            search_query = f"site:wikipedia.org {query}"
            ddgs_results = self.ddgs.text(search_query, max_results=max_results)
            
            for result in ddgs_results:
                results.append({
                    'title': result.get('title', ''),
                    'body': result.get('body', ''),
                    'url': result.get('href', ''),
                    'source': 'wikipedia'
                })
            
            return results
        except Exception as e:
            print(f"Error searching Wikipedia: {e}")
            return []
    
    def combined_search(self, query: str, arxiv_max: int = 3, wiki_max: int = 3) -> Dict:
        """
        Perform combined search on both arxiv and Wikipedia
        
        Args:
            query: Search query
            arxiv_max: Maximum arxiv results
            wiki_max: Maximum Wikipedia results
            
        Returns:
            Dictionary containing results from both sources
        """
        return {
            'arxiv': self.search_arxiv(query, 2),  # Reduced from 3 to 2
            'wikipedia': self.search_wikipedia(query, 2),  # Reduced from 3 to 2
            'query': query
        }
