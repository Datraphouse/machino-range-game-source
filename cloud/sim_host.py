# serves the cloud build locally: /_blob/<id> -> packN.zip with HTTP Range, like the real host.  ?  usage: python sim_host.py [port]
import http.server, json, os, sys, re
os.chdir(os.path.dirname(os.path.abspath(__file__))); I = json.load(open('vfs_index.json')); U = {u: f'pack{i}.zip' for i, u in enumerate(I['urls'])}
class H(http.server.SimpleHTTPRequestHandler):
    protocol_version = 'HTTP/1.1'
    def log_message(s, *a): pass
    def do_GET(s):
        p = U.get(s.path.split('?')[0])
        if not p: return super().do_GET()
        if not os.path.exists(p): return s.send_error(404, 'no local ' + p)
        n = os.path.getsize(p); m = re.match(r'bytes=(\d+)-(\d+)', s.headers.get('Range', '')); a, b = (int(m[1]), int(m[2])) if m else (0, n - 1)
        s.send_response(206 if m else 200); s.send_header('Content-Type', 'application/zip'); s.send_header('Content-Length', str(b - a + 1))
        if m: s.send_header('Content-Range', f'bytes {a}-{b}/{n}')
        s.end_headers(); f = open(p, 'rb'); f.seek(a); s.wfile.write(f.read(b - a + 1))
http.server.ThreadingHTTPServer(('127.0.0.1', int(sys.argv[1]) if len(sys.argv) > 1 else 8733), H).serve_forever()
