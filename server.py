import argparse
import re
from html import escape
from http import HTTPStatus
from http.server import BaseHTTPRequestHandler, HTTPServer
from pathlib import Path


class HomePageHandler(BaseHTTPRequestHandler):
    page = b""

    def do_GET(self):
        self.serve_page(include_body=True)

    def do_HEAD(self):
        self.serve_page(include_body=False)

    def serve_page(self, include_body):
        path = self.path.split("?", 1)[0]
        if path not in ("/", "/index.html"):
            self.send_error(HTTPStatus.NOT_FOUND)
            return

        self.send_response(HTTPStatus.OK)
        self.send_header("Content-Type", "text/html; charset=utf-8")
        self.send_header("Content-Length", str(len(self.page)))
        self.end_headers()

        if include_body:
            self.wfile.write(self.page)


def main():
    parser = argparse.ArgumentParser(description="Serve the TCP/IP protocol suite page.")
    parser.add_argument("--name", default="Student name")
    parser.add_argument("--register-number", default="Register number")
    parser.add_argument("--port", type=int, default=8000)
    args = parser.parse_args()

    template = Path(__file__).with_name("index.html").read_text(encoding="utf-8")
    student_details = {
        "{{STUDENT_NAME}}": escape(args.name),
        "{{REGISTER_NUMBER}}": escape(args.register_number),
    }
    page = re.sub(
        r"\{\{(?:STUDENT_NAME|REGISTER_NUMBER)\}\}",
        lambda match: student_details[match.group()],
        template,
    )
    HomePageHandler.page = page.encode("utf-8")

    with HTTPServer(("127.0.0.1", args.port), HomePageHandler) as server:
        print(f"Serving http://127.0.0.1:{server.server_port}/", flush=True)
        try:
            server.serve_forever()
        except KeyboardInterrupt:
            pass


if __name__ == "__main__":
    main()
