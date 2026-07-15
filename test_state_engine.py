from core.models.event import Event
from engines.reasoning.state_engine import StateEngine


def test_state_engine():

    engine = StateEngine()

    engine.update(

        Event(

            verb="دخل",

            subject="سامي",

            location="المصنع",

        )

    )

    assert engine.get("سامي")["inside"] is True

    assert engine.get("سامي")["location"] == "المصنع"

    engine.update(

        Event(

            verb="خرج",

            subject="سامي",

        )

    )

    assert engine.get("سامي")["inside"] is False

    assert engine.get("سامي")["location"] is None