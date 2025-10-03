from enum import Enum

class Modality(str, Enum):
    IN_PERSON = "In-person"
    TELEHEALTH = "Telehealth"
    HOME_VISIT = "Home Visit"
    GROUP = "Group"
    OTHER = "Other"

class ClinicSize(str, Enum):
    SMALL = "Small (private practice)"
    MEDIUM = "Medium (group practice)"
    LARGE = "Large (multi-specialty or hospital-affiliated)"
    UNIVERSITY = "Large (university-affiliated)"
    CHILDRENS = "Large (children's hospital)"
    MULTI_LOCATION = "Large (multi-location)"
    OTHER = "Other"
