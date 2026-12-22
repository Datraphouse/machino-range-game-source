# serves pages_site/ at :8735 with Range, like GitHub Pages
import http.server,os,re,sys
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','pages_site'))
class H(http.server.SimpleHTTPRequestHandler):
    protocol_version='HTTP/1.1'
    def log_message(s,*a): pass
    def do_GET(s):
        m=re.match(r'bytes=(\d+)-(\d+)',s.headers.get('Range','')); p=s.translate_path(s.path)
        if not m or not os.path.isfile(p): return super().do_GET()
        n=os.path.getsize(p); a,b=int(m[1]),min(int(m[2]),n-1); s.send_response(206); s.send_header('Content-Type','application/octet-stream'); s.send_header('Content-Length',str(b-a+1)); s.send_header('Content-Range',f'bytes {a}-{b}/{n}'); s.end_headers()
        with open(p,'rb') as f: f.seek(a); s.wfile.write(f.read(b-a+1))
http.server.ThreadingHTTPServer(('127.0.0.1',8735),H).serve_forever()
