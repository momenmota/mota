from dataclasses import dataclass, field
from typing import Any


@dataclass
class GraphNode:

    id: str

    node_type: str

    data: Any

    metadata: dict = field(default_factory=dict)