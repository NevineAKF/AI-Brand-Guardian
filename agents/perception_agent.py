"""
Perception Agent - Collects and cleans brand signals.
NOW WITH WEB SEARCH FOR REAL PUBLIC DATA!
"""

from dataclasses import dataclass, field
from typing import List, Dict, Optional
import re
from datetime import datetime
from core.security import SecurityValidator

@dataclass(frozen=True)
class Signal:
    """A single cleaned brand signal."""
    source: str
    text: str
    raw_text: str
    confidence: float
    timestamp: str = field(default_factory=lambda: datetime.now().isoformat())
    metadata: Dict = field(default_factory=dict)


class PerceptionAgent:
    """Collects and preprocesses brand signals from multiple sources."""
    
    def __init__(self, brand_name: str, use_web_search: bool = False, web_search_client=None):
        self.brand_name = brand_name
        self.min_confidence = 0.5
        self.use_web_search = use_web_search
        self.web_search_client = web_search_client
    
    def collect_from_web(self) -> List[Dict]:
        """Collect real public mentions from the internet."""
        if not self.web_search_client:
            return []
        
        mentions = self.web_search_client.collect_all_public_mentions(self.brand_name)
        
        signals = []
        for mention in mentions:
            # Extract text from different formats
            text = mention.get("snippet") or mention.get("text") or mention.get("title", "")
            
            if not text or len(text.split()) < 5:
                continue
            
            # Sanitize text from external sources
            safe_text = SecurityValidator.sanitize_signal_text(text, max_length=1000)
            safe_source = SecurityValidator.sanitize_signal_text(
                mention.get("source", "web"), 
                max_length=50
            )
            
            signals.append({
                "source": safe_source,
                "text": safe_text,
                "confidence": 0.75,
                }
            )
        
        return signals
    
    def collect_raw_signals_mock(self) -> List[Dict]:
        """Collect MOCK signals for testing."""
        return [
            {
                "source": "twitter",
                "text": f"I like {self.brand_name} but their delivery is slow!!!",
                "confidence": 0.80,
                "metadata": {"followers": 1200, "engagement": 45}
            },
            {
                "source": "review_site",
                "text": f"{self.brand_name} has amazing support, pricing is confusing though.",
                "confidence": 0.90,
                "metadata": {"verified_purchase": True, "rating": 4}
            },
            {
                "source": "forum",
                "text": f"Not sure if {self.brand_name} is worth the price? Anyone tried it?",
                "confidence": 0.70,
                "metadata": {"upvotes": 15, "replies": 8}
            },
            {
                "source": "reddit",
                "text": f"Been using {self.brand_name} for 6 months. Quality is great but customer service takes forever to respond.",
                "confidence": 0.85,
                "metadata": {"upvotes": 234, "subreddit": "reviews"}
            },
            {
                "source": "youtube",
                "text": f"Unboxing {self.brand_name} - disappointed with packaging quality",
                "confidence": 0.75,
                "metadata": {"views": 12000, "likes": 890}
            },
        ]
    
    def collect_raw_signals(self) -> List[Dict]:
        """
        Collect raw signals from environment.
        Uses web search if enabled, otherwise returns mock data.
        """
        if not self.use_web_search or not self.web_search_client:
            print("  ℹ️  Using MOCK data (Web search disabled)")
            return self.collect_raw_signals_mock()
        
        # Collect from web
        web_signals = self.collect_from_web()
        
        # Fallback to mock if no real data found
        if not web_signals:
            print("  ⚠️  No web data found, using mock data as fallback")
            return self.collect_raw_signals_mock()
        
        return web_signals
    
    def clean_text(self, text: str) -> str:
        """Clean and normalize text."""
        text = text.strip()
        text = re.sub(r'([!?.]){2,}', r'\1', text)
        text = re.sub(r'\s+', ' ', text)
        text = text.lower()
        return text
    
    def is_valid_signal(self, signal_dict: Dict) -> bool:
        """Validate signal quality."""
        if signal_dict.get("confidence", 0) < self.min_confidence:
            return False
        
        text = signal_dict.get("text", "")
        if len(text.split()) < 3:
            return False
        
        spam_patterns = [
            r'click here',
            r'buy now',
            r'limited time',
            r'http[s]?://bit\.ly',
        ]
        for pattern in spam_patterns:
            if re.search(pattern, text, re.IGNORECASE):
                return False
        
        return True
    
    def process(self) -> List[Signal]:
        """Main processing pipeline."""
        raw_signals = self.collect_raw_signals()
        processed: List[Signal] = []
        
        for item in raw_signals:
            if not self.is_valid_signal(item):
                continue
            
            raw_text = item["text"]
            cleaned_text = self.clean_text(raw_text)
            
            signal = Signal(
                source=item["source"],
                text=cleaned_text,
                raw_text=raw_text,
                confidence=float(item["confidence"]),
                metadata=item.get("metadata", {})
            )
            
            processed.append(signal)
        
        return processed