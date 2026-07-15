from enum import Enum


class EvidenceType(str, Enum):

    UNKNOWN = "Unknown"

    DNA = "DNA"

    FINGERPRINT = "Fingerprint"

    CCTV = "CCTV"

    DOCUMENT = "Document"

    PHONE = "Phone"

    EMAIL = "Email"

    MESSAGE = "Message"

    FINANCIAL = "Financial"

    FORENSIC = "Forensic"

    WEAPON = "Weapon"

    PHOTO = "Photo"

    VIDEO = "Video"

    AUDIO = "Audio"

    DIGITAL = "Digital"

    TESTIMONY = "Testimony"

    OTHER = "Other"