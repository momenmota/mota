from core.models.fact import Fact
from engines.reasoning.timeline_builder import TimelineBuilder


def test_timeline():

    facts = [

        Fact(

            subject="سامي",

            predicate="دخل",

            object="المصنع",

            source_text="دخل سامي المصنع الساعة 09:20"

        ),

        Fact(

            subject="سامي",

            predicate="خرج",

            object="المصنع",

            source_text="خرج سامي المصنع الساعة 10:45"

        )

    ]

    timeline = TimelineBuilder().build(

        facts

    )

    assert timeline[0]["time"] == "09:20"

    assert timeline[1]["time"] == "10:45"