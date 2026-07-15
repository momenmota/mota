from core.graph.builder import GraphBuilder
from core.models.person import Person


def test_graph():

    builder = GraphBuilder()

    person = Person(full_name="طارق عزمي")

    builder.add_entity(person, "Person")

    graph = builder.build()

    assert len(graph.nodes) == 1