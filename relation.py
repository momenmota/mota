from __future__ import annotations

from uuid import uuid4

from pydantic import BaseModel, Field


class Relation(BaseModel):

    id: str = Field(default_factory=lambda: str(uuid4()))

    source: str

    target: str

    relation: str

    confidence: float = 1.0