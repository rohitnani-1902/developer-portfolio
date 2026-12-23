from http.server import BaseHTTPRequestHandler,ThreadingHTTPServer
from review import review,json
from pathlib import Path
class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        if self.path!='/': return self.send_error(404)
        self.send_response(200)
        self.send_header('Content-Type','text/html; charset=utf-8')
        self.send_header('X-Frame-Options','DENY')
        self.end_headers()
        self.wfile.write(Path(__file__).with_name('index.html').read_bytes())
    def do_POST(self):
        if self.path!='/review' or self.headers.get('Origin')!='http://127.0.0.1:8791' or self.headers.get('Content-Type')!='application/json':
            return self.send_error(403)
        try:
            size=int(self.headers.get('Content-Length','0'))
            if not 0<size<=60000: raise ValueError()
            body=review(json.loads(self.rfile.read(size)))
        except Exception:
            return self.send_error(400,'Review failed. Check input and server configuration.')
        self.send_response(200)
        self.send_header('Content-Type','text/plain; charset=utf-8')
        self.send_header('Cache-Control','no-store')
        self.end_headers()
        self.wfile.write(body.encode())
if __name__=='__main__':
    ThreadingHTTPServer(('127.0.0.1',8791),Handler).serve_forever()
