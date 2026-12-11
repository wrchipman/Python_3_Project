# Predictions (a response, then raise_for_status(), then json()):
#   /ok      nothing
#   /missing HTTPStatusError (the HTTPStatusError branch)
#   /moved   HTTPStatusError: redirects are not followed by default, and a 3xx fails the check
#   /down    HTTPStatusError, the same class as /missing and /moved
#   /html    JSONDecodeError, not an httpx exception
#   /other   ReadTimeout, a TimeoutException under TransportError under RequestError
import httpx

from fake_server import client


def classify(client: httpx.Client, path: str) -> str:
    try:
        response = client.get(path)
        response.raise_for_status()
        response.json()
    except Exception as exc:
        return type(exc).__name__
    return "ok"


for path in ("/ok", "/missing", "/moved", "/down", "/html", "/other"):
    print(path, classify(client, path))
