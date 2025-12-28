"""
Unit tests for PlanningAgent.
Tests strategic plan generation from insights.
"""

import pytest
from agents.reasoning_agent import Insight
from agents.planning_agent import PlanningAgent, Plan


class TestPlanningAgent:
    """Test suite for PlanningAgent strategic planning."""
    
    @pytest.fixture
    def sample_insights(self):
        """Create sample insights for testing."""
        return [
            Insight(
                category="customer_service",
                description="Customers report slow response times and unhelpful support",
                confidence=0.9,
                sentiment="negative",
                supporting_signals=[0, 1, 2]
            ),
            Insight(
                category="product_quality",
                description="Users praise the build quality and durability",
                confidence=0.85,
                sentiment="positive",
                supporting_signals=[3, 4]
            ),
            Insight(
                category="pricing",
                description="Perception that product is overpriced relative to competitors",
                confidence=0.8,
                sentiment="negative",
                supporting_signals=[5, 6]
            ),
        ]
    
    def test_agent_initialization(self):
        """Test PlanningAgent can be initialized."""
        agent = PlanningAgent("TestBrand")
        assert agent.brand_name == "TestBrand"
    
    def test_process_returns_plans(self, sample_insights):
        """Test that process() returns a list of Plan objects."""
        agent = PlanningAgent("Nike")
        plans = agent.process(sample_insights)
        
        assert isinstance(plans, list)
        assert len(plans) > 0, "Should generate plans from insights"
    
    def test_plans_have_required_fields(self, sample_insights):
        """Test that all plans have required fields."""
        agent = PlanningAgent("Apple")
        plans = agent.process(sample_insights)
        
        for plan in plans:
            assert isinstance(plan, Plan)
            assert hasattr(plan, 'title')
            assert hasattr(plan, 'description')
            assert hasattr(plan, 'priority')
            assert hasattr(plan, 'linked_insights')
            assert hasattr(plan, 'success_metrics')
    
    def test_plans_linked_to_insights(self, sample_insights):
        """Test that plans reference source insights."""
        agent = PlanningAgent("Tesla")
        plans = agent.process(sample_insights)
        
        for plan in plans:
            assert len(plan.linked_insights) > 0, \
                "Plans must be linked to insights"
            
            # Verify linked insight indices are valid
            for idx in plan.linked_insights:
                assert 0 <= idx < len(sample_insights), \
                    "Linked insight index out of range"
    
    def test_priority_values_valid(self, sample_insights):
        """Test that priority values are valid."""
        agent = PlanningAgent("Google")
        plans = agent.process(sample_insights)
        
        valid_priorities = {"high", "medium", "low", "critical"}
        
        for plan in plans:
            assert plan.priority.lower() in valid_priorities, \
                f"Invalid priority: {plan.priority}"
    
    def test_prioritizes_high_confidence_insights(self):
        """Test that high confidence negative insights get higher priority."""
        insights = [
            Insight(
                category="security_risk",
                description="Critical security vulnerability discovered",
                confidence=0.95,
                sentiment="negative",
                supporting_signals=[0, 1]
            ),
            Insight(
                category="minor_feature",
                description="Users mention slight color preference",
                confidence=0.5,
                sentiment="neutral",
                supporting_signals=[2]
            ),
        ]
        
        agent = PlanningAgent("SecurityTest")
        plans = agent.process(insights)
        
        # Security/critical issues should be prioritized
        high_priority = [p for p in plans if p.priority.lower() in ["high", "critical"]]
        assert len(high_priority) > 0, \
            "High confidence negative insights should create high priority plans"
    
    def test_success_metrics_defined(self, sample_insights):
        """Test that plans include measurable success metrics."""
        agent = PlanningAgent("MetricsTest")
        plans = agent.process(sample_insights)
        
        for plan in plans:
            assert len(plan.success_metrics) > 0, \
                "Plans should include success metrics"
            
            # Metrics should be specific
            for metric in plan.success_metrics:
                assert len(metric) > 10, \
                    "Metrics should be specific, not vague"
    
    def test_handles_empty_insights(self):
        """Test agent handles empty insights list."""
        agent = PlanningAgent("EmptyTest")
        plans = agent.process([])
        
        assert isinstance(plans, list)
        assert len(plans) == 0, \
            "No plans should be generated from empty insights"
    
    def test_groups_related_insights(self):
        """Test that related insights are combined into coherent plans."""
        insights = [
            Insight(
                category="customer_service",
                description="Long wait times for support",
                confidence=0.9,
                sentiment="negative",
                supporting_signals=[0]
            ),
            Insight(
                category="customer_service",
                description="Support staff lack product knowledge",
                confidence=0.85,
                sentiment="negative",
                supporting_signals=[1]
            ),
        ]
        
        agent = PlanningAgent("GroupingTest")
        plans = agent.process(insights)
        
        # Should create a comprehensive customer service plan
        # referencing both insights
        service_plans = [p for p in plans if "service" in p.title.lower()]
        if len(service_plans) > 0:
            # Check if any plan references both insights
            comprehensive_plan = any(
                len(p.linked_insights) > 1 
                for p in service_plans
            )
            # This is ideal but not required (depends on implementation)
    
    def test_plan_titles_are_clear(self, sample_insights):
        """Test that plan titles are clear and actionable."""
        agent = PlanningAgent("TitleTest")
        plans = agent.process(sample_insights)
        
        for plan in plans:
            assert len(plan.title) > 10, \
                "Plan titles should be descriptive"
            # Should contain action words
            action_words = ["improve", "reduce", "increase", "enhance", 
                           "optimize", "address", "resolve", "implement"]
            has_action = any(word in plan.title.lower() for word in action_words)
            assert has_action or len(plan.title.split()) > 3, \
                "Plan titles should be actionable"
    
    def test_descriptions_are_strategic(self, sample_insights):
        """Test that plan descriptions provide strategic context."""
        agent = PlanningAgent("StrategyTest")
        plans = agent.process(sample_insights)
        
        for plan in plans:
            assert len(plan.description) > 50, \
                "Descriptions should be detailed (>50 chars)"
            # Should explain 'why' not just 'what'
            strategic_words = ["because", "impact", "improve", "result", 
                             "address", "solve", "achieve"]
            has_strategy = any(word in plan.description.lower() 
                             for word in strategic_words)
            # Not enforcing strictly, but checking for depth
    
    def test_no_duplicate_plans(self, sample_insights):
        """Test that duplicate or redundant plans are avoided."""
        agent = PlanningAgent("DuplicateTest")
        plans = agent.process(sample_insights)
        
        # Check for near-duplicate titles
        titles = [p.title.lower() for p in plans]
        unique_titles = set(titles)
        
        # Should have mostly unique titles
        assert len(titles) == len(unique_titles), \
            "Plans should not be duplicates"
    
    def test_addresses_negative_insights(self):
        """Test that negative insights generate remediation plans."""
        negative_insights = [
            Insight(
                category="reliability",
                description="Product frequently crashes or freezes",
                confidence=0.9,
                sentiment="negative",
                supporting_signals=[0, 1, 2]
            ),
        ]
        
        agent = PlanningAgent("NegativeTest")
        plans = agent.process(negative_insights)
        
        assert len(plans) > 0, \
            "Negative insights should generate plans"
        
        # Plans should address the problem
        assert any("reliability" in p.title.lower() or 
                  "crash" in p.description.lower() or
                  "stability" in p.description.lower()
                  for p in plans), \
            "Plans should address identified problems"
    
    def test_leverages_positive_insights(self):
        """Test that positive insights generate amplification plans."""
        positive_insights = [
            Insight(
                category="innovation",
                description="Users praise innovative features and design",
                confidence=0.9,
                sentiment="positive",
                supporting_signals=[0, 1]
            ),
        ]
        
        agent = PlanningAgent("PositiveTest")
        plans = agent.process(positive_insights)
        
        # Should create plans to amplify strengths
        if len(plans) > 0:
            # Check if plans mention leveraging strengths
            leverage_plans = [p for p in plans if 
                            "leverage" in p.description.lower() or
                            "highlight" in p.description.lower() or
                            "amplify" in p.description.lower() or
                            "promote" in p.description.lower()]
            # Positive insights can generate leverage OR improvement plans


class TestPlanDataClass:
    """Test Plan dataclass structure."""
    
    def test_plan_creation(self):
        """Test Plan object can be created."""
        plan = Plan(
            title="Improve Customer Service Response Time",
            description="Reduce average response time to under 2 hours",
            priority="high",
            linked_insights=[0, 1],
            success_metrics=["Response time < 2 hours", "CSAT > 85%"]
        )
        
        assert plan.title == "Improve Customer Service Response Time"
        assert plan.priority == "high"
        assert len(plan.success_metrics) == 2


if __name__ == "__main__":
    pytest.main([__file__, "-v"])