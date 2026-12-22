from functools import partial
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent


class GameHandler(SimpleHTTPRequestHandler):
    def do_GET(self):
        if self.path in ("", "/"):
            self.path = "/mario.html"
        return super().do_GET()

    def end_headers(self):
        self.send_header("Cache-Control", "no-store")
        super().end_headers()


if __name__ == "__main__":
    handler = partial(GameHandler, directory=str(BASE_DIR))
    server = ThreadingHTTPServer(("0.0.0.0", 8080), handler)
    print("Sirviendo en http://0.0.0.0:8000")
    server.serve_forever()