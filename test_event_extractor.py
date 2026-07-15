from engines.events.event_extractor import EventExtractor


def test_event_extractor():

    extractor = EventExtractor()

    events = extractor.extract(

        "سامي دخل المصنع"

    )

    assert len(events) == 1

    event = events.events[0]

    assert event.subject == "سامي"

    assert event.verb == "دخل"

    assert event.object == "المصنع"