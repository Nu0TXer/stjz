"""Local test server restricted to the two public resources."""
import os
from contextlib import contextmanager
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from threading import Thread
from urllib.parse import urlsplit

ROOT = Path(__file__).resolve().parents[1]

class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        path = urlsplit(self.path).path
        if path == '/stjz':
            self.send_response(302)
            self.send_header('Location','/stjz/')
            self.end_headers()
            return
        if path not in ['/stjz/', '/stjz/index.html', '/stjz/sw.js']:
            return self.send_error(404)
        name = 'sw.js' if path.endswith('.js') else 'index.html'
        data = (ROOT/'dist'/name).read_bytes()
        self.send_response(200)
        self.send_header('Content-Type',('text/javascript' if name=='sw.js' else 'text/html')+'; charset=utf-8')
        self.send_header('Content-Length',str(len(data)))
        self.end_headers()
        self.wfile.write(data)
    def log_message(self,*args):
        pass

@contextmanager
def serve():
    server=ThreadingHTTPServer(('127.0.0.1',0),Handler)
    Thread(target=server.serve_forever,daemon=True).start()
    try:
        yield f'http://127.0.0.1:{server.server_port}/stjz/'
    finally:
        server.shutdown()
        server.server_close()

def browser(p,disable=False):
    args=['--disable-webgl'] if disable else ['--enable-unsafe-swiftshader']
    return p.chromium.launch(channel=os.environ.get('SSJ_BROWSER','chrome'),args=args,headless=True)

def listen(page):
    errors=[]
    page.on('console',lambda m: errors.append(m.text[:400]) if m.type=='error' else None)
    page.on('pageerror',lambda e: errors.append(str(e)))
    page.on('response',lambda r: errors.append(f'{r.url} {r.status}') if r.status>=400 else None)
    return errors

if __name__=='__main__':
    print('http://127.0.0.1:8177/stjz/',flush=True)
    ThreadingHTTPServer(('127.0.0.1',8177),Handler).serve_forever()
