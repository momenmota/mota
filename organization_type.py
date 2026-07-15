from enum import Enum


class OrganizationType(str, Enum):

    UNKNOWN = "Unknown"

    COMPANY = "Company"

    BANK = "Bank"

    COURT = "Court"

    PROSECUTION = "Prosecution"

    POLICE = "Police"

    HOSPITAL = "Hospital"

    FORENSIC = "Forensic"

    GOVERNMENT = "Government"

    UNIVERSITY = "University"

    MEDIA = "Media"

    OTHER = "Other"