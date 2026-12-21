# Pack changed dist files (by prefix) into one new gz pack. usage: python -I pack_files.py pfx1 pfx2 ...
import json, gzip, glob, os, sys, zipfile, hashlib, shutil
os.chdir(os.path.dirname(os.path.abspath(__file__))); A = '../game/dist/anim'
I = json.load(open('vfs_index.json')); N = len(I['packs']); gz = set(I.get('gz', [])); assert 'PENDING' not in json.dumps(I['urls'])
def changed(k):
    v = I['files'].get(k)
    if not v: return True
    n, o, sz = v[0]
    with open(f'pack{n}.zip', 'rb') as fh: fh.seek(o); c = fh.read(sz)
    if k in gz: c = gzip.decompress(c)
    return c != open(os.path.join(A, k), 'rb').read()
fs = []
for p in sys.argv[1:]:
    for f in sorted(glob.glob(f'{A}/{p}.*') + glob.glob(f'{A}/{p}_*') + glob.glob(f'{A}/sfx/*/{p}_*')):
        k = os.path.relpath(f, A).replace('\\', '/')
        if os.path.isfile(f) and changed(k): fs.append(k)
assert fs; p = f'pack{N}.zip'; src = {}
with zipfile.ZipFile(p, 'w', zipfile.ZIP_STORED) as z:
    for k in fs:
        d = open(os.path.join(A, k), 'rb').read(); c = gzip.compress(d, 9, mtime=0) if not k.endswith('.webp') else d
        s = len(c) < len(d) * 0.9; src[k] = d; (gz.add if s else gz.discard)(k); z.writestr(zipfile.ZipInfo(k), c if s else d)
R = open(p, 'rb').read()
with zipfile.ZipFile(p) as z:
    for m in z.infolist():
        h = m.header_offset; o = h + 30 + int.from_bytes(R[h + 26:h + 28], 'little') + int.from_bytes(R[h + 28:h + 30], 'little'); d = R[o:o + m.file_size]
        assert (gzip.decompress(d) if m.filename in gz else d) == src[m.filename]; I['files'][m.filename] = [[N, o, m.file_size]]
I['gz'] = sorted(gz); I['packs'].append(len(R)); I['urls'].append(f'PENDING{N}'); json.dump(I, open('vfs_index.json', 'w'))
print(p, len(fs), 'files', round(len(R) / 1e6, 2), 'MB')
