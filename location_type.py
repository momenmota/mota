from enum import Enum


class LocationType(str, Enum):

    UNKNOWN = "Unknown"

    STREET = "Street"

    HOUSE = "House"

    APARTMENT = "Apartment"

    BUILDING = "Building"

    OFFICE = "Office"

    WAREHOUSE = "Warehouse"

    PORT = "Port"

    AIRPORT = "Airport"

    COURT = "Court"

    POLICE_STATION = "PoliceStation"

    HOSPITAL = "Hospital"

    PRISON = "Prison"

    VEHICLE = "Vehicle"

    OTHER = "Other"