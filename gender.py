from enum import Enum


class Gender(str, Enum):

    UNKNOWN = "Unknown"

    MALE = "Male"

    FEMALE = "Female"