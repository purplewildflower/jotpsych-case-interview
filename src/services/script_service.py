import subprocess
import time
import atexit
from src.models.entrypoints.clinic_info import ClinicInfo
from src.services.web_scraping_service import WebScrapingService

class ScriptService:
    def __init__(self, disable_llm: bool = False):
        self.disable_llm = disable_llm

    def start_ollama_server(self):
        if self.disable_llm:
            return None
        print("Starting Ollama server and pulling 'llama2' model (if needed)...")
        pull_proc = subprocess.Popen(["ollama", "pull", "llama2"], stdout=subprocess.PIPE, stderr=subprocess.PIPE)
        time.sleep(5)
        print("Ollama LLM server is up and running.")
        return pull_proc

    def stop_ollama_server(self, proc):
        if proc and proc.poll() is None:
            proc.terminate()
            try:
                proc.wait(timeout=5)
            except Exception:
                proc.kill()
        if proc:
            print("Ollama LLM server has been stopped.")

    def run(self):
        import os
        import json
        ollama_proc = self.start_ollama_server()
        if ollama_proc:
            atexit.register(self.stop_ollama_server, ollama_proc)
        results: list[ClinicInfo] = []
        try:
            service = WebScrapingService(disable_llm=self.disable_llm)
            while True:
                url = input("Enter a clinic URL: ")
                print("Scraping data...")
                try:
                    new_results = service.scrape_data([url])
                    # If fetch_page returned None, skip adding results
                    if new_results and new_results[0] is not None:
                        results.extend(new_results)
                except Exception as e:
                    print(f"Error scraping {url}: {e}")
                another = input("Do you have another URL? (Y/N): ")
                if not another.strip().lower().replace('.', '').replace('!', '').replace('?', '').startswith('y'):
                    break
            choice = input("Would you like your output as JSON? (Y/N): ")
            output_as_json = choice.strip().lower().replace('.', '').replace('!', '').replace('?', '').startswith('y')
            save = input("Would you like to download the results? (Y/N): ")
            if save.strip().lower().replace('.', '').replace('!', '').replace('?', '').startswith('y'):
                import datetime
                now = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
                if output_as_json:
                    filename = f"clinic_results_{now}.json"
                    with open(filename, "w", encoding="utf-8") as f:
                        json.dump([r.model_dump() if hasattr(r, 'model_dump') else r for r in results], f, indent=2, ensure_ascii=False)
                else:
                    filename = f"clinic_results_{now}.txt"
                    with open(filename, "w", encoding="utf-8") as f:
                        for r in results:
                            f.write(str(r) + "\n\n")
                print(f"Results file created: {os.path.abspath(filename)}")
        finally:
            if ollama_proc:
                self.stop_ollama_server(ollama_proc)