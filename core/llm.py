# ============================================================================
# FILE: core/llm.py - PRODUCTION VERSION
# ============================================================================
"""
Multi-Provider LLM Interface - Optimized for Quality & Cost.

Strategy:
- Fast tasks: Use Gemini Flash (free, fast)
- Deep reasoning: Use Claude Sonnet 4 (superior quality)
- Fallback: GPT-4o-mini (if needed)
"""

import os
import json
import re
from typing import Optional, Any, Literal
from dotenv import load_dotenv

load_dotenv()

LLMProvider = Literal["claude", "gemini", "openai"]


class LLMInterface:
    """
    Production-grade LLM interface with provider selection based on task complexity.
    """
    
    def __init__(
        self, 
        provider: LLMProvider = "claude",
        fast_provider: LLMProvider = "gemini"
    ):
        """
        Initialize with primary and fast providers.
        
        Args:
            provider: Main provider for deep reasoning (default: claude)
            fast_provider: Fast provider for simple tasks (default: gemini)
        """
        self.provider = provider.lower()
        self.fast_provider = fast_provider.lower()
        
        print(f"🧠 Initializing LLM System...")
        print(f"   Primary Provider: {self.provider.upper()} (Deep Reasoning)")
        print(f"   Fast Provider: {self.fast_provider.upper()} (Quick Tasks)")
        
        # Initialize both providers
        self._init_provider(self.provider, is_primary=True)
        if self.fast_provider != self.provider:
            self._init_provider(self.fast_provider, is_primary=False)
    
    def _init_provider(self, provider: str, is_primary: bool = True):
        """Initialize a specific provider."""
        if provider == "claude":
            self._init_claude(is_primary)
        elif provider == "gemini":
            self._init_gemini(is_primary)
        elif provider == "openai":
            self._init_openai(is_primary)
    
    def _init_claude(self, is_primary: bool):
        """Initialize Anthropic Claude - BEST for deep reasoning."""
        try:
            from anthropic import Anthropic
        except ImportError:
            raise ImportError(
                "anthropic not installed. Run: pip install anthropic"
            )
        
        api_key = os.getenv("ANTHROPIC_API_KEY")
        if not api_key:
            raise ValueError(
                "❌ ANTHROPIC_API_KEY not found!\n"
                "Get key at: https://console.anthropic.com/\n"
                "Add to .env: ANTHROPIC_API_KEY=your-key-here"
            )
        
        if is_primary:
            self.claude_client = Anthropic(api_key=api_key)
            self.claude_model = "claude-sonnet-4-20250514"
            print(f"   ✓ Claude Sonnet 4 ready (Superior reasoning)")
        else:
            self.claude_client_fast = Anthropic(api_key=api_key)
    
    def _init_gemini(self, is_primary: bool):
        """Initialize Google Gemini - FAST and FREE."""
        try:
            import google.generativeai as genai
        except ImportError:
            raise ImportError(
                "google-generativeai not installed. Run: pip install google-generativeai"
            )
        
        api_key = os.getenv("GEMINI_API_KEY")
        if not api_key:
            raise ValueError(
                "❌ GEMINI_API_KEY not found!\n"
                "Get free key at: https://aistudio.google.com/app/apikey\n"
                "Add to .env: GEMINI_API_KEY=your-key-here"
            )
        
        genai.configure(api_key=api_key)
        
        if is_primary:
            self.gemini_model = genai.GenerativeModel('gemini-1.5-flash')
            print(f"   ✓ Gemini 1.5 Flash ready (Fast & Free)")
        else:
            self.gemini_model_fast = genai.GenerativeModel('gemini-1.5-flash')
    
    def _init_openai(self, is_primary: bool):
        """Initialize OpenAI - Fallback option."""
        from crewai import LLM
        
        api_key = os.getenv("OPENAI_API_KEY")
        if not api_key:
            raise ValueError("❌ OPENAI_API_KEY not found in .env")
        
        if is_primary:
            self.openai_model = LLM(
                model="gpt-4o-mini",
                api_key=api_key,
                temperature=0.2,
            )
            print(f"   ✓ GPT-4o-mini ready")
    
    def generate(
        self, 
        prompt: str, 
        system_prompt: Optional[str] = None,
        use_fast: bool = False
    ) -> str:
        """
        Generate text completion.
        
        Args:
            prompt: User prompt
            system_prompt: System instructions
            use_fast: Use fast provider for simple tasks
        """
        provider = self.fast_provider if use_fast else self.provider
        
        try:
            if provider == "claude":
                return self._generate_claude(prompt, system_prompt)
            elif provider == "gemini":
                return self._generate_gemini(prompt, system_prompt)
            elif provider == "openai":
                return self._generate_openai(prompt, system_prompt)
        except Exception as e:
            print(f"❌ LLM Error ({provider}): {e}")
            return ""
    
    def _generate_claude(self, prompt: str, system_prompt: Optional[str] = None) -> str:
        """Generate with Claude - BEST quality."""
        from core.langfuse_config import track_llm_generation
        
        messages = [{"role": "user", "content": prompt}]
        
        response = self.claude_client.messages.create(
            model=self.claude_model,
            max_tokens=4096,
            temperature=0.2,
            system=system_prompt or "You are an expert brand perception analyst.",
            messages=messages
        )
        
        output_text = response.content[0].text
        
        # Track with Langfuse
        track_llm_generation(
            name="claude_generation",
            model=self.claude_model,
            input_text=f"System: {system_prompt}\n\nUser: {prompt}"[:2000],  # First 2000 chars
            output_text=output_text[:2000],  # First 2000 chars
            metadata={
                "temperature": 0.2,
                "max_tokens": 4096,
                "provider": "anthropic"
            }
        )
        
        return output_text

    
    def _generate_gemini(self, prompt: str, system_prompt: Optional[str] = None) -> str:
        """Generate with Gemini - FAST and free."""
        from core.langfuse_config import track_llm_generation
        
        full_prompt = prompt
        if system_prompt:
            full_prompt = f"{system_prompt}\n\n{prompt}"
        
        response = self.gemini_model.generate_content(full_prompt)
        output_text = response.text
        
        # Track with Langfuse
        track_llm_generation(
            name="gemini_generation",
            model="gemini-1.5-flash",
            input_text=full_prompt[:2000],
            output_text=output_text[:2000],
            metadata={"provider": "google"}
        )
        
        return output_text
    
    def _generate_openai(self, prompt: str, system_prompt: Optional[str] = None) -> str:
        """Generate with OpenAI - Fallback."""
        full_prompt = prompt
        if system_prompt:
            full_prompt = f"{system_prompt}\n\n{prompt}"
        
        response = self.openai_model.call(
            messages=[{"role": "user", "content": full_prompt}]
        )
        
        if isinstance(response, dict) and "choices" in response:
            return response["choices"][0]["message"]["content"]
        return str(response)
    
    def generate_json(
        self, 
        prompt: str, 
        system_prompt: Optional[str] = None,
        use_fast: bool = False
    ) -> Any:
        """Generate JSON response with parsing."""
        response = self.generate(prompt, system_prompt, use_fast)
        
        if not response:
            return []
        
        # Extract JSON from markdown
        json_match = re.search(r'```json\s*(.*?)\s*```', response, re.DOTALL)
        if json_match:
            response = json_match.group(1)
        
        # Extract JSON array/object
        json_match = re.search(r'(\[.*\]|\{.*\})', response, re.DOTALL)
        if json_match:
            response = json_match.group(1)
        
        try:
            return json.loads(response)
        except json.JSONDecodeError:
            print(f"⚠️  Failed to parse JSON")
            return [] if "[" in response else {}


def build_llm(
    provider: LLMProvider = "claude",
    fast_provider: LLMProvider = "gemini"
) -> LLMInterface:
    """
    Factory function for production LLM setup.
    
    Recommended configuration:
    - provider="claude" for deep reasoning (Reasoning Agent)
    - fast_provider="gemini" for quick tasks (if needed)
    
    Args:
        provider: Main provider for complex reasoning
        fast_provider: Fast provider for simple tasks
    """
    return LLMInterface(provider=provider, fast_provider=fast_provider)