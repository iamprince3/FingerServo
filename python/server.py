from http.server import BaseHTTPRequestHandler, HTTPServer
import serial

PORT = "COM6"
BAUD = 115200

try:
    esp = serial.Serial(PORT, BAUD, timeout=1)
    print(f"ESP connected on {PORT}")
except Exception as e:
    esp = None
    print(f"WARNING: ESP not connected: {e}")

class Handler(BaseHTTPRequestHandler):

    def send_file(self):
        with open("web/index.html", "rb") as f:
            data = f.read()

        self.send_response(200)
        self.send_header("Content-Type", "text/html; charset=utf-8")
        self.send_header("Content-Length", str(len(data)))
        self.end_headers()
        self.wfile.write(data)

    def do_GET(self):
        if self.path == "/":
            self.send_file()
        else:
            self.send_error(404)

    def do_POST(self):
        if self.path.startswith("/servo/"):
            try:
                angle = int(self.path.split("/")[-1])

                if angle not in [0, 30, 45, 60, 90, 180]:
                    raise ValueError

                if esp:
                    esp.write(f"{angle}\n".encode("ascii"))
                    esp.flush()

                print(f"SERVO -> {angle} degrees")

                self.send_response(200)
                self.send_header("Content-Type", "application/json")
                self.end_headers()
                self.wfile.write(b'{"ok":true}')

            except Exception as e:
                print("ERROR:", e)
                self.send_error(400)

        else:
            self.send_error(404)

print("================================")
print(" FingerServo Web Server")
print("================================")
print("Open: http://127.0.0.1:5500")
print("ESP port:", PORT)

HTTPServer(("127.0.0.1", 5500), Handler).serve_forever()
