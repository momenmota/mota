from datetime import date

from engines.timeline.date_parser import DateParser


def test_iso_date():

    parser = DateParser()

    d = parser.extract("وقع الحادث يوم 2026-03-15")

    assert d == date(2026, 3, 15)


def test_slash_date():

    parser = DateParser()

    d = parser.extract("وقع الحادث 15/03/2026")

    assert d == date(2026, 3, 15)


def test_dash_date():

    parser = DateParser()

    d = parser.extract("وقع الحادث 15-03-2026")

    assert d == date(2026, 3, 15)


def test_arabic_month():

    parser = DateParser()

    d = parser.extract("وقع الحادث 15 مارس 2026")

    assert d == date(2026, 3, 15)


def test_today():

    parser = DateParser()

    assert parser.extract("اليوم") == date.today()