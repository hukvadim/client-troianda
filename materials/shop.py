# Запусти python shop.py і відкрий http://127.0.0.1:8012/
from http.server import BaseHTTPRequestHandler, HTTPServer
from pathlib import Path

root = Path(__file__).resolve().parent
pages = {'/': 'form.html', '/archive': 'orders.csv'}

class Shop(BaseHTTPRequestHandler):
    def do_GET(self):
        if self.path not in pages:
            self.send_error(404)
            return
        name = pages[self.path]
        data = (root / name).read_bytes()
        self.send_response(200)
        self.send_header('Content-Type', ('text/html' if name.endswith('.html') else 'text/plain') + '; charset=utf-8')
        self.end_headers()
        self.wfile.write(data)

if __name__ == '__main__':
    HTTPServer(('127.0.0.1', 8012), Shop).serve_forever()
