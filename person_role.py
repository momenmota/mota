from enum import Enum


class PersonRole(str, Enum):

    UNKNOWN = "Unknown"

    VICTIM = "Victim"

    SUSPECT = "Suspect"

    ACCUSED = "Accused"

    WITNESS = "Witness"

    EXPERT = "Expert"

    INVESTIGATOR = "Investigator"

    PROSECUTOR = "Prosecutor"

    LAWYER = "Lawyer"

    JUDGE = "Judge"

    POLICE = "Police"

    INFORMANT = "Informant"

    RELATIVE = "Relative"

    OTHER = "Other"