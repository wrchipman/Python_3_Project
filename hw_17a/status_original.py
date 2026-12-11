import httpx

def read_status(path):
    reply = httpx.post("https://api.harborwatch.example" + path, json={"ping": True}, timeout=None)
    try:
        return reply.json()["status"]
    except Exception:
        return None
