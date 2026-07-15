from __future__ import annotations

from .suspect_detector import SuspectDetector
from .witness_detector import WitnessDetector
from .evidence_analyzer import EvidenceAnalyzer
from .gap_detector import GapDetector
from .consistency_checker import ConsistencyChecker
from .recommendation_engine import RecommendationEngine


class InvestigationEngine:

    def __init__(self):

        self.suspects = SuspectDetector()

        self.witnesses = WitnessDetector()

        self.evidence = EvidenceAnalyzer()

        self.gaps = GapDetector()

        self.consistency = ConsistencyChecker()

        self.recommendations = RecommendationEngine()

    def analyze(self, case):

        suspect_report = self.suspects.detect(case)

        witness_report = self.witnesses.detect(case)

        evidence_report = self.evidence.analyze(case)

        gaps = self.gaps.detect(case)

        consistency = self.consistency.check(case)

        recommendations = self.recommendations.build(
            case,
            suspect_report,
            witness_report,
            evidence_report,
            gaps,
            consistency,
        )

        return {
            "suspects": suspect_report,
            "witnesses": witness_report,
            "evidence": evidence_report,
            "gaps": gaps,
            "consistency": consistency,
            "recommendations": recommendations,
        }