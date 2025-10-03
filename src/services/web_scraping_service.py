
import requests
from bs4 import BeautifulSoup
from typing import Optional, Dict
from src.models.entrypoints.clinic_info import create_clinic_info, ClinicInfo
from src.services.llm_service import LLMService
from src.models.enums import Modality


class WebScrapingService:
    def __init__(self, disable_llm: bool = False):
        self.disable_llm = disable_llm
        self.llm_service = None if disable_llm else LLMService()

    def scrape_data(self, urls: list[str]) -> list[ClinicInfo]:
        results = []
        for url in urls:
            scraper = ScrapePageService(url, self.llm_service, self.disable_llm)
            results.append(scraper.scrape_data())
        return results


class ScrapePageService:
    def __init__(self, url: str, llm_service: LLMService, disable_llm: bool = False):
        self.url = url
        self.llm_service = llm_service
        self.disable_llm = disable_llm
        self.soup: BeautifulSoup | None = None

    def scrape_data(self) -> ClinicInfo:
        self.soup = self.fetch_page(self.url)
        return self.extract_info()

    def fetch_page(self, url: str) -> BeautifulSoup:
        try:
            response = requests.get(url)
            response.raise_for_status()
            return BeautifulSoup(response.text, 'html.parser')
        except requests.exceptions.HTTPError as e:
            if response.status_code == 403:
                print(f"Access forbidden (403) for URL: {url}")
                return None
            else:
                raise

    def extract_info(self) -> ClinicInfo:
        clinic: ClinicInfo = create_clinic_info()
        clinic.urls.home = self.url
        clinic_name = self.extract_clinic_name()
        clinic.specialties = self.extract_specialties()
        clinic.location = self.extract_location()
        clinic.modalities = self.extract_modalities()
        clinic.clinic_size = self.extract_clinic_size()
        if clinic_name:
            clinic.name = clinic_name
        else:
            print(f"Could not extract clinic name from {self.url}")
        return clinic

    def extract_clinic_name(self) -> Optional[str]:
        import string
        def remove_punctuation(text: str) -> str:
            return text.translate(str.maketrans('', '', string.punctuation))

        if self.soup is None:
            return None
        # 1. Look for <h1> tag
        h1 = self.soup.find('h1')
        if h1 and h1.get_text(strip=True):
            return remove_punctuation(h1.get_text(strip=True))
        # 2. Fallback: look for <title>
        title = self.soup.find('title')
        if title and title.get_text(strip=True):
            return remove_punctuation(title.get_text(strip=True))
        # 3. Fallback: look for og:site_name or og:title
        meta_site_name = self.soup.find('meta', property='og:site_name')
        if meta_site_name and meta_site_name.get('content'):
            return remove_punctuation(meta_site_name['content'])
        meta_title = self.soup.find('meta', property='og:title')
        if meta_title and meta_title.get('content'):
            return remove_punctuation(meta_title['content'])
        return None
    
    def extract_specialties(self) -> list[str]:
        if self.soup is None:
            return []
        specialties = set()
        # Look for common specialty keywords in text
        keywords = ["specialty", "specialties", "specialities", "services", "care"]
        for tag in self.soup.find_all(['h1', 'h2', 'h3', 'li', 'span', 'div', 'p']):
            text = tag.get_text(separator=" ", strip=True).lower()
            for keyword in keywords:
                if keyword in text:
                    # Try to extract the phrase after the keyword
                    parts = text.split(keyword)
                    if len(parts) > 1:
                        after = parts[1].strip(': .,-')
                        # Split on commas or semicolons for lists
                        for item in after.split(','):
                            val = item.strip().title()
                            # Only add if it's a short, likely specialty string
                            if val and 2 < len(val) < 50 and not val.lower().startswith('and '):
                                specialties.add(val)
        # Fallback: look for meta tags
        meta_specialty = self.soup.find('meta', attrs={'name': 'specialty'})
        if meta_specialty and meta_specialty.get('content'):
            for item in meta_specialty['content'].split(','):
                val = item.strip().title()
                if val and 2 < len(val) < 50:
                    specialties.add(val)
        # Remove duplicates and filter out any long or obviously invalid entries
        clean_specialties = [s for s in specialties if 2 < len(s) < 50]

        if self.disable_llm or not self.llm_service:
            return sorted(clean_specialties)
        return sorted(self.llm_service.get_cleaned_specialties(clean_specialties))

    def extract_location(self) -> str:
        if self.soup is None:
            return "Location not found"
        import re
        candidates = []
        # 1. Look for <address> tag
        address_tag = self.soup.find('address')
        if address_tag:
            addr = address_tag.get_text(separator=" ", strip=True)
            if 5 < len(addr) < 500:
                candidates.append(addr)

        # 2. Look for tags with address and city/state patterns
        address_pattern = re.compile(r'\d{1,5} [\w .,-]+,? [A-Za-z .-]+,? [A-Za-z]{2,}(?: \d{5})?', re.IGNORECASE)
        city_pattern = re.compile(r'([A-Za-z .-]+, [A-Za-z]{2,})')
        for tag in self.soup.find_all(['div', 'span', 'p', 'li']):
            text = tag.get_text(separator=" ", strip=True)
            # Address pattern
            for match in address_pattern.finditer(text):
                found = match.group(0).strip()
                if 5 < len(found) < 500:
                    candidates.append(found)
            # City/state pattern
            for match in city_pattern.finditer(text):
                found = match.group(0).strip()
                if 3 < len(found) < 100:
                    candidates.append(found)

        # 3. Fallback: look for meta tags with address or city
        meta_address = self.soup.find('meta', attrs={'name': 'address'})
        if meta_address and meta_address.get('content'):
            addr = meta_address['content'].strip()
            if 5 < len(addr) < 500:
                candidates.append(addr)
        meta_city = self.soup.find('meta', attrs={'name': 'city'})
        if meta_city and meta_city.get('content'):
            city = meta_city['content'].strip()
            if 3 < len(city) < 100:
                candidates.append(city)

        # Post-process: pick the best candidate
        if candidates:
            def score(addr):
                # Prefer addresses with more commas and numbers, then length
                return (addr.count(',') + sum(c.isdigit() for c in addr), len(addr))
            best = max(candidates, key=score)
            if self.disable_llm or not self.llm_service:
                return best[:500]
            return self.llm_service.get_cleaned_address(best[:500])

        return "Location not found"

    def extract_clinic_size(self):
        from src.models.enums import ClinicSize
        if self.soup is None:
            return ClinicSize.OTHER
        # Map keywords to ClinicSize enums
        keyword_enum_map = [
            ("small clinic", ClinicSize.SMALL),
            ("private practice", ClinicSize.SMALL),
            ("medium clinic", ClinicSize.MEDIUM),
            ("group practice", ClinicSize.MEDIUM),
            ("large clinic", ClinicSize.LARGE),
            ("multi-specialty", ClinicSize.LARGE),
            ("hospital-affiliated", ClinicSize.LARGE),
            ("university", ClinicSize.UNIVERSITY),
            ("children's hospital", ClinicSize.CHILDRENS),
            ("multi-location", ClinicSize.MULTI_LOCATION),
        ]
        for tag in self.soup.find_all(['div', 'span', 'p', 'li']):
            text = tag.get_text(separator=" ", strip=True).lower()
            for keyword, enum_val in keyword_enum_map:
                if keyword in text:
                    # if self.disable_llm or not self.llm_service:
                    return enum_val
                    # return self.llm_service.get_cleaned_clinic_size(enum_val)
        return ClinicSize.OTHER

    def extract_modalities(self) -> list[str]:
        if self.soup is None:
            return []
        
        # Map keywords to Modality enums
        keyword_enum_map = [
            ("in-person", Modality.IN_PERSON),
            ("in person", Modality.IN_PERSON),
            ("onsite", Modality.IN_PERSON),
            ("telehealth", Modality.TELEHEALTH),
            ("home visit", Modality.HOME_VISIT),
            ("group", Modality.GROUP),
            ("virtual", Modality.TELEHEALTH),
            ("online", Modality.TELEHEALTH),
            ("remote", Modality.TELEHEALTH),
            ("phone", Modality.TELEHEALTH),
            ("video", Modality.TELEHEALTH),
        ]
        found = set()
        for tag in self.soup.find_all(['div', 'span', 'p', 'li']):
            text = tag.get_text(separator=" ", strip=True).lower()
            for keyword, enum_val in keyword_enum_map:
                if keyword in text:
                    found.add(enum_val)
        if not found:
            found.add(Modality.OTHER)
        # if self.disable_llm or not self.llm_service:
        return sorted(found, key=lambda x: x.value)

        return self.llm_service.get_cleaned_modalities(sorted(found, key=lambda x: x.value))
