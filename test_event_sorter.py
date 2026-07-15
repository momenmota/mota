from datetime import datetime

from engines.timeline.event_sorter import EventSorter
from engines.timeline.models import TimelineEvent


def test_event_sorter():

    sorter = EventSorter()

    events = [

        TimelineEvent(

            title="الثاني",

            absolute_datetime=datetime(2026, 5, 1, 20, 0)

        ),

        TimelineEvent(

            title="الأول",

            absolute_datetime=datetime(2026, 5, 1, 19, 0)

        ),

    ]

    result = sorter.sort(events)

    assert result[0].title == "الأول"

    assert result[1].title == "الثاني"


def test_duplicate_detection():

    sorter = EventSorter()

    events = [

        TimelineEvent(

            title="دخول",

            actor="سامي",

            absolute_datetime=datetime(2026, 5, 1, 19, 0)

        ),

        TimelineEvent(

            title="دخول",

            actor="سامي",

            absolute_datetime=datetime(2026, 5, 1, 19, 0)

        )

    ]

    warnings = sorter.validate(events)

    assert len(warnings) == 1