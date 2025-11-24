from http.server import BaseHTTPRequestHandler, HTTPServer

class MultipartLogger(BaseHTTPRequestHandler):
    def do_POST(self):
        content_length = int(self.headers.get('Content-Length', 0))
        raw_data = self.rfile.read(content_length)

        with open("mcr30_full_request.txt", "ab") as f:
            f.write(raw_data + b"\n\n")

        print("✅ Multipart POST received. Length:", content_length)
        self.send_response(200)
        self.end_headers()

server = HTTPServer(('0.0.0.0', 8080), MultipartLogger)
print("🚀 Listening for full multipart requests...")
server.serve_forever()
