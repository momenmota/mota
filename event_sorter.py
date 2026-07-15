from __future__ import annotations

from datetime import datetime
from typing import Any


class EventSorter:

    def sort(self, events: list[Any]):

        return sorted(
            events,
            key=self._sort_key
        )

    def _sort_key(self, event):

        dt = getattr(event, "absolute_datetime", None)

        if dt is None:
            dt = getattr(event, "time", None)

        if isinstance(dt, datetime):

            return (
                0,
                dt,
                -getattr(event, "confidence", 1.0)
            )

        return (

            1,

            datetime.max,

            -getattr(event, "confidence", 1.0)

        )

    def validate(self, events):

        warnings = []

        seen = set()

        for event in events:

            key = (

                getattr(event, "title", ""),

                getattr(event, "actor", getattr(event, "subject", "")),

                getattr(event, "absolute_datetime", getattr(event, "time", None))

            )

            if key in seen:

                warnings.append(
                    f"Duplicate event: {key}"
                )

            seen.add(key)

        return warnings