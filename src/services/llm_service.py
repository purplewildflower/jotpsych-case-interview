import ast
import re
import ollama

class LLMService:
    def __init__(self, model: str = "llama2"):
        self.model = model

    def get_cleaned_specialties(self, specialties: list[str], attempts: int=0) -> list[str]:
        prompt = (
            f"""I want you to act as a data cleaner for medical specialties.
            Take this list of information and get medical specialties,
            including any medical conditions or treatments or types of medicine.
            \nInput: {', '.join(specialties)}\n

            Please return a list of strings, a list of specialties only, nothing else.

            For example, given this list:
            ["anxiety and depression", "Specializing in cognitive behavioral therapy",
            "Offering medication management for ADHD", "Cool people", "Holistic medicine",
            "HMO PPO plans"]

            you might return:
            ["anxiety", "depression", "cognitive behavioral therapy", "ADHD", "Holistic medicine", "medication management"]

            Make sure to ONLY!! return a list of strings, NOTHING ELSE!
            """
        )
        response = ollama.generate(model=self.model, prompt=prompt)
        text = str(response['response'].strip())
        # Extract the first list found in the response, robust to whitespace and newlines
        try:
            match = re.search(r'\[\s*([\'\"].*?[\'\"]\s*,?\s*)+\]', text, re.DOTALL)
            if not match:
                # fallback: try to find any list-like structure
                match = re.search(r'\[.*\]', text, re.DOTALL)
            if match:
                result = ast.literal_eval(match.group(0))
                # Ensure it's a list of strings only
                if isinstance(result, list):
                    return [str(x).strip() for x in result if isinstance(x, str) and x.strip()]
        except Exception as e:
            print(f"Error parsing LLM list during specialty extraction: {e}")
            if attempts < 2:
                print("Retrying LLM call...")
                return self.get_cleaned_specialties(specialties, attempts + 1)
        # Fallback: try to extract quoted strings as a last resort
        items = re.findall(r'"(.*?)"|\'(.*?)\'', text)
        flat = [i[0] or i[1] for i in items if (i[0] or i[1])]
        if flat:
            return [s.strip() for s in flat if s.strip()]
        return []
    
    def get_cleaned_address(self, address: str) -> str:
        prompt = (
            f"""I want you to act as a data cleaner for location data.
            Take this data and return a cleaned address version of it.
            \nInput: {address}\n

            Please return a single string, the cleaned address only, nothing else.

            For example, given this address:
            "123 Main St, Springfield, IL 62701 Change your location 732-292-1012 address directions"

            you should return:
            "123 Main St, Springfield, IL 62701"

            Make sure to ONLY!! return the address, NOTHING ELSE! JUST Return this "123 Main St, Springfield, IL 62701"
            """
        )
        response = ollama.generate(model=self.model, prompt=prompt)
        text = str(response['response'].strip())
        # Extract the cleaned address from the response
        if text:
            return text
        return "Location not found"

    def get_cleaned_clinic_size(self, size_enum):
        # Accept and return ClinicSize enum
        return size_enum

    def get_cleaned_modalities(self, modalities):
        # Accept and return list of Modality enums
        return modalities
