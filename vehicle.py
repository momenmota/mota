from typing import Any

from pydantic import Field

from core.models.base import JusticeBaseModel


class Vehicle(JusticeBaseModel):

    plate_number: str | None = None

    color: str | None = None

    model: str | None = None

    manufacturer: str | None = None

    owner: str | None = None

    metadata: dict[str, Any] = Field(default_factory=dict)
    