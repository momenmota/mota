from __future__ import annotations

from pydantic import BaseModel, Field


class Report(BaseModel):

    summary: str = ""

    contradictions: list = Field(default_factory=list)

    defense_points: list = Field(default_factory=list)

    prosecution_points: list = Field(default_factory=list)

    judge_notes: list = Field(default_factory=list)

    score: float = 0.0