"""Minimal ASGI app for Uvicorn development runs."""

from __future__ import annotations


async def app(scope, receive, send):
    if scope["type"] != "http":
        return

    path = scope.get("path", "/")
    method = scope.get("method", "GET").upper()

    if method != "GET":
        body = b"Method not allowed"
        status = 405
    elif path == "/":
        body = b"Hello from main.app"
        status = 200
    elif path == "/health":
        body = b"ok"
        status = 200
    else:
        body = b"Not found"
        status = 404

    headers = [(b"content-type", b"text/plain; charset=utf-8")]

    await send({"type": "http.response.start", "status": status, "headers": headers})
    await send({"type": "http.response.body", "body": body})