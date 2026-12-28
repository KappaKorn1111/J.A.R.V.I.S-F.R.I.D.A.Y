"""Loopback-only status server for development, never production."""

import json
import logging
from http import HTTPStatus
from http.server import BaseHTTPRequestHandler, HTTPServer
from pathlib import Path
from typing import ClassVar

from jarvis_friday.config import load_settings
from jarvis_friday.status import get_status

LOGGER = logging.getLogger("jarvis_friday")
DIST = Path(__file__).resolve().parents[3] / "frontend" / "dist"
STATIC: dict[str, tuple[str, str]] = {
    "/": ("index.html", "text/html; charset=utf-8"),
    "/frontend/src/main.js": ("frontend/src/main.js", "text/javascript; charset=utf-8"),
    "/packages/contracts/src/status.js": (
        "packages/contracts/src/status.js",
        "text/javascript; charset=utf-8",
    ),
}


class Handler(BaseHTTPRequestHandler):
    server_version = "JarvisFridayDevelopment/0.1"
    sys_version = ""
    static_dir: ClassVar[Path] = DIST

    def do_GET(self) -> None:  # noqa: N802 - standard-library handler method
        if self.path == "/healthz":
            self._respond(HTTPStatus.OK, b'{"status":"ok"}', "application/json; charset=utf-8")
        elif self.path == "/api/status":
            body = json.dumps(get_status(), separators=(",", ":")).encode("utf-8")
            self._respond(HTTPStatus.OK, body, "application/json; charset=utf-8")
        elif self.path in STATIC:
            relative, mime = STATIC[self.path]
            path = self.static_dir / relative
            if not path.is_file() or not path.resolve().is_relative_to(self.static_dir.resolve()):
                self._respond(HTTPStatus.NOT_FOUND, b"Not found", "text/plain; charset=utf-8")
                return
            self._respond(HTTPStatus.OK, path.read_bytes(), mime)
        else:
            self._respond(HTTPStatus.NOT_FOUND, b"Not found", "text/plain; charset=utf-8")

    def do_POST(self) -> None:  # noqa: N802
        self._respond(HTTPStatus.METHOD_NOT_ALLOWED, b"Method not allowed", "text/plain")

    do_PUT = do_POST
    do_PATCH = do_POST
    do_DELETE = do_POST

    def _respond(self, status: HTTPStatus, payload: bytes, mime: str) -> None:
        self.send_response(status)
        self.send_header("Content-Type", mime)
        self.send_header("Content-Length", str(len(payload)))
        self.send_header("Cache-Control", "no-store")
        self.send_header("X-Content-Type-Options", "nosniff")
        self.end_headers()
        self.wfile.write(payload)

    def log_message(self, _format: str, *_args: object) -> None:
        LOGGER.info(json.dumps({"event": "http_request", "status": "completed"}))


def main() -> None:
    settings = load_settings()
    logging.basicConfig(level=logging.INFO, format="%(message)s")
    with HTTPServer((settings.host, settings.port), Handler) as server:
        LOGGER.info(json.dumps({"event": "dev_server_started", "port": server.server_port}))
        server.serve_forever()


if __name__ == "__main__":
    main()
