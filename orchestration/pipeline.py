from typing import List, Any, Type
from dataclasses import dataclass

from agents.interfaces.base_agent import BaseAgent


@dataclass
class PipelineStage:
    name: str
    agent: BaseAgent
    input_schema: Type
    output_schema: Type


class Pipeline:
    """
    Framework-agnostic orchestration pipeline.
    """

    def __init__(self, stages: List[PipelineStage]):
        self.stages = stages

    def execute(self, input_data: Any) -> Any:
        result = input_data

        for stage in self.stages:
            # Optional: runtime schema safety
            if stage.input_schema and not isinstance(result, stage.input_schema):
                raise TypeError(
                    f"Stage '{stage.name}' expected {stage.input_schema}, "
                    f"got {type(result)}"
                )

            result = stage.agent.process(result)

        return result
