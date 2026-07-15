from datetime import timedelta

from engines.timeline.relative_time_parser import RelativeTimeParser


def test_before_minutes():

    parser = RelativeTimeParser()

    result = parser.extract("قبل 10 دقائق")

    assert result == timedelta(minutes=-10)


def test_after_hours():

    parser = RelativeTimeParser()

    result = parser.extract("بعد 3 ساعات")

    assert result == timedelta(hours=3)


def test_after_days():

    parser = RelativeTimeParser()

    result = parser.extract("بعد 2 أيام")

    assert result == timedelta(days=2)


def test_immediately():

    parser = RelativeTimeParser()

    result = parser.extract("فورًا")

    assert result == timedelta(seconds=0)


def test_none():

    parser = RelativeTimeParser()

    result = parser.extract("دخل سامي المصنع")

    assert result is None