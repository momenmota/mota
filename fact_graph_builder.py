from core.models.fact_graph import FactGraph
from core.models.graph_node import GraphNode
from core.models.graph_edge import GraphEdge


class FactGraphBuilder:

    def build(self, events):

        graph = FactGraph()

        for event in events:

            if event.subject:

                graph.add_node(

                    GraphNode(

                        id=event.subject,

                        label=event.subject,

                        type="PERSON"

                    )

                )

            if event.object:

                graph.add_node(

                    GraphNode(

                        id=event.object,

                        label=event.object,

                        type="OBJECT"

                    )

                )

            if event.subject and event.object:

                graph.add_edge(

                    GraphEdge(

                        source=event.subject,

                        target=event.object,

                        relation=event.verb

                    )

                )

        return graph