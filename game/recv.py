# local QA receiver: the game page posts sheets / json here, saved into the folder given as argv[1]. 127.0.0.1 only.
import sys,os,re
from http.server import BaseHTTPRequestHandler,ThreadingHTTPServer
D=sys.argv[1]; os.makedirs(D,exist_ok=True)
class H(BaseHTTPRequestHandler):
    def cors(s): s.send_header('Access-Control-Allow-Origin','http://localhost:8732'); s.send_header('Access-Control-Allow-Headers','*')
    def do_OPTIONS(s): s.send_response(204); s.cors(); s.end_headers()
    def do_POST(s):
        n=re.sub(r'[^\w.-]','_',s.path.strip('/')) or 'x'; b=s.rfile.read(int(s.headers['Content-Length'])); open(os.path.join(D,n),'wb').write(b); s.send_response(200); s.cors(); s.end_headers(); s.wfile.write(b'ok')
    def log_message(s,*a): pass
ThreadingHTTPServer(('127.0.0.1',8734),H).serve_forever()
