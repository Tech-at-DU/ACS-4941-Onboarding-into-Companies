"""HTTP entry point.

Every request comes in through HoardlyHandler and is matched against ROUTES.
Each handler takes (params, body, headers) and returns (status, payload).
"""
import json
import re
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

from hoardly.handlers import payments, refunds

ROUTES = [
    ("GET", r"^/health$", payments.health),
    ("GET", r"^/payments$", payments.list_payments),
    ("GET", r"^/payments/(?P<payment_id>\d+)$", payments.get_payment),
    ("POST", r"^/payments/(?P<payment_id>\d+)/refunds$", refunds.create_refund),
]


class HoardlyHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        self._dispatch("GET")

    def do_POST(self):
        self._dispatch("POST")

    def _dispatch(self, method):
        path = self.path.split("?", 1)[0]
        for route_method, pattern, handler in ROUTES:
            match = re.match(pattern, path)
            if match and route_method == method:
                body = None
                if method == "POST":
                    try:
                        body = self._read_json()
                    except ValueError:
                        return self._send(400, {"error": "Body must be valid JSON"})
                status, payload = handler(match.groupdict(), body, self.headers)
                return self._send(status, payload)
        self._send(404, {"error": "Not found"})

    def _read_json(self):
        length = int(self.headers.get("Content-Length") or 0)
        raw = self.rfile.read(length) if length else b"{}"
        return json.loads(raw)

    def _send(self, status, payload):
        data = json.dumps(payload).encode()
        self.send_response(status)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(data)))
        self.end_headers()
        self.wfile.write(data)


def serve(port):
    server = ThreadingHTTPServer(("127.0.0.1", port), HoardlyHandler)
    print(f"Hoardly Ledger running at http://localhost:{port}  (Ctrl+C to stop)")
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        pass
