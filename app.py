from http.server import BaseHTTPRequestHandler, HTTPServer

class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        self.send_response(200)
        self.send_header("Content-type", "text/html; charset=utf-8")
        self.end_headers()
        self.wfile.write(b"<h1>Hello from my Docker container!</h1><p> Malak Mohamed - 202440582 </p>")

HTTPServer(("0.0.0.0", 8000), Handler).serve_forever()