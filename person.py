from __future__ import annotations

from datetime import date
from typing import Any

from pydantic import Field

from core.enums.gender import Gender
from core.enums.person_role import PersonRole
from core.models.base import JusticeBaseModel


class Person(JusticeBaseModel):

    full_name: str

    aliases: list[str] = Field(default_factory=list)

    role: PersonRole = PersonRole.UNKNOWN

    gender: Gender = Gender.UNKNOWN

    birth_date: date | None = None

    national_id: str | None = None

    nationality: str | None = None

    phones: list[str] = Field(default_factory=list)

    emails: list[str] = Field(default_factory=list)

    addresses: list[str] = Field(default_factory=list)

    organizations: list[str] = Field(default_factory=list)

    notes: str | None = None

    metadata: dict[str, Any] = Field(default_factory=dict)