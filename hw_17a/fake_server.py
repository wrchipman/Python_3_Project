import httpx

def server(request: httpx.Request) -> httpx.Response:
    path = request.url.path
    if path == "/ok":
        return httpx.Response(200, json={"n": 1})
    if path == "/missing":
        return httpx.Response(404)
    if path == "/moved":
        return httpx.Response(301, headers={"Location": "/ok"})
    if path == "/down":
        return httpx.Response(503)
    if path == "/html":
        return httpx.Response(200, text="<html>maintenance</html>")
    raise httpx.ReadTimeout("slow", request=request)

client = httpx.Client(transport=httpx.MockTransport(server), base_url="https://demo.example")
