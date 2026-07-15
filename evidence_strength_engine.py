from __future__ import annotations


class EvidenceStrengthEngine:

    DEFAULT_SCORES = {
        "camera": 1.00,
        "forensics": 0.95,
        "fingerprint": 0.90,
        "dna": 0.95,
        "document": 0.80,
        "witness": 0.60,
        "statement": 0.50,
        "unknown": 0.30,
    }

    def score(self, evidence) -> float:
        """
        Calculate a confidence score for an evidence object.
        Supports the current JusticeOS Evidence model.
        """

        evidence_type = getattr(
            evidence,
            "evidence_type",
            "UNKNOWN",
        )

        evidence_type = str(evidence_type).strip().lower()

        return self.DEFAULT_SCORES.get(
            evidence_type,
            self.DEFAULT_SCORES["unknown"],
        )