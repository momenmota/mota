from core.models.fact import Fact
from core.models.evidence import Evidence
from engines.reasoning.evidence_linker import EvidenceLinker


def test_link():

    fact = Fact(

        subject="سامي",

        predicate="دخل",

        object="المصنع"

    )

    evidence = Evidence(

        title="كاميرا",

        related_to="سامي"

    )

    result = EvidenceLinker().link(

        [fact],

        [evidence]

    )

    assert len(result) == 1