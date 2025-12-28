from pydantic_settings import BaseSettings
from typing import Optional

class LLMSettings(BaseSettings):
    primary_provider: str = "claude"
    claude_api_key: str
    gemini_api_key: Optional[str] = None
    model_temperature: float = 0.2
    max_tokens: int = 4096
    
    class Config:
        env_prefix = "LLM_"

class AppSettings(BaseSettings):
    environment: str = "development"
    debug: bool = False
    secret_key: str
    daily_budget_usd: float = 1.0
    
    class Config:
        env_file = ".env"

settings = AppSettings()
llm_settings = LLMSettings()