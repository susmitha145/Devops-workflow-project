from http.server import BaseHTTPRequestHandler, HTTPServer

class MyHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        self.send_response(200)
        self.send_header("Content-type", "text/html")
        self.end_headers()
        self.wfile.write(
            b"""
            <html>
                <head>
                    <title>DevOps Project</title>
                </head>
                <body>
                    <h1>Welcome to My DevOps Project</h1>
                    <p>This application is deployed using an end-to-end CI/CD pipeline.</p>
                    <p>Status: Application is running successfully </p>
                </body>
            </html>
            """
        )

server = HTTPServer(("0.0.0.0", 5000), MyHandler)
print("Server running on port 5000...")
server.serve_forever()