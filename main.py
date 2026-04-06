"""Minimal ASGI app for Uvicorn development runs."""

from __future__ import annotations


async def app(scope, receive, send):
    if scope["type"] != "http":
        return

    path = scope.get("path", "/")
    if path == "/":
        body = b"Hello from main.app"
    elif path == "/health":
        body = b"ok"
    else:
        body = b"Not found"

    status = 200 if path in {"/", "/health"} else 404
    headers = [(b"content-type", b"text/plain; charset=utf-8")]

    await send({"type": "http.response.start", "status": status, "headers": headers})
    await send({"type": "http.response.body", "body": body})