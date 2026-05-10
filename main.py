from http.server import HTTPServer, BaseHTTPRequestHandler
from urllib.parse import parse_qs
from datetime import datetime


class MyHandler(BaseHTTPRequestHandler):

    def do_GET(self):

        try:

            if self.path == "/":

                self.send_response(200)
                self.send_header("Content-type", "text/html")
                self.end_headers()

                with open("templates/contacts.html", "rb") as file:
                    self.wfile.write(file.read())

            elif self.path == "/about":

                self.send_response(200)
                self.send_header("Content-type", "text/html")
                self.end_headers()

                with open("templates/about.html", "rb") as file:
                    self.wfile.write(file.read())

            else:

                self.send_response(404)
                self.send_header("Content-type", "text/html")
                self.end_headers()

                with open("templates/404.html", "rb") as file:
                    self.wfile.write(file.read())

        except Exception:

            self.send_response(500)
            self.send_header("Content-type", "text/html")
            self.end_headers()

            with open("templates/500.html", "rb") as file:
                self.wfile.write(file.read())

    def do_POST(self):

        try:

            content_length = int(self.headers["Content-Length"])

            post_data = self.rfile.read(content_length)

            data = parse_qs(post_data.decode())

            print("Получены данные:")
            print(datetime.now())
            print(data)

            self.send_response(200)
            self.send_header("Content-type", "text/html")
            self.end_headers()

            with open("templates/contacts.html", "r", encoding="utf-8") as file:

                html = file.read()

                alert = """
                <div class="alert alert-success" role="alert">
                    Сообщение успешно отправлено!
                </div>
                """

                html = html.replace(
                    '<h2 class="mb-4">Контакты</h2>',
                    alert + '<h2 class="mb-4">Контакты</h2>'
                )

                self.wfile.write(html.encode("utf-8"))

        except Exception:

            self.send_response(500)
            self.send_header("Content-type", "text/html")
            self.end_headers()

            with open("templates/500.html", "rb") as file:
                self.wfile.write(file.read())


server = HTTPServer(("localhost", 8000), MyHandler)

print("Сервер запущен: http://localhost:8000")

server.serve_forever()
