from engines.events.event_extractor import EventExtractor
from engines.reasoning.fact_graph_builder import FactGraphBuilder


def test_fact_graph_builder():

    events = EventExtractor().extract(

        "سامي دخل المصنع"

    )

    graph = FactGraphBuilder().build(events)

    assert len(graph.nodes) == 2

    assert len(graph.edges) == 1

    assert graph.edges[0].relation == "دخل"