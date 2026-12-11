from fastapi.testclient import TestClient

from benches import app

client = TestClient(app)
try:
    print(5, client.get("/benches/1").status_code)
except Exception as exc:
    print(5, type(exc).__name__, exc)

with TestClient(app) as client:
    response = client.get("/benches/1")
    print(6, response.status_code, response.json())
