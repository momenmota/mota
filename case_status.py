from enum import Enum


class CaseStatus(str, Enum):
    DRAFT = "Draft"
    UNDER_INVESTIGATION = "Under Investigation"
    IN_COURT = "In Court"
    CLOSED = "Closed"