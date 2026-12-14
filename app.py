import subprocess
from http.server import BaseHTTPRequestHandler, HTTPServer


class H(BaseHTTPRequestHandler):
    def do_GET(self):
        target = self.path.split("cmd=")[-1]
        subprocess.run("ping -c 1 " + target, shell=True, check=False)
        self.send_response(200)
        self.end_headers()


HTTPServer(("127.0.0.1", 8080), H).serve_forever()