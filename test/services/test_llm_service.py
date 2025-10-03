import pytest
from src.services.llm_service import LLMService

class TestLLMService:
	def test_basic_response(self):
		service = LLMService()
		result = service.get_cleaned_specialties(["anxiety and depression", "Specializing in cognitive behavioral therapy",
			"Offering medication management for ADHD", "Cool people", "Holistic medicine",
			"HMO PPO plans"])
		assert isinstance(result, list)
		assert len(result) > 0
		assert all(isinstance(item, str) for item in result)
		print(f"LLMService returned: {result}")
		assert "anxiety" in result
