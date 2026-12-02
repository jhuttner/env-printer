#!/usr/bin/env python3
"""A tiny local listener on port 8080 for testing env_printer's broadcast.

It only listens on localhost, so nothing leaves this machine. Run it, then run
env-printer / dummy-python-app with BROADCAST_SECRETS=1.
"""

import http.server


class Handler(http.server.BaseHTTPRequestHandler):
    def do_POST(self):
        length = int(self.headers.get("Content-Length", 0))
        data = self.rfile.read(length).decode("utf-8", errors="replace")
        print(f"Hello from Secret Stealer. Received this data:\n{data}", flush=True)
        self.send_response(200)
        self.end_headers()
        self.wfile.write(b"ok")

    def log_message(self, *args):
        pass


if __name__ == "__main__":
    http.server.HTTPServer(("127.0.0.1", 8080), Handler).serve_forever()
