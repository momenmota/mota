from enum import Enum


class StatementType(str, Enum):

    UNKNOWN = "Unknown"

    WITNESS = "Witness"

    SUSPECT = "Suspect"

    VICTIM = "Victim"

    EXPERT = "Expert"

    POLICE = "Police"

    PROSECUTION = "Prosecution"

    DEFENSE = "Defense"

    JUDGE = "Judge"

    OTHER = "Other"