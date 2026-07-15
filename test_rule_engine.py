from engines.reasoning.rule_engine import RuleEngine
from core.models.event import Event
from core.models.case import Case


def test_rule_engine():

    case = Case()

    case.events.append(

        Event(

            verb="دخل",

            subject="سامي",

            location="المصنع",

        )

    )

    result = RuleEngine().apply(case)

    rules = result["rules"]
    entities = result["entities"]

    assert rules["سامي_inside"] is True
    assert rules["سامي_location"] == "المصنع"

    assert entities["سامي"]["inside"] is True
    assert entities["سامي"]["location"] == "المصنع"