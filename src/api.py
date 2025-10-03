from fastapi import FastAPI, Query
from pydantic import HttpUrl
from src.services.web_scraping_service import WebScrapingService
from src.models.entrypoints.clinic_info import ClinicInfo

app = FastAPI()

@app.get("/scrape", response_model=ClinicInfo)
def scrape_clinic_info(url: HttpUrl = Query(..., description="Clinic URL to scrape"), as_json: bool = Query(True, description="Return as JSON")):
    service = WebScrapingService()
    results = service.scrape_data([str(url)])
    if as_json:
        return [result.json() for result in results]
    else:
        return results
