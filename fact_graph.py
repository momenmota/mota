from pydantic import Field

from core.models.base import JusticeBaseModel
from core.models.graph_node import GraphNode
from core.models.graph_edge import GraphEdge


class FactGraph(JusticeBaseModel):

    nodes: list[GraphNode] = Field(default_factory=list)

    edges: list[GraphEdge] = Field(default_factory=list)

    def add_node(self, node: GraphNode):

        if not any(n.id == node.id for n in self.nodes):
            self.nodes.append(node)

    def add_edge(self, edge: GraphEdge):

        self.edges.append(edge)