from dataclasses import dataclass


@dataclass
class GraphEdge:

    source: str

    target: str

    relation: str

    confidence: float = 1.0