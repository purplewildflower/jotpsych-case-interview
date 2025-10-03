import sys
from src.services.script_service import ScriptService

def main():
    disable_llm = "--disable-llm" in sys.argv
    service = ScriptService(disable_llm=disable_llm)
    service.run()

if __name__ == "__main__":
    main()
