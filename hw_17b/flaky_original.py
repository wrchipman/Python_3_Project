import time
import httpx

def fetch_status(path):
    for attempt in range(5):
        try:
            response = httpx.post("https://api.lighthouse.example" + path, json={"ping": True})
            return response.json()["status"]
        except Exception:
            time.sleep(1)
    return None
