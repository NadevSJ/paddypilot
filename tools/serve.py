"""Our own small web server. It shows the folder web/ on this computer only.

Start:  uv run python tools/serve.py
Stop:   Ctrl + C
"""

from functools import partial
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer

PORT = 5500


class Fresh(SimpleHTTPRequestHandler):
    def end_headers(self):
        # Never keep an old copy: after F5 you always see the newest file.
        self.send_header("Cache-Control", "no-store")
        super().end_headers()

    def guess_type(self, path):
        # Some Windows computers call .js files plain text. Then the browser refuses to run them.
        return "text/javascript" if path.endswith(".js") else super().guess_type(path)


if __name__ == "__main__":
    server = ThreadingHTTPServer(("127.0.0.1", PORT), partial(Fresh, directory="web"))
    print(f"PaddyPilot is open at http://localhost:{PORT}")
    print("Stop with Ctrl + C")
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("Stopped.")
