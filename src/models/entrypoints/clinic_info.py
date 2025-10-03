from pydantic import BaseModel, HttpUrl
from typing import List, Dict, Optional
from src.models.enums import Modality, ClinicSize

class ClinicUrls(BaseModel):
    home: HttpUrl
    other_urls: list[str] = []

class ClinicInfo(BaseModel):
    name: str
    urls: ClinicUrls
    specialties: List[str]
    modalities: List[Modality]
    location: str
    clinic_size: ClinicSize

# Example usage:
# clinic = ClinicInfo(
#     name="MedStar Health Primary Care at Lafayette Centre",
#     urls=ClinicUrls(home="https://www.medstarhealth.org/locations/primary-care-lafayette-centre"),
#     specialty="PCP",
#     modalities=[Modality.IN_PERSON, Modality.TELEHEALTH],
#     location="Washington, DC",
#     clinic_size=ClinicSize.LARGE
# )

def create_clinic_info() -> ClinicInfo:
    return ClinicInfo(
        name="",
        urls=ClinicUrls(home="https://example.com"),
        specialties=[],
        modalities=[],
        location="",
        clinic_size=ClinicSize.OTHER
    )
