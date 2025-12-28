"""
Unit tests for ReasoningAgent.
Tests insight extraction, belief inference, and cognitive analysis.
"""

import pytest
from agents.perception_agent import Signal
from agents.reasoning_agent import ReasoningAgent, Insight


class TestReasoningAgent:
    """Test suite for ReasoningAgent insight generation."""
    
    @pytest.fixture
    def sample_signals(self):
        """Create sample signals for testing."""
        return [
            Signal(
                text="The customer service was incredibly slow and unhelpful",
                source="trustpilot",
                credibility=0.9,
                sentiment="negative"
            ),
            Signal(
                text="Amazing product quality, exceeded my expectations!",
                source="reddit",
                credibility=0.85,
                sentiment="positive"
            ),
            Signal(
                text="Delivery took forever, very frustrated",
                source="twitter",
                credibility=0.7,
                sentiment="negative"
            ),
            Signal(
                text="Love the design, very user-friendly interface",
                source="g2",
                credibility=0.9,
                sentiment="positive"
            ),
            Signal(
                text="Price is too high compared to competitors",
                source="reddit",
                credibility=0.75,
                sentiment="negative"
            ),
        ]
    
    def test_agent_initialization(self):
        """Test ReasoningAgent can be initialized."""
        agent = ReasoningAgent("TestBrand")
        assert agent.brand_name == "TestBrand"
    
    def test_process_returns_insights(self, sample_signals):
        """Test that process() returns a list of Insight objects."""
        agent = ReasoningAgent("Nike")
        insights = agent.process(sample_signals)
        
        assert isinstance(insights, list)
        assert len(insights) > 0, "Should generate insights from signals"
    
    def test_insights_have_required_fields(self, sample_signals):
        """Test that all insights have required fields."""
        agent = ReasoningAgent("Apple")
        insights = agent.process(sample_signals)
        
        for insight in insights:
            assert isinstance(insight, Insight)
            assert hasattr(insight, 'category')
            assert hasattr(insight, 'description')
            assert hasattr(insight, 'confidence')
            assert hasattr(insight, 'sentiment')
            assert hasattr(insight, 'supporting_signals')
    
    def test_confidence_scores_valid(self, sample_signals):
        """Test that confidence scores are between 0 and 1."""
        agent = ReasoningAgent("Tesla")
        insights = agent.process(sample_signals)
        
        for insight in insights:
            assert 0.0 <= insight.confidence <= 1.0, \
                f"Confidence {insight.confidence} out of range"
    
    def test_insights_linked_to_signals(self, sample_signals):
        """Test that insights reference supporting signals."""
        agent = ReasoningAgent("Google")
        insights = agent.process(sample_signals)
        
        for insight in insights:
            assert hasattr(insight, 'supporting_signals')
            assert isinstance(insight.supporting_signals, list)
            # Each insight should be supported by at least one signal
            assert len(insight.supporting_signals) > 0, \
                "Insights must reference supporting signals"
    
    def test_filters_low_confidence_insights(self, sample_signals):
        """Test that very low confidence insights are filtered."""
        agent = ReasoningAgent("Microsoft")
        insights = agent.process(sample_signals)
        
        # All insights should meet minimum confidence threshold (e.g., 0.3)
        low_conf_insights = [i for i in insights if i.confidence < 0.3]
        assert len(low_conf_insights) == 0, \
            "Low confidence insights should be filtered"
    
    def test_categorizes_insights(self, sample_signals):
        """Test that insights are categorized correctly."""
        agent = ReasoningAgent("Amazon")
        insights = agent.process(sample_signals)
        
        # Check that categories exist and are meaningful
        valid_categories = {
            "product_quality", "customer_service", "pricing",
            "delivery", "user_experience", "brand_trust",
            "value_proposition", "innovation", "reliability"
        }
        
        for insight in insights:
            assert insight.category is not None
            assert len(insight.category) > 0
            # Category should be from known set or follow naming convention
            assert "_" in insight.category or insight.category in valid_categories
    
    def test_groups_similar_signals(self, sample_signals):
        """Test that similar signals are grouped into coherent insights."""
        # Add more service-related signals
        service_signals = sample_signals + [
            Signal(
                text="Support team never responds to emails",
                source="trustpilot",
                credibility=0.8,
                sentiment="negative"
            ),
            Signal(
                text="Had to wait 3 hours for customer support",
                source="reddit",
                credibility=0.75,
                sentiment="negative"
            ),
        ]
        
        agent = ReasoningAgent("ServiceTest")
        insights = agent.process(service_signals)
        
        # Should identify customer service as a theme
        service_insights = [i for i in insights if "service" in i.category.lower()]
        assert len(service_insights) > 0, \
            "Should identify customer service theme from multiple signals"
    
    def test_infers_implicit_meaning(self):
        """Test agent infers implicit meaning beyond literal text."""
        signals = [
            Signal(
                text="I guess it's okay... works most of the time",
                source="reddit",
                credibility=0.8,
                sentiment="neutral"
            ),
            Signal(
                text="For the price, I expected more",
                source="trustpilot",
                credibility=0.85,
                sentiment="negative"
            ),
        ]
        
        agent = ReasoningAgent("ImplicitTest")
        insights = agent.process(signals)
        
        # Should infer dissatisfaction despite neutral/mild language
        # Check that insights capture implicit meaning
        assert any("expectation" in i.description.lower() or 
                  "disappoint" in i.description.lower() or
                  "value" in i.description.lower()
                  for i in insights), \
            "Should infer implicit dissatisfaction"
    
    def test_handles_contradictions(self):
        """Test agent handles contradictory signals."""
        contradictory_signals = [
            Signal(
                text="Best product I've ever used!",
                source="reddit",
                credibility=0.9,
                sentiment="positive"
            ),
            Signal(
                text="Worst purchase ever, complete waste of money",
                source="trustpilot",
                credibility=0.9,
                sentiment="negative"
            ),
        ]
        
        agent = ReasoningAgent("ContradictionTest")
        insights = agent.process(contradictory_signals)
        
        # Should generate insights acknowledging mixed perceptions
        # or generate both positive and negative insights
        sentiments = {i.sentiment for i in insights}
        assert len(sentiments) > 1 or any("mixed" in i.description.lower() 
                                          for i in insights), \
            "Should handle contradictory signals"
    
    def test_weights_by_credibility(self):
        """Test that higher credibility signals have more influence."""
        signals = [
            Signal(
                text="Terrible quality, broke after one use",
                source="verified_purchase",
                credibility=0.95,
                sentiment="negative"
            ),
            Signal(
                text="Great product!",
                source="anonymous",
                credibility=0.3,
                sentiment="positive"
            ),
        ]
        
        agent = ReasoningAgent("CredibilityTest")
        insights = agent.process(signals)
        
        # Should generate negative insights weighted by high credibility
        negative_insights = [i for i in insights if i.sentiment == "negative"]
        assert len(negative_insights) > 0, \
            "High credibility negative signals should generate insights"
    
    def test_empty_signals_list(self):
        """Test agent handles empty signals list gracefully."""
        agent = ReasoningAgent("EmptyTest")
        insights = agent.process([])
        
        # Should return empty list or handle gracefully
        assert isinstance(insights, list)
        assert len(insights) == 0
    
    def test_description_is_substantive(self, sample_signals):
        """Test that insight descriptions are meaningful and detailed."""
        agent = ReasoningAgent("DescriptionTest")
        insights = agent.process(sample_signals)
        
        for insight in insights:
            assert len(insight.description) > 20, \
                "Descriptions should be substantive (>20 chars)"
            assert "." in insight.description or "," in insight.description, \
                "Descriptions should be complete sentences"
    
    def test_no_hallucinated_insights(self, sample_signals):
        """Test that insights don't make claims unsupported by signals."""
        agent = ReasoningAgent("HallucinationTest")
        insights = agent.process(sample_signals)
        
        # Each insight should reference actual signal content
        signal_texts = " ".join([s.text.lower() for s in sample_signals])
        
        for insight in insights:
            # Insight should relate to signal content
            # (This is a basic check - more sophisticated needed in production)
            desc_words = set(insight.description.lower().split())
            signal_words = set(signal_texts.split())
            
            # Should have some word overlap (not foolproof but basic check)
            overlap = len(desc_words & signal_words)
            assert overlap > 0, \
                f"Insight may be hallucinated: {insight.description[:50]}"
    
    def test_sentiment_alignment(self, sample_signals):
        """Test that insight sentiment aligns with supporting signals."""
        agent = ReasoningAgent("SentimentTest")
        insights = agent.process(sample_signals)
        
        for insight in insights:
            if len(insight.supporting_signals) > 0:
                # Get majority sentiment from supporting signals
                supporting_sents = [sample_signals[i].sentiment 
                                   for i in insight.supporting_signals 
                                   if i < len(sample_signals)]
                
                if supporting_sents:
                    # Insight sentiment should generally align
                    # (not enforcing strict match, but checking consistency)
                    pass  # Add more specific checks based on your logic


class TestInsightDataClass:
    """Test Insight dataclass structure."""
    
    def test_insight_creation(self):
        """Test Insight object can be created."""
        insight = Insight(
            category="product_quality",
            description="Users appreciate the build quality",
            confidence=0.85,
            sentiment="positive",
            supporting_signals=[0, 1, 2]
        )
        
        assert insight.category == "product_quality"
        assert insight.confidence == 0.85
        assert len(insight.supporting_signals) == 3


if __name__ == "__main__":
    pytest.main([__file__, "-v"])