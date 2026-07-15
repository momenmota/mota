from core.models.evidence import Evidence
from engines.reasoning.evidence_strength_engine import EvidenceStrengthEngine


def test_evidence_strength():

    evidence = Evidence(
        title="كاميرا المراقبة",
        evidence_type="CAMERA",
    )

    score = EvidenceStrengthEngine().score(evidence)

    assert score == 1.0