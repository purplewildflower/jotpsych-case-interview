import uvicorn
import webbrowser
import threading
import time


def open_browser(url: str):
    # Wait a moment for the server to start
    time.sleep(1)
    webbrowser.open(url)

if __name__ == "__main__":
    url = "http://127.0.0.1:8000/docs"
    threading.Thread(target=open_browser, args=(url,), daemon=True).start()
    uvicorn.run("src.api:app", host="127.0.0.1", port=8000, reload=False)
