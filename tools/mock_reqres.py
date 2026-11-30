"""Local stand-in for reqres.in so the framework can be verified offline / when the daily quota is gone.

Run:  python tools/mock_reqres.py          (listens on http://127.0.0.1:8099)
Use:  set REQRES_BASE_URL=http://127.0.0.1:8099   then run_tests.py / robot as usual.
"""
import json
import random
from datetime import datetime, timezone
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from urllib.parse import parse_qs, urlparse

NAMES = [("George", "Bluth"), ("Janet", "Weaver"), ("Emma", "Wong"), ("Eve", "Holt"), ("Charles", "Morris"),
         ("Tracey", "Ramos"), ("Michael", "Lawson"), ("Lindsay", "Ferguson"), ("Tobias", "Funke"),
         ("Byron", "Fields"), ("George", "Edwards"), ("Rachel", "Howell")]
USERS = [{"id": i + 1, "email": f"{f.lower()}.{l.lower()}@reqres.in", "first_name": f, "last_name": l,
          "avatar": f"https://reqres.in/img/faces/{i + 1}-image.jpg"} for i, (f, l) in enumerate(NAMES)]
PER_PAGE = 6


class Handler(BaseHTTPRequestHandler):
    def _send(self, code, body):
        data = json.dumps(body).encode()
        self.send_response(code)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(data)))
        self.end_headers()
        self.wfile.write(data)

    def do_GET(self):
        url = urlparse(self.path)
        if url.path != "/api/users":
            return self._send(404, {})
        page = int(parse_qs(url.query).get("page", ["1"])[0])
        start = (page - 1) * PER_PAGE
        self._send(200, {"page": page, "per_page": PER_PAGE, "total": len(USERS),
                         "total_pages": len(USERS) // PER_PAGE, "data": USERS[start:start + PER_PAGE]})

    def do_POST(self):
        length = int(self.headers.get("Content-Length", 0))
        payload = json.loads(self.rfile.read(length) or b"{}")
        payload.update(id=str(random.randint(100, 999)),
                       createdAt=datetime.now(timezone.utc).isoformat())
        self._send(201, payload)

    def log_message(self, *args):
        pass


if __name__ == "__main__":
    print("Mock reqres.in on http://127.0.0.1:8099")
    ThreadingHTTPServer(("127.0.0.1", 8099), Handler).serve_forever()
