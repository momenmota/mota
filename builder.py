from core.graph.graph import KnowledgeGraph
from core.graph.node import GraphNode


class GraphBuilder:

    def __init__(self):

        self.graph = KnowledgeGraph()

    def add_entity(self, entity, entity_type: str):

        node = GraphNode(

            id=entity.id,

            node_type=entity_type,

            data=entity

        )

        self.graph.add_node(node)

        return node

    def build(self):

        return self.graph