"""Read the example SSH settings and test a temporary loopback HTTP service."""
import json
import subprocess
import threading
from http.client import HTTPConnection
from http.server import BaseHTTPRequestHandler, HTTPServer
from pathlib import Path


def settings():
    config = Path(__file__).with_name("ssh_config.example")
    lines = subprocess.check_output(
        ["ssh", "-G", "-F", str(config), "parcel-lab"], text=True
    ).splitlines()
    return dict(line.split(" ", 1) for line in lines if " " in line)


class Demo(BaseHTTPRequestHandler):
    def do_GET(self):
        healthy = self.path == "/health"
        body = json.dumps({"ready": healthy}).encode()
        self.send_response(200 if healthy else 404)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)


def probe(path):
    # Ask the OS for an unused port. No external address or proxy is involved.
    with HTTPServer(("127.0.0.1", 0), Demo) as server:
        server.timeout = 3
        thread = threading.Thread(target=server.handle_request)
        thread.start()
        connection = HTTPConnection(*server.server_address, timeout=3)
        try:
            connection.request("GET", path)
            response = connection.getresponse()
            return response.status, json.loads(response.read())
        finally:
            connection.close()
            thread.join()


if __name__ == "__main__":
    config = settings()
    for key in ("hostname", "port", "localforward", "stricthostkeychecking"):
        print(key, config[key])
    for route in ("/health", "/wrong"):
        print(route, probe(route))
