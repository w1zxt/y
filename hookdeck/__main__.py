import argparse,json,os
from http.server import BaseHTTPRequestHandler,ThreadingHTTPServer
from .capture import Capture,valid_signature

def handler(capture,secret):
    class Handler(BaseHTTPRequestHandler):
        def log_message(self,*args): pass
        def reply(self,status,data):
            raw=json.dumps(data,ensure_ascii=True).encode()
            self.send_response(status)
            self.send_header('Content-Type','application/json')
            self.send_header('Cache-Control','no-store')
            self.send_header('X-Content-Type-Options','nosniff')
            self.send_header('Content-Length',str(len(raw)))
            self.end_headers();self.wfile.write(raw)
        def allowed_host(self):
            return self.headers.get('Host','').split(':')[0] in ('127.0.0.1','localhost')
        def do_GET(self):
            if not self.allowed_host(): return self.reply(403,{'error':'Host rejected'})
            if self.path!='/events': return self.reply(404,{'error':'Not found'})
            self.reply(200,capture.list())
        def do_POST(self):
            if not self.allowed_host(): return self.reply(403,{'error':'Host rejected'})
            if self.path!='/hook': return self.reply(404,{'error':'Not found'})
            try: n=int(self.headers.get('Content-Length','-1'))
            except ValueError: n=-1
            if not 0<=n<=65536: return self.reply(413,{'error':'Maximum 64 KiB'})
            self.connection.settimeout(5)
            try: body=self.rfile.read(n)
            except OSError: return
            if len(body)!=n: return self.reply(400,{'error':'Incomplete body'})
            if secret and not valid_signature(secret,body,self.headers.get('X-Signature','')):
                return self.reply(401,{'error':'Bad signature'})
            capture.add(body,self.headers.get('Content-Type',''))
            self.reply(202,{'accepted':True})
    return Handler

def main():
    p=argparse.ArgumentParser()
    p.add_argument('--port',type=int,default=8788)
    a=p.parse_args()
    with ThreadingHTTPServer(('127.0.0.1',a.port),handler(Capture(),os.getenv('HOOKDECK_SECRET',''))) as server:
        print(f'http://127.0.0.1:{server.server_port}/events',flush=True)
        try: server.serve_forever()
        except KeyboardInterrupt: pass
if __name__=='__main__': main()
