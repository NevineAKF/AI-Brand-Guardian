# ============================================================================
# FILE: core/web_search.py
# ============================================================================
"""
Enhanced Web Search with Multiple Data Sources.
Collects REAL customer feedback from the internet.
"""

import os
import requests
from typing import List, Dict, Optional
from dotenv import load_dotenv
import time

load_dotenv()


class WebSearchClient:
    """
    Production-grade web search for brand mentions.
    Aggregates data from multiple public sources.
    """
    
    def __init__(self):
        self.serper_api_key = os.getenv("SERPER_API_KEY")
        self.apify_api_key = os.getenv("APIFY_API_KEY")  # Optional: for advanced scraping
        
        if not self.serper_api_key:
            print("⚠️  SERPER_API_KEY not found. Get free key at: https://serper.dev")
            print("   Sign up → Get 2,500 free searches")
        else:
            print("✓ Serper API ready for web search")
    
    def search_google(self, query: str, num_results: int = 20) -> List[Dict]:
        """Search Google via Serper.dev - High quality results."""
        if not self.serper_api_key:
            return []
        
        url = "https://google.serper.dev/search"
        
        payload = {
            "q": query,
            "num": num_results,
            "gl": "us",
            "hl": "en"
        }
        
        headers = {
            "X-API-KEY": self.serper_api_key,
            "Content-Type": "application/json"
        }
        
        try:
            response = requests.post(url, json=payload, headers=headers, timeout=15)
            response.raise_for_status()
            data = response.json()
            
            results = []
            for result in data.get("organic", []):
                results.append({
                    "title": result.get("title", ""),
                    "snippet": result.get("snippet", ""),
                    "link": result.get("link", ""),
                    "source": "google_search",
                    "date": result.get("date", "")
                })
            
            return results
        except Exception as e:
            print(f"⚠️  Google search error: {e}")
            return []
    
    def search_reddit(self, brand_name: str, limit: int = 50) -> List[Dict]:
        """Search Reddit for authentic customer discussions."""
        url = "https://www.reddit.com/search.json"
        
        params = {
            "q": brand_name,
            "sort": "relevance",
            "limit": limit,
            "t": "month"
        }
        
        headers = {"User-Agent": "BrandGuardian/1.0"}
        
        try:
            response = requests.get(url, params=params, headers=headers, timeout=15)
            response.raise_for_status()
            data = response.json()
            
            results = []
            for post in data.get("data", {}).get("children", []):
                post_data = post.get("data", {})
                text = f"{post_data.get('title', '')} {post_data.get('selftext', '')}"
                
                if text.strip() and len(text.split()) > 5:
                    results.append({
                        "text": text.strip(),
                        "subreddit": post_data.get("subreddit", ""),
                        "upvotes": post_data.get("ups", 0),
                        "url": f"https://reddit.com{post_data.get('permalink', '')}",
                        "source": "reddit",
                        "created": post_data.get("created_utc", 0)
                    })
            
            return results
        except Exception as e:
            print(f"⚠️  Reddit error: {e}")
            return []
    
    def search_trustpilot(self, brand_name: str) -> List[Dict]:
        """Search Trustpilot reviews via Google."""
        query = f"site:trustpilot.com {brand_name}"
        results = self.search_google(query, num_results=15)
        
        for r in results:
            r["source"] = "trustpilot"
        return results
    
    def search_g2(self, brand_name: str) -> List[Dict]:
        """Search G2 reviews (B2B software reviews)."""
        query = f"site:g2.com {brand_name} review"
        results = self.search_google(query, num_results=15)
        
        for r in results:
            r["source"] = "g2"
        return results
    
    def search_youtube_comments(self, brand_name: str) -> List[Dict]:
        """Search YouTube for brand reviews."""
        query = f"site:youtube.com {brand_name} review OR unboxing OR honest opinion"
        results = self.search_google(query, num_results=15)
        
        for r in results:
            r["source"] = "youtube"
        return results
    
    def search_twitter(self, brand_name: str) -> List[Dict]:
        """Search Twitter/X mentions."""
        query = f"(site:twitter.com OR site:x.com) {brand_name}"
        results = self.search_google(query, num_results=15)
        
        for r in results:
            r["source"] = "twitter"
        return results
    
    def search_trading_specific(self, brand_name: str) -> List[Dict]:
        """
        Trading platform specific searches.
        Targets broker review sites and trading communities.
        """
        print(f"     • Trading-specific sources...", end=" ")
        all_results = []
        
        # Specialized trading queries
        queries = [
            f"site:forexpeacearmy.com {brand_name}",
            f"site:brokernotes.co {brand_name}",
            f"site:reddit.com/r/Forex {brand_name}",
            f"site:reddit.com/r/Trading {brand_name}",
            f"{brand_name} withdrawal problem",
            f"{brand_name} vs eToro",
            f"{brand_name} license VFSC",
            f"{brand_name} broker scam"
        ]
        
        try:
            for query in queries:
                results = self.search_google(query, num_results=5)
                all_results.extend(results)
                time.sleep(0.3)  # Rate limiting
            
            # Mark as trading-specific
            for r in all_results:
                r["source"] = f"trading_{r.get('source', 'web')}"
            
            print(f"✓ {len(all_results)} items")
            return all_results
        except Exception as e:
            print(f"⚠️ Error: {e}")
            return []
    
    
    
    def collect_comprehensive_data(self, brand_name: str) -> List[Dict]:
        """
        Collect comprehensive brand data from all sources.
        Enhanced for trading platforms.
        """
        print(f"\n  🌐 Collecting comprehensive data for '{brand_name}'...")
        all_data = []
        
        # Check if it's a trading platform
        is_trading_platform = brand_name.lower() in [
            "deriv", "etoro", "plus500", "xm", "pepperstone", 
            "ic markets", "oanda", "fxpro", "forex.com"
        ]
        
        sources = [
            ("General Web", lambda: self.search_google(f"{brand_name} review OR feedback OR experience", 20)),
            ("Reddit", lambda: self.search_reddit(brand_name, 50)),
            ("Trustpilot", lambda: self.search_trustpilot(brand_name)),
            ("YouTube", lambda: self.search_youtube_comments(brand_name)),
            ("Twitter/X", lambda: self.search_twitter(brand_name)),
        ]
        
        # Add trading-specific sources if applicable
        if is_trading_platform:
            sources.append(("Trading Sources", lambda: self.search_trading_specific(brand_name)))
        else:
            sources.append(("G2 Reviews", lambda: self.search_g2(brand_name)))
        
        for source_name, search_func in sources:
            print(f"     • {source_name}...", end=" ")
            try:
                results = search_func()
                all_data.extend(results)
                print(f"✓ {len(results)} items")
                time.sleep(0.5)  # Rate limiting
            except Exception as e:
                print(f"⚠️  Error: {e}")
        
        print(f"  ✓ Total collected: {len(all_data)} real customer signals\n")
        return all_data

        

def build_web_search_client() -> WebSearchClient:
    """Factory for web search client."""
    return WebSearchClient()   
