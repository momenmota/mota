from core.models.fact import Fact


def test_fact():

    fact = Fact(

        subject="سامي",

        predicate="دخل",

        object="المصنع",

        time="19:30"

    )

    assert fact.subject == "سامي"

    assert fact.predicate == "دخل"

    assert fact.object == "المصنع"

    assert fact.time == "19:30"