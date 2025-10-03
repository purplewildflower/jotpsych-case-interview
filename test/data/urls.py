
from src.models.enums import Modality, ClinicSize

clinic_infos = [
    # PCP
    {
        "clinic_info": {
            "name": "MedStar Health Primary Care at Lafayette Centre",
            "urls": {"home": "https://www.medstarhealth.org/locations/primary-care-lafayette-centre"},
            "specialties": ["PCP"],
            "modalities": [Modality.IN_PERSON, Modality.TELEHEALTH],
            "location": "Washington, DC",
            "clinic_size": ClinicSize.LARGE
        }
    },
    {
        "clinic_info": {
            "name": "GW Medical Faculty Associates Primary Care",
            "urls": {"home": "https://gwdocs.com/specialties/primary-care"},
            "specialties": ["PCP"],
            "modalities": [Modality.IN_PERSON, Modality.TELEHEALTH],
            "location": "Washington, DC",
            "clinic_size": ClinicSize.LARGE
        }
    },
    # Podiatry
    {
        "clinic_info": {
            "name": "District Podiatry",
            "urls": {"home": "https://www.districtpodiatry.com/"},
            "specialties": ["Podiatry"],
            "modalities": [Modality.IN_PERSON],
            "location": "Washington, DC",
            "clinic_size": ClinicSize.SMALL
        }
    },
    {
        "clinic_info": {
            "name": "Foot and Ankle Specialists of the Mid-Atlantic",
            "urls": {"home": "https://www.footandankle-usa.com/locations/washington-dc/"},
            "specialties": ["Podiatry"],
            "modalities": [Modality.IN_PERSON],
            "location": "Washington, DC",
            "clinic_size": ClinicSize.MEDIUM
        }
    },
    {
        "clinic_info": {
            "name": "Capital Podiatry Associates",
            "urls": {"home": "https://www.capitalfeet.com/"},
            "specialties": ["Podiatry"],
            "modalities": [Modality.IN_PERSON],
            "location": "Washington, DC",
            "clinic_size": ClinicSize.SMALL
        }
    },
    # Orthopedics
    {
        "clinic_info": {
            "name": "OrthoBethesda",
            "urls": {"home": "https://www.orthobethesda.com/"},
            "specialties": ["Orthopedics"],
            "modalities": [Modality.IN_PERSON, Modality.TELEHEALTH],
            "location": "Bethesda, MD",
            "clinic_size": ClinicSize.LARGE
        }
    },
    {
        "clinic_info": {
            "name": "MedStar Orthopaedic Institute",
            "urls": {"home": "https://www.medstarhealth.org/locations/orthopaedic-institute"},
            "specialties": ["Orthopedics"],
            "modalities": [Modality.IN_PERSON, Modality.TELEHEALTH],
            "location": "Washington, DC",
            "clinic_size": ClinicSize.LARGE
        }
    },
    {
        "clinic_info": {
            "name": "Washington Orthopaedics & Sports Medicine",
            "urls": {"home": "https://www.wosm.com/"},
            "specialties": ["Orthopedics", "Sports Medicine"],
            "modalities": [Modality.IN_PERSON, Modality.TELEHEALTH],
            "location": "Washington, DC",
            "clinic_size": ClinicSize.LARGE
        }
    },
    # Sports Medicine
    {
        "clinic_info": {
            "name": "MedStar Health Sports Medicine",
            "urls": {"home": "https://www.medstarhealth.org/services/sports-medicine"},
            "specialties": ["Sports Medicine"],
            "modalities": [Modality.IN_PERSON, Modality.TELEHEALTH],
            "location": "Washington, DC",
            "clinic_size": ClinicSize.LARGE
        }
    },
    {
        "clinic_info": {
            "name": "Children’s National Sports Medicine",
            "urls": {"home": "https://childrensnational.org/departments/sports-medicine"},
            "specialties": ["Sports Medicine"],
            "modalities": [Modality.IN_PERSON, Modality.TELEHEALTH],
            "location": "Washington, DC",
            "clinic_size": ClinicSize.CHILDRENS
        }
    },
    # Ophthalmology
    {
        "clinic_info": {
            "name": "Washington Eye Physicians & Surgeons",
            "urls": {"home": "https://www.washingtoneye.com/"},
            "specialties": ["Ophthalmology"],
            "modalities": [Modality.IN_PERSON, Modality.TELEHEALTH],
            "location": "Chevy Chase, MD",
            "clinic_size": ClinicSize.LARGE
        }
    },
    {
        "clinic_info": {
            "name": "Eye Doctors of Washington",
            "urls": {"home": "https://www.edow.com/"},
            "specialties": ["Ophthalmology"],
            "modalities": [Modality.IN_PERSON, Modality.TELEHEALTH],
            "location": "Washington, DC",
            "clinic_size": ClinicSize.MULTI_LOCATION
        }
    },
    {
        "clinic_info": {
            "name": "The Retina Group of Washington",
            "urls": {"home": "https://www.retinagroup.org/"},
            "specialties": ["Ophthalmology"],
            "modalities": [Modality.IN_PERSON, Modality.TELEHEALTH],
            "location": "Washington, DC",
            "clinic_size": ClinicSize.MULTI_LOCATION
        }
    },
    # Gastroenterology
    {
        "clinic_info": {
            "name": "Capital Digestive Care",
            "urls": {"home": "https://www.capitaldigestivecare.com/"},
            "specialties": ["Gastroenterology"],
            "modalities": [Modality.IN_PERSON, Modality.TELEHEALTH],
            "location": "Washington, DC",
            "clinic_size": ClinicSize.MULTI_LOCATION
        }
    },
    {
        "clinic_info": {
            "name": "GW Medical Faculty Associates Gastroenterology",
            "urls": {"home": "https://gwdocs.com/specialties/gastroenterology"},
            "specialties": ["Gastroenterology"],
            "modalities": [Modality.IN_PERSON, Modality.TELEHEALTH],
            "location": "Washington, DC",
            "clinic_size": ClinicSize.LARGE
        }
    },
    {
        "clinic_info": {
            "name": "MedStar Health Gastroenterology",
            "urls": {"home": "https://www.medstarhealth.org/services/gastroenterology"},
            "specialties": ["Gastroenterology"],
            "modalities": [Modality.IN_PERSON, Modality.TELEHEALTH],
            "location": "Washington, DC",
            "clinic_size": ClinicSize.LARGE
        }
    }
]