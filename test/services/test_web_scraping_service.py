import pytest

from src.services.web_scraping_service import WebScrapingService
from test.data.urls import clinic_infos

class TestWebScrapingService:
    
    @pytest.fixture
    def web_scraping_service(self):
        return WebScrapingService()

    def test_scrape_data(self, web_scraping_service: WebScrapingService):
        # Call the scrape_data method
        test_clinic = clinic_infos[0]["clinic_info"]
        url = test_clinic["urls"]["home"]
        expected_name = test_clinic["name"]
        results = web_scraping_service.scrape_data([url])
        result = results[0]

        # Assert that the result's name matches the expected name
        assert result.name == expected_name
        # Assert that the home url is set correctly
        assert str(result.urls.home) == url
        print(f"found specialities: {result.specialties}")
        assert len(result.specialties) < 0

    # def test_scrape_data_test_urls(self, web_scraping_service: WebScrapingService):
    #     # Mock the requests.get method to return a predefined HTML content
    #     mock_html_content = "<html><body><h1>Test Title</h1><p>Test paragraph.</p></body></html>"
    #     mock_response = mocker.Mock()
    #     mock_response.status_code = 200
    #     mock_response.text = mock_html_content
    #     mocker.patch("requests.get", return_value=mock_response)

    #     # Call the scrape_data method
    #     url = "http://example.com"
    #     result = web_scraping_service.scrape_data(url)

    #     # Assert that the result contains the expected data
    #     assert result == {
    #         "title": "Test Title",
    #         "paragraph": "Test paragraph."
    #     }