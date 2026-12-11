# Local stand-in for the Apps Script team-riders API (google-apps-script/Code.gs), for testing team.html.
# Run: python3 tools/team-mock-server.py 8791   then in the page's console on localhost:
#   localStorage.ggTeamEndpoint = "http://localhost:8791/exec"
# Coordinator key for every team here is "testkey".
import json
import sys
import time
import uuid
from http.server import BaseHTTPRequestHandler, HTTPServer
from urllib.parse import parse_qs, urlparse

ROWS = {}  # team -> list of dicts
KEY = "testkey"


class H(BaseHTTPRequestHandler):
    def _send(self, obj):
        body = json.dumps(obj).encode()
        self.send_response(200)
        self.send_header("Content-Type", "application/json")
        self.send_header("Access-Control-Allow-Origin", "*")
        self.end_headers()
        self.wfile.write(body)

    def do_GET(self):
        q = {k: v[0] for k, v in parse_qs(urlparse(self.path).query).items()}
        if q.get("team") and q.get("list"):
            if q["list"] != KEY:
                return self._send({"ok": False, "error": "key"})
            rows = [r for r in ROWS.get(q["team"], []) if not r.get("removed")]
            return self._send({"ok": True, "team": q["team"], "entries": rows})
        self._send({"ok": True, "service": "mock"})

    def do_POST(self):
        data = json.loads(self.rfile.read(int(self.headers.get("Content-Length", 0))) or b"{}")
        if data.get("botcheck") or int(data.get("_elapsed") or 0) < 2500:
            return self._send({"success": True})
        team = data.get("team", "")
        if data.get("action") == "remove":
            if data.get("key") != KEY:
                return self._send({"success": False, "message": "key"})
            for r in ROWS.get(team, []):
                if r["id"] == data.get("id"):
                    r["removed"] = True
            return self._send({"success": True})
        if not data.get("name") or not data.get("size"):
            return self._send({"success": False, "message": "missing name or size"})
        ROWS.setdefault(team, []).append({
            "date": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()), "id": uuid.uuid4().hex[:8],
            "name": data["name"], "role": data.get("role", ""), "design": data.get("design", ""),
            "size": data["size"], "note": data.get("note", ""), "by": "Coordinator" if data.get("key") == KEY else "Rider",
        })
        print("added", ROWS[team][-1], flush=True)
        self._send({"success": True})

    def do_OPTIONS(self):
        self.send_response(204)
        self.send_header("Access-Control-Allow-Origin", "*")
        self.send_header("Access-Control-Allow-Headers", "*")
        self.end_headers()


HTTPServer(("127.0.0.1", int(sys.argv[1]) if len(sys.argv) > 1 else 8791), H).serve_forever()
