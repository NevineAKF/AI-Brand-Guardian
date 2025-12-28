"""
Simple cache manager for brand analysis results.
Reduces redundant API calls and costs.
"""

import json
import time
import hashlib
from typing import Optional, Dict, Any
import os

class CacheManager:
    """
    Simple file-based cache (use Redis in production for better performance).
    Caches brand analysis results for 1 hour.
    """
    
    def __init__(self, cache_dir: str = ".cache", ttl_seconds: int = 3600):
        """
        Initialize cache manager.
        
        Args:
            cache_dir: Directory to store cache files
            ttl_seconds: Time to live in seconds (default: 1 hour)
        """
        self.cache_dir = cache_dir
        self.ttl_seconds = ttl_seconds
        
        # Create cache directory if it doesn't exist
        os.makedirs(cache_dir, exist_ok=True)
    
    def _get_cache_key(self, brand_name: str, use_web_search: bool) -> str:
        """Generate cache key from brand name and settings."""
        key_string = f"{brand_name.lower()}:{use_web_search}"
        return hashlib.md5(key_string.encode()).hexdigest()
    
    def _get_cache_path(self, cache_key: str) -> str:
        """Get file path for cache key."""
        return os.path.join(self.cache_dir, f"{cache_key}.json")
    
    def get(self, brand_name: str, use_web_search: bool) -> Optional[Dict[str, Any]]:
        """
        Retrieve cached results if available and not expired.
        
        Returns:
            Cached results or None if not found/expired
        """
        cache_key = self._get_cache_key(brand_name, use_web_search)
        cache_path = self._get_cache_path(cache_key)
        
        if not os.path.exists(cache_path):
            return None
        
        try:
            with open(cache_path, 'r') as f:
                cached_data = json.load(f)
            
            # Check if expired
            cached_time = cached_data.get("timestamp", 0)
            age = time.time() - cached_time
            
            if age > self.ttl_seconds:
                # Expired, remove file
                os.remove(cache_path)
                return None
            
            # Return cached results
            return cached_data.get("results")
            
        except Exception as e:
            print(f"Cache read error: {e}")
            return None
    
    def set(self, brand_name: str, use_web_search: bool, results: Dict[str, Any]):
        """
        Store results in cache.
        
        Args:
            brand_name: Brand name
            use_web_search: Whether web search was used
            results: Analysis results to cache
        """
        cache_key = self._get_cache_key(brand_name, use_web_search)
        cache_path = self._get_cache_path(cache_key)
        
        try:
            # Convert dataclasses to dicts for JSON serialization
            serializable_results = self._make_serializable(results)
            
            cache_data = {
                "timestamp": time.time(),
                "brand_name": brand_name,
                "use_web_search": use_web_search,
                "results": serializable_results
            }
            
            with open(cache_path, 'w') as f:
                json.dump(cache_data, f)
            
            print(f"✓ Cached results for {brand_name} (expires in {self.ttl_seconds/3600:.1f}h)")
            
        except Exception as e:
            print(f"Cache write error: {e}")
    
    def _make_serializable(self, obj: Any) -> Any:
        """Convert dataclasses and other objects to JSON-serializable format."""
        if hasattr(obj, '__dict__'):
            # Dataclass or object
            return {k: self._make_serializable(v) for k, v in obj.__dict__.items()}
        elif isinstance(obj, list):
            return [self._make_serializable(item) for item in obj]
        elif isinstance(obj, dict):
            return {k: self._make_serializable(v) for k, v in obj.items()}
        elif hasattr(obj, 'value'):
            # Enum
            return obj.value
        else:
            # Primitive type
            return obj
    
    def clear_expired(self):
        """Remove all expired cache entries."""
        if not os.path.exists(self.cache_dir):
            return
        
        removed = 0
        for filename in os.listdir(self.cache_dir):
            if not filename.endswith('.json'):
                continue
            
            filepath = os.path.join(self.cache_dir, filename)
            try:
                with open(filepath, 'r') as f:
                    cached_data = json.load(f)
                
                cached_time = cached_data.get("timestamp", 0)
                age = time.time() - cached_time
                
                if age > self.ttl_seconds:
                    os.remove(filepath)
                    removed += 1
            except:
                pass
        
        if removed > 0:
            print(f"Cleared {removed} expired cache entries")
    
    def clear_all(self):
        """Clear all cache entries."""
        if not os.path.exists(self.cache_dir):
            return
        
        removed = 0
        for filename in os.listdir(self.cache_dir):
            if filename.endswith('.json'):
                os.remove(os.path.join(self.cache_dir, filename))
                removed += 1
        
        print(f"Cleared {removed} cache entries")


# Singleton instance
_cache_manager = None

def get_cache_manager() -> CacheManager:
    """Get or create cache manager singleton."""
    global _cache_manager
    if _cache_manager is None:
        _cache_manager = CacheManager()
    return _cache_manager