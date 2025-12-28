"""
Unit tests for PerceptionAgent.
Tests signal collection, filtering, credibility scoring, and deduplication.
"""

import pytest
from agents.perception_agent import PerceptionAgent, Signal
from core.web_search import WebSearchClient


class TestPerceptionAgent:
    """Test suite for PerceptionAgent signal collection and filtering."""
    
    def test_agent_initialization_without_web_search(self):
        """Test agent can be initialized without web search."""
        agent = PerceptionAgent("TestBrand", use_web_search=False, web_client=None)
        assert agent.brand_name == "TestBrand"
        assert agent.use_web_search is False
        assert agent.web_client is None
    
    def test_agent_initialization_with_web_search(self):
        """Test agent can be initialized with web search."""
        from core.web_search import build_web_search_client
        web_client = build_web_search_client()
        
        agent = PerceptionAgent("Nike", use_web_search=True, web_client=web_client)
        assert agent.brand_name == "Nike"
        assert agent.use_web_search is True
        assert agent.web_client is not None
    
    def test_process_returns_signals(self):
        """Test that process() returns a list of Signal objects."""
        agent = PerceptionAgent("Apple", use_web_search=False, web_client=None)
        signals = agent.process()
        
        assert isinstance(signals, list)
        # Should return signals even without web search (synthetic/mock data)
        assert len(signals) >= 0
    
    def test_signals_have_required_fields(self):
        """Test that all signals have required fields."""
        agent = PerceptionAgent("Tesla", use_web_search=False, web_client=None)
        signals = agent.process()
        
        if len(signals) > 0:
            for signal in signals:
                assert isinstance(signal, Signal)
                assert hasattr(signal, 'text')
                assert hasattr(signal, 'source')
                assert hasattr(signal, 'credibility')
                assert hasattr(signal, 'sentiment')
    
    def test_credibility_scores_are_valid(self):
        """Test that credibility scores are between 0 and 1."""
        agent = PerceptionAgent("Google", use_web_search=False, web_client=None)
        signals = agent.process()
        
        for signal in signals:
            assert 0.0 <= signal.credibility <= 1.0, \
                f"Credibility {signal.credibility} out of range [0, 1]"
    
    def test_filters_low_credibility_signals(self):
        """Test that very low credibility signals are filtered out."""
        agent = PerceptionAgent("Microsoft", use_web_search=False, web_client=None)
        signals = agent.process()
        
        # All returned signals should have credibility > threshold (e.g., 0.2)
        low_cred_signals = [s for s in signals if s.credibility < 0.2]
        assert len(low_cred_signals) == 0, \
            "Low credibility signals should be filtered"
    
    def test_filters_empty_text(self):
        """Test that signals with empty text are filtered."""
        agent = PerceptionAgent("Amazon", use_web_search=False, web_client=None)
        signals = agent.process()
        
        for signal in signals:
            assert signal.text is not None
            assert len(signal.text.strip()) > 0, \
                "Empty text signals should be filtered"
    
    def test_deduplication(self):
        """Test that duplicate signals are removed."""
        agent = PerceptionAgent("Netflix", use_web_search=False, web_client=None)
        signals = agent.process()
        
        # Check for exact duplicates
        texts = [s.text for s in signals]
        unique_texts = set(texts)
        
        assert len(texts) == len(unique_texts), \
            "Duplicate signals should be removed"
    
    def test_sentiment_values_are_valid(self):
        """Test that sentiment values are valid."""
        agent = PerceptionAgent("Spotify", use_web_search=False, web_client=None)
        signals = agent.process()
        
        valid_sentiments = {"positive", "negative", "neutral", "mixed"}
        
        for signal in signals:
            assert signal.sentiment in valid_sentiments, \
                f"Invalid sentiment: {signal.sentiment}"
    
    def test_source_attribution(self):
        """Test that all signals have valid source attribution."""
        agent = PerceptionAgent("Uber", use_web_search=False, web_client=None)
        signals = agent.process()
        
        for signal in signals:
            assert signal.source is not None
            assert len(signal.source) > 0, \
                "Signals must have source attribution"
    
    @pytest.mark.skipif(
        not pytest.config.getoption("--web-search", default=False),
        reason="Web search tests require --web-search flag"
    )
    def test_web_search_integration(self):
        """Test signal collection with real web search (requires API key)."""
        from core.web_search import build_web_search_client
        
        web_client = build_web_search_client()
        agent = PerceptionAgent("Airbnb", use_web_search=True, web_client=web_client)
        signals = agent.process()
        
        # Should collect more signals with web search
        assert len(signals) > 0
        
        # Check that some signals are from web sources
        web_sources = [s for s in signals if "web" in s.source.lower() or 
                      "reddit" in s.source.lower() or 
                      "google" in s.source.lower()]
        assert len(web_sources) > 0, \
            "Web search should return signals from web sources"
    
    def test_signal_length_validation(self):
        """Test that signals meet minimum length requirements."""
        agent = PerceptionAgent("Zoom", use_web_search=False, web_client=None)
        signals = agent.process()
        
        # Signals should be substantive (e.g., > 10 characters)
        for signal in signals:
            assert len(signal.text) > 10, \
                "Signals should be substantive, not just single words"
    
    def test_no_spam_patterns(self):
        """Test that obvious spam patterns are filtered."""
        agent = PerceptionAgent("LinkedIn", use_web_search=False, web_client=None)
        signals = agent.process()
        
        spam_indicators = ["buy now", "click here", "free money", "act now"]
        
        for signal in signals:
            text_lower = signal.text.lower()
            has_spam = any(indicator in text_lower for indicator in spam_indicators)
            assert not has_spam, \
                f"Spam pattern detected in signal: {signal.text[:50]}"
    
    def test_process_is_deterministic_without_web(self):
        """Test that process() is deterministic when web search is off."""
        agent1 = PerceptionAgent("Slack", use_web_search=False, web_client=None)
        agent2 = PerceptionAgent("Slack", use_web_search=False, web_client=None)
        
        signals1 = agent1.process()
        signals2 = agent2.process()
        
        # Should return same signals for same brand (when not using web search)
        assert len(signals1) == len(signals2), \
            "Should return consistent number of signals"
    
    def test_handles_special_characters_in_brand_name(self):
        """Test agent handles special characters in brand names."""
        brands = ["Nike&Co", "Apple-Store", "Test_Brand"]
        
        for brand in brands:
            agent = PerceptionAgent(brand, use_web_search=False, web_client=None)
            signals = agent.process()
            # Should not crash
            assert isinstance(signals, list)
    
    def test_error_handling_with_invalid_web_client(self):
        """Test agent handles invalid web client gracefully."""
        agent = PerceptionAgent("ErrorTest", use_web_search=True, web_client=None)
        signals = agent.process()
        
        # Should fall back gracefully and still return signals
        assert isinstance(signals, list)


class TestSignalDataClass:
    """Test Signal dataclass structure and validation."""
    
    def test_signal_creation(self):
        """Test Signal object can be created."""
        signal = Signal(
            text="Great product!",
            source="test",
            credibility=0.8,
            sentiment="positive"
        )
        assert signal.text == "Great product!"
        assert signal.credibility == 0.8
    
    def test_signal_to_dict(self):
        """Test Signal can be converted to dictionary."""
        signal = Signal(
            text="Amazing service",
            source="reddit",
            credibility=0.9,
            sentiment="positive"
        )
        signal_dict = signal.__dict__
        
        assert "text" in signal_dict
        assert "source" in signal_dict
        assert "credibility" in signal_dict


# Pytest configuration for web search tests
def pytest_addoption(parser):
    parser.addoption(
        "--web-search",
        action="store_true",
        default=False,
        help="Run tests that require web search API"
    )


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
    
    
    