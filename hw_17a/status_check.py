"""The corrected status reader.

Problems in the original: POST for a read; timeout=None, so it can hang forever;
no client, so no connection reuse and nothing to inject in a test; no status check,
so an error body is trusted; except Exception returning None hides every failure.

Except order: TimeoutException comes before RequestError because it is a subclass of
it, and the broader clause would otherwise swallow it.
"""

import httpx

TIMEOUT = 5.0


def read_status(client: httpx.Client, path: str) -> str:
    response = client.get(path, timeout=TIMEOUT)
    response.raise_for_status()
    try:
        data = response.json()
    except ValueError as exc:
        raise ValueError("reply is not JSON") from exc
    if not isinstance(data, dict) or not isinstance(data.get("status"), str):
        raise ValueError("reply has no status text")
    return str(data["status"])


def report(client: httpx.Client, path: str) -> str:
    try:
        return f"ok: {read_status(client, path)}"
    except httpx.HTTPStatusError as exc:
        return f"status {exc.response.status_code}"
    except httpx.TimeoutException:
        return "timeout"
    except httpx.RequestError:
        return "no response"
    except ValueError:
        return "bad reply"


def server(request: httpx.Request) -> httpx.Response:
    path = request.url.path
    if path == "/good":
        return httpx.Response(200, json={"status": "calm"})
    if path == "/missing":
        return httpx.Response(404)
    if path == "/slow":
        raise httpx.ReadTimeout("slow", request=request)
    if path == "/down":
        raise httpx.ConnectError("refused", request=request)
    return httpx.Response(200, text="<html>maintenance</html>")


if __name__ == "__main__":
    with httpx.Client(
        transport=httpx.MockTransport(server), base_url="https://api.harborwatch.example"
    ) as client:
        for path in ("/good", "/missing", "/slow", "/down", "/html"):
            print(path, "->", report(client, path))
