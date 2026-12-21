# compact.py : lossless clean-up of the cloud storage.  python compact.py plan | build
# Every pack that would shrink by more than 15% (dead copies of replaced guns, models stored uncompressed) is rebuilt into new gz packs, in rounds that fit the free space.
# build -> compact/packN.zip, compact/index_final.json, compact/rounds.json. Every file is read back and compared byte for byte. Uploads / deletions are done by hand after the user's OK.
import json, gzip, os, sys, zipfile, hashlib
from collections import defaultdict
from concurrent.futures import ThreadPoolExecutor as T
os.chdir(os.path.dirname(os.path.abspath(__file__))); CAP = 1073741824; BOOT = [10, 11]; MAX = 29_000_000
def used(I): return sum(os.path.getsize(f'pack{i}.zip') for i in live_packs(I))
def live_packs(I): return sorted({n for s in I['files'].values() for n, _, _ in s})
def reader(I, where=lambda n: f'pack{n}.zip'):
    def rd(k):
        o = b''
        for n, a, s in I['files'][k]:
            with open(where(n), 'rb') as f: f.seek(a); o += f.read(s)
        return o
    return rd
def main():
    I = json.load(open('vfs_index.json')); gz = set(I['gz']); rd = reader(I); D = {}
    def enc(k):
        b = rd(k)
        if k in gz: return k, b, True
        if k.endswith(('.webp', '.png', '.ogg', '.mp3')): return k, b, False
        g = gzip.compress(b, 9, mtime=0); return (k, g, True) if len(g) < len(b) * .97 else (k, b, False)
    for k, b, z in T(6).map(enc, I['files']): D[k] = (b, z)
    owner = {k: s[0][0] for k, s in I['files'].items()}; size = {p: os.path.getsize(f'pack{p}.zip') for p in live_packs(I)}; per = defaultdict(list)
    for k in I['files']: per[owner[k]].append(k)
    split = {n for s in I['files'].values() if len(s) > 1 for n, _, _ in s}; new = {p: sum(len(D[k][0]) + 120 for k in per[p]) for p in size}
    pick = [p for p in size if new[p] < size[p] * .85 or p in split]; keep = [p for p in size if p not in pick]
    print('rebuild', len(pick), 'packs', round(sum(size[p] for p in pick) / 1e6), 'MB ->', round(sum(new[p] for p in pick) / 1e6), 'MB; keep', len(keep), '; total', round(sum(size.values()) / 1e6), '->', round((sum(size[p] for p in keep) + sum(new[p] for p in pick)) / 1e6))
    if sys.argv[1] != 'build': return
    os.makedirs('compact', exist_ok=True); order = sorted(pick, key=lambda p: new[p] / size[p]); F = json.loads(json.dumps(I)); N0 = N = len(I['packs']); cur, cs, out = [], 0, []; done = {}
    def flush():
        nonlocal cur, cs, N
        if not cur: return
        p = f'compact/pack{N}.zip'
        with zipfile.ZipFile(p, 'w', zipfile.ZIP_STORED) as z:
            for k in cur: z.writestr(zipfile.ZipInfo(k), D[k][0])
        R = open(p, 'rb').read()
        with zipfile.ZipFile(p) as z:
            for m in z.infolist(): h = m.header_offset; F['files'][m.filename] = [[N, h + 30 + int.from_bytes(R[h + 26:h + 28], 'little') + int.from_bytes(R[h + 28:h + 30], 'little'), m.file_size]]
        F['packs'].append(len(R)); F['urls'].append(f'PENDING{N}'); out.append((N, len(R))); N += 1; cur, cs = [], 0
    for p in order:
        for k in per[p]:
            if cs + len(D[k][0]) > MAX: flush()
            cur.append(k); cs += len(D[k][0]) + 120
    flush(); F['gz'] = sorted(k for k in F['files'] if (D[k][1] if owner[k] in pick else k in gz))
    rn = reader(F, lambda n: f'compact/pack{n}.zip' if n >= N0 else f'pack{n}.zip'); Z = set(F['gz']); bad = [k for k in F['files'] if (gzip.decompress(rn(k)) if k in Z else rn(k)) != (gzip.decompress(rd(k)) if k in gz else rd(k))]
    assert not bad, bad[:5]; json.dump(F, open('compact/index_final.json', 'w')); left = {n for s in F['files'].values() for n, _, _ in s}; dele = [p for p in size if p not in left]
    json.dump({'new': out, 'delete': dele, 'order': order}, open('compact/rounds.json', 'w')); print('verified', len(F['files']), 'files byte for byte; new packs', out); print('old packs to delete', len(dele), dele)
if __name__ == '__main__': main()
