"""
LLM Handler Module
Manages different LLM providers and generates responses
"""
from typing import Optional, Dict, List
from groq import Groq
from config.api_config import APIConfig, LLMProvider

# Google Generative AI - Optional import due to Python 3.14 compatibility issues
try:
    import google.generativeai as genai
    GOOGLE_AVAILABLE = True
except (ImportError, TypeError):
    GOOGLE_AVAILABLE = False
    genai = None

class LLMHandler:
    """Handles LLM interactions with different providers"""
    
    def __init__(self, api_config: APIConfig):
        """
        Initialize LLM Handler
        
        Args:
            api_config: APIConfig instance with API keys
        """
        self.api_config = api_config
        self.groq_client = None
        self.google_model = None
        
        self._initialize_clients()
    
    def _initialize_clients(self) -> None:
        """Initialize LLM clients based on available API keys"""
        if self.api_config.groq_api_key:
            self.groq_client = Groq(api_key=self.api_config.groq_api_key)
        
        if self.api_config.google_api_key and GOOGLE_AVAILABLE:
            genai.configure(api_key=self.api_config.google_api_key)
            self.google_model = genai.GenerativeModel('gemini-pro')
        elif self.api_config.google_api_key and not GOOGLE_AVAILABLE:
            print("Warning: Google API key provided but google.generativeai is not available")
            print("         due to Python 3.14 compatibility issues.")
            print("         Groq will be used instead.")
    
    def generate_response_groq(self, prompt: str, context: str = "") -> Optional[str]:
        """
        Generate response using Groq
        
        Args:
            prompt: User prompt
            context: Additional context from search results
            
        Returns:
            Generated response or None if error
        """
        # List of Groq models to try (in order of preference)
        # These are the currently available models on Groq
        models_to_try = [
            "llama-3.3-70b-versatile",  # Latest and most capable
            "llama-3.1-8b-instant",     # Smaller but faster
        ]
        
        try:
            if not self.groq_client:
                print("[WARNING] Groq client not initialized", flush=True)
                return None
            
            print(f"[DEBUG] Groq client initialized: {self.groq_client is not None}", flush=True)
            print(f"[DEBUG] API key set: {bool(self.api_config.groq_api_key)}", flush=True)
            
            # Build the full prompt - even without context, we should try to answer
            if context and context.strip():
                full_prompt = f"Based on the following search results:\n{context}\n\nAnswer this question: {prompt}"
            else:
                full_prompt = f"Answer this question based on your knowledge: {prompt}"
            
            # Try different models until one works
            last_error = None
            for model in models_to_try:
                try:
                    print(f"\n[DEBUG] Sending request to Groq API using model: {model}", flush=True)
                    import sys
                    sys.stdout.flush()
                    
                    message = self.groq_client.chat.completions.create(
                        messages=[
                            {
                                "role": "user",
                                "content": full_prompt
                            }
                        ],
                        model=model,
                        temperature=0.7,
                        max_tokens=1024,
                        timeout=30.0
                    )
                    
                    if not message or not message.choices:
                        print("[ERROR] Empty response from Groq API", flush=True)
                        sys.stdout.flush()
                        continue
                        
                    response = message.choices[0].message.content
                    if not response:
                        print(f"[ERROR] Empty content from Groq response", flush=True)
                        sys.stdout.flush()
                        continue
                        
                    print(f"[DEBUG] Received response from Groq using model {model} ({len(response)} chars)", flush=True)
                    sys.stdout.flush()
                    return response
                except Exception as e:
                    last_error = e
                    print(f"[DEBUG] Model {model} failed: {type(e).__name__}: {str(e)[:100]}", flush=True)
                    import sys
                    sys.stdout.flush()
                    continue
            
            # If all models failed
            if last_error:
                print(f"\n[ERROR] Groq API error: {type(last_error).__name__}: {last_error}", flush=True)
            import sys
            sys.stdout.flush()
            return None
            
        except Exception as e:
            import traceback
            print(f"\n[ERROR] Unexpected Groq error: {type(e).__name__}: {e}", flush=True)
            print(f"[ERROR] Full traceback:", flush=True)
            traceback.print_exc()
            import sys
            sys.stdout.flush()
            return None
    
    def generate_response_google(self, prompt: str, context: str = "") -> Optional[str]:
        """
        Generate response using Google Gemini
        
        Args:
            prompt: User prompt
            context: Additional context from search results
            
        Returns:
            Generated response or None if error
        """
        try:
            if not self.google_model:
                print("[DEBUG] Google model not initialized", flush=True)
                import sys
                sys.stdout.flush()
                return None
            
            # Build the full prompt - even without context, we should try to answer
            if context and context.strip():
                full_prompt = f"Based on the following search results:\n{context}\n\nAnswer this question: {prompt}"
            else:
                full_prompt = f"Answer this question based on your knowledge: {prompt}"
            
            print(f"\n[DEBUG] Sending request to Google Gemini API", flush=True)
            import sys
            sys.stdout.flush()
            
            response = self.google_model.generate_content(full_prompt)
            
            if response and response.text:
                print(f"[DEBUG] Received response from Google Gemini ({len(response.text)} chars)", flush=True)
                sys.stdout.flush()
                return response.text
            else:
                print("[ERROR] Empty response from Google Gemini API", flush=True)
                sys.stdout.flush()
                return None
                
        except Exception as e:
            print(f"[ERROR] Error generating response with Google: {type(e).__name__}: {e}", flush=True)
            import sys
            sys.stdout.flush()
            return None
    
    def generate_combined_response(self, prompt: str, context: str = "") -> Dict[str, Optional[str]]:
        """
        Generate response using both LLMs
        
        Args:
            prompt: User prompt
            context: Additional context from search results
            
        Returns:
            Dictionary with responses from both providers
        """
        responses = {}
        
        if self.api_config.groq_api_key:
            responses['groq'] = self.generate_response_groq(prompt, context)
        
        if self.api_config.google_api_key:
            responses['google'] = self.generate_response_google(prompt, context)
        
        return responses
    
    def generate_response(self, prompt: str, context: str = "") -> Dict[str, Optional[str]]:
        """
        Generate response based on available providers
        
        Args:
            prompt: User prompt
            context: Additional context from search results
            
        Returns:
            Dictionary with response(s) based on active provider(s)
        """
        print(f"[DEBUG] generate_response called with prompt: {prompt[:50]}...", flush=True)
        print(f"[DEBUG] Context length: {len(context)}", flush=True)
        print(f"[DEBUG] Active providers: {[p.value for p in self.api_config.get_active_providers()]}", flush=True)
        
        provider = self.api_config.active_provider
        
        if provider == LLMProvider.BOTH:
            print("[DEBUG] Using BOTH providers", flush=True)
            return self.generate_combined_response(prompt, context)
        elif provider == LLMProvider.GROQ:
            print("[DEBUG] Using GROQ provider", flush=True)
            groq_response = self.generate_response_groq(prompt, context)
            return {'groq': groq_response, 'google': None}
        elif provider == LLMProvider.GOOGLE:
            print("[DEBUG] Using GOOGLE provider", flush=True)
            google_response = self.generate_response_google(prompt, context)
            return {'groq': None, 'google': google_response}
        else:
            print(f"[ERROR] No valid provider configured: {provider}", flush=True)
            return {'error': 'No valid API provider configured'}
