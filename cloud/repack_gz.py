# Pick old packs whose live files gzip into ONE new pack of at most LIMIT bytes, freeing as much cloud space as possible (lossless).
# usage: python -I repack_gz.py [limit_bytes]    -> writes pack<N>.zip + vfs_index.new.json (vfs_index.json stays untouched)
import json, gzip, sys, os, zipfile, hashlib, functools
os.chdir(os.path.dirname(os.path.abspath(__file__)))
LIMIT = int(sys.argv[1]) if len(sys.argv) > 1 else 28_000_000
I = json.load(open('vfs_index.json')); F = I['files']; gzs = set(I.get('gz', [])); N = len(I['packs'])
@functools.lru_cache(None)
def pk(k): return open(f'pack{k}.zip', 'rb').read()
def raw(f): return b''.join(pk(k)[o:o + s] for k, o, s in F[f])
@functools.lru_cache(None)
def enc(f):                                        # (gzipped?, bytes to store)
    d = raw(f)
    if f in gzs: return True, d
    if f.endswith('.glb') or f.endswith('.wav'):
        z = gzip.compress(d, 9, mtime=0)
        if len(z) < len(d) * 0.9: return True, z
    return False, d
by = {}
for f, c in F.items():
    for k, _, _ in c: by.setdefault(k, set()).add(f)
size = {k: os.path.getsize(f'pack{k}.zip') for k in by}
take, files, used = [], set(), 0
while True:
    best = None
    for k in by:
        if k in take: continue
        add = sum(len(enc(f)[1]) for f in by[k] - files)
        if used + add > LIMIT: continue
        sc = (size[k] - add) / (add + 50_000)
        if size[k] > add * 1.2 and (best is None or sc > best[0]): best = (sc, k, add)
    if not best: break
    take.append(best[1]); files |= by[best[1]]; used += best[2]
p = f'pack{N}.zip'
with zipfile.ZipFile(p, 'w', zipfile.ZIP_STORED) as z:
    for f in sorted(files): z.writestr(zipfile.ZipInfo(f + ('.gz' if enc(f)[0] else '')), enc(f)[1])
R = open(p, 'rb').read(); new = {}
with zipfile.ZipFile(p) as z:
    for m in z.infolist():
        h = m.header_offset; o = h + 30 + int.from_bytes(R[h + 26:h + 28], 'little') + int.from_bytes(R[h + 28:h + 30], 'little')
        isgz = m.filename.endswith('.gz') and m.filename[:-3] in F; f = m.filename[:-3] if isgz else m.filename
        d = R[o:o + m.file_size]; d2 = gzip.decompress(d) if isgz else d; old = raw(f); old = gzip.decompress(old) if f in gzs else old
        assert d2 == old, f; new[f] = [[N, o, m.file_size]]
        (gzs.add if isgz else gzs.discard)(f)
assert set(new) == files
F.update(new); I['gz'] = sorted(gzs); I['packs'].append(len(R)); I['urls'].append(f'PENDING{N}')
left = {k for c in F.values() for k, _, _ in c}; free = [k for k in by if k not in left]
json.dump(I, open('vfs_index.new.json', 'w'))
print('new', p, round(len(R) / 1e6, 1), 'MB sha', hashlib.sha256(R).hexdigest(), 'files', len(files))
print('packs no longer used', sorted(free), 'MB freed', round(sum(size[k] for k in free) / 1e6, 1))
print('urls', {k: I['urls'][k] for k in sorted(free)})
