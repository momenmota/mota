from engines.timeline.time_parser import TimeParser


def test_time_parser():

    parser = TimeParser()

    result = parser.extract(

        "دخل سامي المصنع الساعة 19:30"

    )

    assert result["hour"] == 19

    assert result["minute"] == 30


def test_time_parser_without_minutes():

    parser = TimeParser()

    result = parser.extract(

        "وصل المتهم الساعة 8"

    )

    assert result["hour"] == 8

    assert result["minute"] == 0


def test_time_parser_none():

    parser = TimeParser()

    result = parser.extract(

        "دخل سامي المصنع"

    )

    assert result is None