from abc import ABC, abstractmethod
from typing import TypeVar, Generic, Dict
from pydantic import BaseModel


InputSchemaT = TypeVar("InputSchemaT", bound=BaseModel)
OutputSchemaT = TypeVar("OutputSchemaT", bound=BaseModel)


class BaseAgent(ABC, Generic[InputSchemaT, OutputSchemaT]):
    """
    Base interface for all agents.
    Enforces strict separation between orchestration and agent logic.
    """

    @abstractmethod
    def validate_input(self, input_data: InputSchemaT) -> None:
        """Raise exception if input is invalid"""
        pass

    @abstractmethod
    def process(self, input_data: InputSchemaT) -> OutputSchemaT:
        """Pure business logic only"""
        pass

    @abstractmethod
    def get_metadata(self) -> Dict:
        """Agent identity, version, supported schema"""
        pass


