from engines.timeline.models import TimelineEvent
from engines.timeline.sequence_builder import SequenceBuilder


def test_sequence_builder():

    builder = SequenceBuilder()

    events = [

        TimelineEvent(title="دخول سامي"),

        TimelineEvent(title="انقطاع الكهرباء"),

        TimelineEvent(title="الانفجار"),

    ]

    relations = [

        (0, 1),

        (1, 2)

    ]

    ordered = builder.build(events, relations)

    assert ordered[0].title == "دخول سامي"

    assert ordered[1].title == "انقطاع الكهرباء"

    assert ordered[2].title == "الانفجار"


def test_cycle_detection():

    builder = SequenceBuilder()

    events = [

        TimelineEvent(title="A"),

        TimelineEvent(title="B")

    ]

    relations = [

        (0, 1),

        (1, 0)

    ]

    try:

        builder.build(events, relations)

        assert False

    except ValueError:

        assert True