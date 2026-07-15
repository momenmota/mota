from collections import defaultdict


class ContradictionEngine:

    def detect(self, data):

        # يدعم FactGraph
        if hasattr(data, "nodes"):
            return self._detect_graph(data)

        # يدعم list[Fact]
        return self._detect_facts(data)

    def _detect_graph(self, graph):

        contradictions = []

        groups = defaultdict(list)

        for node in graph.nodes:

            label = getattr(node, "label", "").strip()

            node_type = getattr(node, "type", "").strip()

            groups[(node_type, label)].append(node)

        for key, items in groups.items():

            if len(items) > 1:

                contradictions.append({

                    "type": "duplicate",

                    "key": key,

                    "count": len(items)

                })

        return contradictions

    def _detect_facts(self, facts):

        contradictions = []

        groups = defaultdict(list)

        for fact in facts:

            key = (

                fact.subject.strip(),

                fact.predicate.strip()

            )

            groups[key].append(fact)

        for key, items in groups.items():

            values = {

                item.object.strip()

                for item in items

            }

            if len(values) > 1:

                contradictions.append({

                    "subject": key[0],

                    "predicate": key[1],

                    "values": sorted(values)

                })

        return contradictions