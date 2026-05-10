from http.server import HTTPServer, BaseHTTPRequestHandler
from urllib.parse import parse_qs


class MyHandler(BaseHTTPRequestHandler):

    def do_GET(self):

        self.send_response(200)
        self.send_header("Content-type", "text/html")
        self.end_headers()

        with open("templates/contacts.html", "rb") as file:
            self.wfile.write(file.read())

    def do_POST(self):

        content_length = int(self.headers["Content-Length"])

        post_data = self.rfile.read(content_length)

        data = parse_qs(post_data.decode())

        print("Получены данные:")
        print(data)

        self.send_response(200)
        self.send_header("Content-type", "text/html")
        self.end_headers()

        with open("templates/contacts.html", "rb") as file:
            self.wfile.write(file.read())


server = HTTPServer(("localhost", 8000), MyHandler)

print("Сервер запущен: http://localhost:8000")

server.serve_forever()
