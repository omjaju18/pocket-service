"""A tiny HTTP service with no third-party dependencies."""

from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
import json
import os
from urllib.parse import parse_qs, urlsplit


class Handler(BaseHTTPRequestHandler):
    server_version = "PocketService/1.0"

    def _json(self, status, payload):
        body = json.dumps(payload).encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.send_header("Cache-Control", "no-store")
        self.end_headers()
        self.wfile.write(body)

    def do_GET(self):
        request = urlsplit(self.path)
        if request.path == "/healthz":
            self._json(200, {"status": "ok"})
            return
        if request.path == "/api/greet":
            name = parse_qs(request.query).get("name", ["stranger"])[0].strip()
            if not name or len(name) > 80:
                self._json(400, {"error": "name must be 1 to 80 characters"})
                return
            self._json(200, {"message": f"Hello, {name}!"})
            return
        self._json(404, {"error": "not found"})

    def log_message(self, fmt, *args):
        # Keep logs useful in a container without exposing request query values.
        print(f"{self.address_string()} - {fmt % args}", flush=True)


if __name__ == "__main__":
    port = int(os.environ.get("PORT", "8080"))
    server = ThreadingHTTPServer(("0.0.0.0", port), Handler)
    print(f"Listening on 0.0.0.0:{port}", flush=True)
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        pass
    finally:
        server.server_close()
