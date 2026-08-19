from http.server import BaseHTTPRequestHandler, HTTPServer

hostName = "localhost"
serverPort = 8080


class MyServer(BaseHTTPRequestHandler):
    """Обработчик входящих запросов от клиентов."""

    def do_GET(self) -> None:
        """Обработка входящих GET-запросов."""
        self.send_response(200)
        self.send_header("Content-type", "text/html")
        self.end_headers()

        with open("templates/contacts.html", "rb") as file:
            self.wfile.write(file.read())

    def do_POST(self) -> None:
        """Метод для обработки входящих POST-запросов."""
        content_length = int(self.headers["Content-Length"])
        post_data = self.rfile.read(content_length)

        print(post_data.decode("utf-8"))

        self.send_response(200)
        self.send_header("Content-type", "text/html")
        self.end_headers()
        self.wfile.write(b"POST request received")


if __name__ == "__main__":
    webServer = HTTPServer((hostName, serverPort), MyServer)
    print("Server started http://%s:%s" % (hostName, serverPort))

    try:
        webServer.serve_forever()
    except KeyboardInterrupt:
        pass

    webServer.server_close()
    print("Server stopped.")
