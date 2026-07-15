from __future__ import annotations

from typing import Any

from pydantic import Field

from core.enums.location_type import LocationType
from core.models.base import JusticeBaseModel


class Location(JusticeBaseModel):
    """
    Represents a physical place.
    """

    name: str

    location_type: LocationType = LocationType.UNKNOWN

    address: str | None = None

    latitude: float | None = None

    longitude: float | None = None

    description: str | None = None

    metadata: dict[str, Any] = Field(default_factory=dict)