"""Loopback-only application server; no third-party dependencies."""
import json
from datetime import date
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from finance import ROOT, examples, cents, summarize, explain
from model import Classifier
MODEL = Classifier(examples("train.csv"))
CATEGORIES = set(MODEL.docs) | {"Other"}

class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        if self.path != "/":
            self.send_error(404)
            return
        body = (ROOT / "app.html").read_bytes()
        self.send_response(200)
        self.send_header("Content-Type", "text/html; charset=utf-8")
        self.end_headers()
        self.wfile.write(body)

    def do_POST(self):
        try:
            length = int(self.headers.get("Content-Length", 0))
            if not 0 < length <= 1000000:
                raise ValueError("Invalid request size")
            data = json.loads(self.rfile.read(length))
            if self.path == "/predict":
                result = MODEL.predict(str(data["description"])[:200])
            elif self.path == "/analyze":
                rows = []
                for r in data["rows"]:
                    if r["type"] not in ("Income", "Expense") or r["category"] not in CATEGORIES:
                        raise ValueError("Invalid category or type")
                    date.fromisoformat(r["date"])
                    rows.append({**r, "cents": cents(r["amount"])})
                result = summarize(rows)
                result["answer"] = explain(result, str(data.get("question", "")))
            else:
                self.send_error(404)
                return
            self.respond(200,result)
        except (ValueError, KeyError, TypeError, AttributeError):
            self.respond(400, {"error":"Invalid transaction data or request"})
    def respond(self,status,data):
        body=json.dumps(data).encode()
        self.send_response(status)
        self.send_header("Content-Type","application/json")
        self.end_headers()
        self.wfile.write(body)

if __name__ == "__main__":
    print("Open http://127.0.0.1:8000")
    ThreadingHTTPServer(("127.0.0.1",8000),Handler).serve_forever()
