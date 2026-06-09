import json
import threading
from pathlib import Path

import httpx

TEMPLATES_DIR = Path(__file__).parent / "templates"
STATIC_DIR = Path(__file__).parent / "static"


def start_server(host: str = "127.0.0.1", port: int = 8765):
    from http.server import HTTPServer, SimpleHTTPRequestHandler
    import urllib.parse

    templates = {}
    for f in TEMPLATES_DIR.glob("*.html"):
        templates[f.stem] = f.read_text()
    css_content = (STATIC_DIR / "style.css").read_text()

    submissions = {}

    class BenchHandler(SimpleHTTPRequestHandler):
        def do_GET(self):
            parsed = urllib.parse.urlparse(self.path)
            path = parsed.path

            if path == "/" or path == "":
                self.send_response(200)
                self.send_header("Content-Type", "text/html; charset=utf-8")
                self.end_headers()
                self._render_index()
                return

            if path == "/static/style.css":
                self.send_response(200)
                self.send_header("Content-Type", "text/css; charset=utf-8")
                self.end_headers()
                self.wfile.write(css_content.encode())
                return

            stripped = path.lstrip("/")
            if stripped in templates:
                self.send_response(200)
                self.send_header("Content-Type", "text/html; charset=utf-8")
                self.end_headers()
                self.wfile.write(templates[stripped].encode())
                return

            if path == "/api/scores":
                self.send_response(200)
                self.send_header("Content-Type", "application/json; charset=utf-8")
                self.send_header("Access-Control-Allow-Origin", "*")
                self.end_headers()
                self.wfile.write(json.dumps(submissions).encode())
                return

            self.send_response(404)
            self.end_headers()
            self.wfile.write(b"Not found")

        def do_POST(self):
            parsed = urllib.parse.urlparse(self.path)
            path = parsed.path
            content_length = int(self.headers.get("Content-Length", 0))
            body = self.rfile.read(content_length).decode() if content_length else ""

            if path.startswith("/submit/"):
                task_slug = path.replace("/submit/", "")
                params = urllib.parse.parse_qs(body) if body else {}
                flat = {k: v[0] if len(v) == 1 else v for k, v in params.items()}
                submissions[task_slug] = flat
                self.send_response(200)
                self.send_header("Content-Type", "text/html; charset=utf-8")
                self.send_header("Access-Control-Allow-Origin", "*")
                self.end_headers()
                self.wfile.write(b"<h2>Submitted!</h2><p>Task recorded. <a href='/'>Back to tasks</a></p>")
                return

            self.send_response(405)
            self.end_headers()

        def _render_index(self):
            self.wfile.write(b"<!DOCTYPE html><html><head><meta charset='UTF-8'><title>AgentBench</title>"
                             b"<link rel='stylesheet' href='/static/style.css'></head><body>")
            self.wfile.write(b"<div class='bench-header'><h1>AgentBench</h1>"
                             b"<p>Browser Agent Evaluation Harness. Submit tasks below.</p></div>")
            task_list = [
                ("form", "Form Fill", "Fill and submit a contact form"),
                ("table", "Data Extraction", "Extract data from a table"),
                ("wizard", "Multi-Step Wizard", "Complete a 3-step setup"),
                ("search", "Search & Navigate", "Search and extract results"),
            ]
            for slug, name, desc in task_list:
                self.wfile.write(
                    f"<div class='task-card'><h2><a href='/{slug}'>{name}</a></h2><p>{desc}</p></div>".encode()
                )
            self.wfile.write(b"<p><a href='/api/scores'>View submission log</a></p></body></html>")

    server = HTTPServer((host, port), BenchHandler)
    thread = threading.Thread(target=server.serve_forever, daemon=True)
    thread.start()
    return server, thread


def check_benchmark(base_url: str, task_slug: str) -> dict:
    try:
        r = httpx.get(f"{base_url}/api/scores", timeout=5)
        r.raise_for_status()
        scores = r.json()
        task_data = scores.get(task_slug, {})
        passed = len(task_data) > 0
        return {"passed": passed, "details": str(task_data) if task_data else "No submission found"}
    except Exception as e:
        return {"passed": False, "details": f"Error: {e}"}
