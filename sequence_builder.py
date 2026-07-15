from __future__ import annotations

from collections import defaultdict, deque

from engines.timeline.models import TimelineEvent


class SequenceBuilder:
    """
    يبني Graph للأحداث ويرتبها باستخدام Topological Sort.
    """

    def build(
        self,
        events: list[TimelineEvent],
        relations: list[tuple[int, int]],
    ) -> list[TimelineEvent]:

        graph = defaultdict(list)

        indegree = defaultdict(int)

        for i in range(len(events)):
            indegree[i] = 0

        for before, after in relations:

            graph[before].append(after)

            indegree[after] += 1

        queue = deque()

        for node in indegree:

            if indegree[node] == 0:
                queue.append(node)

        result = []

        while queue:

            node = queue.popleft()

            result.append(events[node])

            for nxt in graph[node]:

                indegree[nxt] -= 1

                if indegree[nxt] == 0:
                    queue.append(nxt)

        if len(result) != len(events):

            raise ValueError(
                "Timeline contains cyclic dependencies."
            )

        return result