from core.models.fact import Fact
from engines.reasoning.contradiction_engine import ContradictionEngine


def test_contradiction():

    facts = [

        Fact(

            subject="سامي",

            predicate="كان",

            object="القاهرة"

        ),

        Fact(

            subject="سامي",

            predicate="كان",

            object="الإسكندرية"

        )

    ]

    result = ContradictionEngine().detect(facts)

    assert len(result) == 1