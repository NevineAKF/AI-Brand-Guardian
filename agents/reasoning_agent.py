# ============================================================================
# FILE: agents/reasoning_agent.py - ENHANCED WITH CLAUDE
# ============================================================================
"""
Reasoning Agent - Deep semantic analysis with Claude Sonnet 4.
"""

from dataclasses import dataclass, field
from typing import List, Dict, Optional
from agents.perception_agent import Signal
from core.llm import build_llm


@dataclass(frozen=True)
class Insight:
    """Brand insight with deep analysis."""
    category: str
    description: str
    evidence: List[str]
    confidence: float
    sentiment: str = "neutral"
    implicit_beliefs: List[str] = field(default_factory=list)
    emotional_tone: Optional[str] = None
    unmet_expectations: List[str] = field(default_factory=list)
    customer_mental_model: Optional[str] = None


class ReasoningAgent:
    """
    Deep reasoning with Claude Sonnet 4 for superior analysis.
    """
    
    def __init__(self, brand_name: str):
        self.brand_name = brand_name
        # Use Claude for deep reasoning
        self.llm = build_llm(provider="claude", fast_provider="gemini")
    
    def _rule_interpret(self, signal: Signal) -> Optional[Insight]:
        """Fast rule-based interpretation (40% of insights)."""
        text = signal.text.lower()
        
        # Operational issues
        if any(w in text for w in ["slow", "delay", "late", "waiting"]):
            if any(w in text for w in ["delivery", "shipping", "order"]):
                return Insight(
                    category="operational_pain",
                    description="Customers experience delivery delays",
                    evidence=[signal.text],
                    confidence=signal.confidence * 0.9,
                    sentiment="negative",
                    implicit_beliefs=["Brand doesn't prioritize speed"],
                    unmet_expectations=["Fast delivery promised but not delivered"]
                )
        
        # Service strength
        if any(w in text for w in ["amazing", "excellent", "great", "fantastic", "best"]):
            if any(w in text for w in ["support", "service", "help", "team", "response"]):
                return Insight(
                    category="service_strength",
                    description="Strong customer support perception",
                    evidence=[signal.text],
                    confidence=signal.confidence * 0.95,
                    sentiment="positive",
                    implicit_beliefs=["Brand cares about customers"]
                )
        
        # Pricing concerns
        if any(w in text for w in ["expensive", "pricey", "costly", "worth", "price"]):
            if any(w in text for w in ["not sure", "confusing", "unclear", "hesitant"]):
                return Insight(
                    category="pricing_uncertainty",
                    description="Value proposition unclear",
                    evidence=[signal.text],
                    confidence=signal.confidence * 0.85,
                    sentiment="negative",
                    emotional_tone="confusion",
                    unmet_expectations=["Clear pricing information"]
                )
        
        return None
    
    def _deep_llm_analysis(self, signals: List[Signal]) -> List[Insight]:
        from core.security import sanitize_for_llm_prompt
        
        if not signals:
            return []
        
        # Sanitize brand name for LLM prompt
        safe_brand_name = sanitize_for_llm_prompt(self.brand_name)
        
        # Batch and sanitize signals
        signal_texts = []
        for s in signals[:30]:
            safe_text = sanitize_for_llm_prompt(s.text)
            safe_source = sanitize_for_llm_prompt(s.source)
            signal_texts.append(f"[{safe_source}] {safe_text}")
        
        system_prompt = """You are a world-class brand perception analyst with expertise in:
- Extracting implicit beliefs and mental models from customer language
- Detecting unmet expectations and violated assumptions
- Identifying emotional patterns and cognitive biases
- Understanding cultural context and social narratives

Your analysis goes beyond surface sentiment to reveal HOW the brand exists in customers' minds."""

        # Use safe brand name in prompt
        prompt = f"""Analyze these real customer signals about the brand:

{chr(10).join(signal_texts)}


Perform DEEP semantic analysis to extract:

1. **Implicit Beliefs**: What underlying assumptions do customers hold?
   - Example: "quality varies" → belief that brand lacks consistent standards

2. **Unmet Expectations**: What did customers expect vs. what happened?
   - Example: "support takes forever" → expected fast response, got slow service

3. **Mental Models**: How do customers categorize this brand in their minds?
   - Example: "premium but not worth it" → mental model is "overpriced luxury"

4. **Emotional Patterns**: What emotions drive their opinions?
   - Frustration, delight, confusion, trust, disappointment?

5. **Contradictions**: Where do customers express mixed feelings?
   - Example: "love the product but hate the price"

Output ONLY a JSON array with this structure:
[
  {{
    "category": "expectation_violation",
    "description": "Clear insight about the brand perception pattern",
    "sentiment": "negative",
    "confidence": 0.85,
    "implicit_beliefs": ["underlying belief 1", "underlying belief 2"],
    "unmet_expectations": ["what customers expected but didn't get"],
    "emotional_tone": "frustration",
    "customer_mental_model": "how customers mentally categorize the brand"
  }}
]

Be thorough. Extract 3-7 deep insights. Focus on patterns across multiple signals.
Return ONLY the JSON array."""

        try:
            result = self.llm.generate_json(prompt, system_prompt, use_fast=False)
            
            if not isinstance(result, list):
                return []
            
            insights = []
            for item in result:
                insights.append(Insight(
                    category=item.get("category", "unknown"),
                    description=item.get("description", ""),
                    evidence=[s.text for s in signals],
                    confidence=float(item.get("confidence", 0.7)),
                    sentiment=item.get("sentiment", "neutral"),
                    implicit_beliefs=item.get("implicit_beliefs", []),
                    emotional_tone=item.get("emotional_tone"),
                    unmet_expectations=item.get("unmet_expectations", []),
                    customer_mental_model=item.get("customer_mental_model")
                ))
            
            return insights
        except Exception as e:
            print(f"❌ Deep analysis error: {e}")
            return []
    
    def process(self, signals: List[Signal]) -> List[Insight]:
        """
        Hybrid processing: Fast rules + Deep LLM analysis.
        """
        print("     • Running rule-based analysis...", end=" ")
        insights = []
        
        # Phase 1: Rule-based (fast)
        for signal in signals:
            rule_insight = self._rule_interpret(signal)
            if rule_insight:
                insights.append(rule_insight)
        
        print(f"✓ {len(insights)} quick insights")
        
        # Phase 2: Deep LLM analysis (quality)
        print("     • Running deep semantic analysis with Claude...", end=" ")
        llm_insights = self._deep_llm_analysis(signals)
        insights.extend(llm_insights)
        print(f"✓ {len(llm_insights)} deep insights")
        
        # Deduplicate
        seen = set()
        unique = []
        for ins in insights:
            if ins.category not in seen:
                unique.append(ins)
                seen.add(ins.category)
        
        return sorted(unique, key=lambda x: x.confidence, reverse=True)