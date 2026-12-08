"""Minimaler Server ohne Abhängigkeiten. Start: python server.py  -> http://localhost:8000"""
import json, os, sqlite3
from http.server import ThreadingHTTPServer, BaseHTTPRequestHandler
from urllib.parse import urlparse, parse_qs
from db import connect
from search import search, chat_reply

STATIC = os.path.join(os.path.dirname(__file__), "static")

class H(BaseHTTPRequestHandler):
    def _json(self, code, data):
        body = json.dumps(data, ensure_ascii=False).encode()
        self.send_response(code); self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(body))); self.end_headers(); self.wfile.write(body)

    def _file(self, name, ctype):
        with open(os.path.join(STATIC, name), "rb") as f: body = f.read()
        self.send_response(200); self.send_header("Content-Type", ctype)
        self.send_header("Content-Length", str(len(body))); self.end_headers(); self.wfile.write(body)

    def do_GET(self):
        u = urlparse(self.path); q = parse_qs(u.query)
        if u.path == "/":
            return self._file("index.html", "text/html; charset=utf-8")
        if u.path == "/api/search":
            mp = q.get("max", [None])[0]
            return self._json(200, {"results": search(q.get("q", [""])[0], float(mp) if mp else None)})
        if u.path == "/api/chat":
            return self._json(200, chat_reply(q.get("q", [""])[0]))
        if u.path.startswith("/go/"):          # Klick-Tracking, dann Weiterleitung zum Shop
            oid = u.path.split("/")[-1]
            con = connect()
            row = con.execute("SELECT id, url, affiliate_url FROM offers WHERE id=?", (oid,)).fetchone()
            if not row: return self._json(404, {"error": "nicht gefunden"})
            con.execute("INSERT INTO clicks(offer_id, ref) VALUES(?,?)", (row["id"], self.headers.get("Referer")))
            con.commit()
            self.send_response(302); self.send_header("Location", row["affiliate_url"] or row["url"]); self.end_headers()
            return
        self._json(404, {"error": "nicht gefunden"})

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 8000))
    print(f"http://localhost:{port}")
    ThreadingHTTPServer(("", port), H).serve_forever()
