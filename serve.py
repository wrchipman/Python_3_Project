"""Start an app under uvicorn, send a list of requests, print what comes back.

Usage (from a homework folder): python ../serve.py module requests.json
Each request is [method, url] with optional headers and JSON body.
"""

import json
import socket
import subprocess
import sys
import time

import httpx


def free_port() -> int:
    with socket.socket() as sock:
        sock.bind(("127.0.0.1", 0))
        return int(sock.getsockname()[1])


def describe(response: httpx.Response) -> str:
    if response.status_code == 422:
        errors = response.json()["detail"]
        return "; ".join(f"loc={e['loc']} {e['msg']}" for e in errors)
    return response.text


def main() -> None:
    module, request_file = sys.argv[1], sys.argv[2]
    port = free_port()
    server = subprocess.Popen(
        [sys.executable, "-m", "uvicorn", f"{module}:app", "--port", str(port),
         "--app-dir", ".", "--log-level", "critical"],
        stderr=subprocess.DEVNULL,
    )
    try:
        with httpx.Client(base_url=f"http://127.0.0.1:{port}", trust_env=False) as client:
            for _ in range(100):
                try:
                    client.get("/openapi.json")
                    break
                except httpx.TransportError:
                    time.sleep(0.1)
            with open(request_file) as handle:
                requests = json.load(handle)
            for method, url, *rest in requests:
                headers = rest[0] if rest else None
                body = rest[1] if len(rest) > 1 else None
                response = client.request(method, url, headers=headers, json=body)
                extra = f" {headers}" if headers else ""
                extra += f" {json.dumps(body)}" if body is not None else ""
                print(f"{method} {url}{extra}\n    {response.status_code} {describe(response)}")
    finally:
        server.terminate()
        server.wait()


if __name__ == "__main__":
    main()
