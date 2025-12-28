from typing import Dict, List, Optional
from dataclasses import dataclass, field
from enum import Enum
import uuid


# -----------------------------
# Node Types
# -----------------------------
class NodeType(str, Enum):
    SIGNAL = "signal"
    INSIGHT = "insight"
    PLAN = "plan"
    ACTION = "action"


# -----------------------------
# Provenance Node
# -----------------------------
@dataclass
class ProvenanceNode:
    node_id: str
    node_type: NodeType
    data: Dict


# -----------------------------
# Provenance Edge
# -----------------------------
@dataclass
class ProvenanceEdge:
    from_id: str
    to_id: str
    relationship: str


# -----------------------------
# Provenance Graph
# -----------------------------
class ProvenanceGraph:
    def __init__(self):
        self.nodes: Dict[str, ProvenanceNode] = {}
        self.edges: List[ProvenanceEdge] = []

    def add_node(
        self,
        node_type: NodeType,
        data: Dict,
        node_id: Optional[str] = None
    ) -> str:
        node_id = node_id or str(uuid.uuid4())
        self.nodes[node_id] = ProvenanceNode(
            node_id=node_id,
            node_type=node_type,
            data=data
        )
        return node_id

    def add_edge(
        self,
        from_id: str,
        to_id: str,
        relationship: str
    ):
        self.edges.append(
            ProvenanceEdge(
                from_id=from_id,
                to_id=to_id,
                relationship=relationship
            )
        )

    def get_lineage(self, output_id: str) -> List[ProvenanceNode]:
        """
        Returns all upstream nodes that influenced the given output node.
        """
        visited = set()
        lineage = []

        def dfs(node_id: str):
            for edge in self.edges:
                if edge.to_id == node_id and edge.from_id not in visited:
                    visited.add(edge.from_id)
                    node = self.nodes.get(edge.from_id)
                    if node:
                        lineage.append(node)
                        dfs(edge.from_id)

        dfs(output_id)
        return lineage


# -----------------------------
# Provenance Tracker (Facade)
# -----------------------------
class ProvenanceTracker:
    def __init__(self):
        self.graph = ProvenanceGraph()

    def track_signal_to_insight(
        self,
        signal_data: Dict,
        insight_data: Dict
    ) -> str:
        signal_id = self.graph.add_node(
            node_type=NodeType.SIGNAL,
            data=signal_data
        )

        insight_id = self.graph.add_node(
            node_type=NodeType.INSIGHT,
            data=insight_data
        )

        self.graph.add_edge(
            from_id=signal_id,
            to_id=insight_id,
            relationship="influences"
        )

        return insight_id

    def get_insight_provenance(self, insight_id: str) -> List[ProvenanceNode]:
        return self.graph.get_lineage(insight_id)
