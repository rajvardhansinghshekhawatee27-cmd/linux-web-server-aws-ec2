from http.server import BaseHTTPRequestHandler, HTTPServer

class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        self.send_response(200)
        self.send_header("Content-type", "text/html")
        self.end_headers()
        self.wfile.write(b"<h1>DevOps Application Running</h1>")

server = HTTPServer(("127.0.0.1", 8080), Handler)
print("Application running on port 8080")
server.serve_forever()
