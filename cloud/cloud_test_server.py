# Local stand-in for the hosted build: serves vfs_index.json as the index, packs under /_blob/<k> with HTTP Range, refuses freed packs.
import http.server, json, os, re
os.chdir(os.path.dirname(os.path.abspath(__file__)))
I = json.load(open('vfs_index.json')); used = {k for c in I['files'].values() for k, _, _ in c}; I['urls'] = [f'/_blob/{k}' for k in range(len(I['urls']))]
class H(http.server.SimpleHTTPRequestHandler):
    def do_GET(s):
        p = s.path.split('?')[0]
        if p == '/vfs_index.json': return s.out(200, json.dumps(I).encode(), 'application/json')
        m = re.match(r'/_blob/(\d+)$', p)
        if m:
            k = int(m[1])
            if k not in used: return s.out(404, b'gone', 'text/plain')
            r = re.match(r'bytes=(\d+)-(\d+)', s.headers.get('Range', ''))
            with open(f'pack{k}.zip', 'rb') as f:
                if not r: return s.out(200, f.read(), 'application/zip')
                a, b = int(r[1]), int(r[2]); f.seek(a); return s.out(206, f.read(b - a + 1), 'application/zip')
        return super().do_GET()
    def out(s, c, d, t): s.send_response(c); s.send_header('Content-Type', t); s.send_header('Content-Length', str(len(d))); s.end_headers(); s.wfile.write(d)
http.server.ThreadingHTTPServer(('127.0.0.1', 8743), H).serve_forever()
