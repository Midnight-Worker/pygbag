import mimetypes
from http.server import ThreadingHTTPServer, SimpleHTTPRequestHandler


mimetypes.add_type("text/javascript", ".js")
mimetypes.add_type("text/javascript", ".mjs")
mimetypes.add_type("application/wasm", ".wasm")
mimetypes.add_type("application/zip", ".whl")
mimetypes.add_type("application/octet-stream", ".apk")


address = "0.0.0.0"
port = 8000

server = ThreadingHTTPServer(
    (address, port),
    SimpleHTTPRequestHandler,
)

print(f"Server läuft auf Port {port}")
server.serve_forever()
