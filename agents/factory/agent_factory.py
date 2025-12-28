from agents.interfaces.base_agent import BaseAgent

class AgentFactory:
    _registry = {}
    
    @classmethod
    def register(cls, name: str, agent_class: type):
        cls._registry[name] = agent_class
    
    @classmethod
    def create(cls, name: str, **kwargs) -> BaseAgent:
        agent_class = cls._registry.get(name)
        return agent_class(**kwargs)

# Usage:
# AgentFactory.register("perception", PerceptionAgent)
# agent = AgentFactory.create("perception", brand_name="Tesla")