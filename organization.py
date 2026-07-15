from __future__ import annotations

from typing import Any

from pydantic import Field

from core.enums.organization_type import OrganizationType
from core.models.base import JusticeBaseModel


class Organization(JusticeBaseModel):
    """
    Represents any legal entity.
    """

    name: str

    organization_type: OrganizationType = OrganizationType.UNKNOWN

    address: str | None = None

    phones: list[str] = Field(default_factory=list)

    emails: list[str] = Field(default_factory=list)

    notes: str | None = None

    metadata: dict[str, Any] = Field(default_factory=dict)