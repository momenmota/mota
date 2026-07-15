from datetime import datetime

from engines.timeline.models import Timeline
from engines.timeline.models import TimelineEvent


def test_timeline_models():

    timeline = Timeline()

    event = TimelineEvent(

        title="دخول",

        actor="سامي",

        action="دخل",

        location="المصنع",

        absolute_datetime=datetime(2026, 5, 1, 19, 30)

    )

    timeline.add(event)

    assert len(timeline) == 1

    assert timeline.events[0].actor == "سامي"