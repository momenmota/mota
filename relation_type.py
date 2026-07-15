from enum import Enum


class RelationType(str, Enum):

    UNKNOWN = "Unknown"

    KNOWS = "Knows"

    WORKS_FOR = "WorksFor"

    MANAGES = "Manages"

    OWNS = "Owns"

    VISITED = "Visited"

    PRESENT_AT = "PresentAt"

    CALLED = "Called"

    EMAILED = "Emailed"

    SENT_MESSAGE = "SentMessage"

    TRANSFERRED_MONEY = "TransferredMoney"

    RELATED_TO = "RelatedTo"

    USED = "Used"

    FOUND_AT = "FoundAt"

    CREATED = "Created"

    DELETED = "Deleted"

    OTHER = "Other"