# Machino body (machino_lite.glb gz + m2_*.webp) -> next pack + PENDING url
import json, zipfile, os, hashlib, gzip, glob
os.chdir(os.path.dirname(os.path.abspath(__file__))); I = json.load(open('vfs_index.json')); N = len(I['packs']); A = '../game/dist/anim/'; p = f'pack{N}.zip'
src = {'machino_lite.glb': gzip.compress(open(A + 'machino_lite.glb', 'rb').read(), 9, mtime=0)}
for f in sorted(glob.glob(A + 'm2_*.webp')): src[os.path.basename(f)] = open(f, 'rb').read()
with zipfile.ZipFile(p, 'w', zipfile.ZIP_STORED) as z:
    for k, d in src.items(): z.writestr(zipfile.ZipInfo(k), d)
R = open(p, 'rb').read()
for m in zipfile.ZipFile(p).infolist():
    o = m.header_offset + 30 + int.from_bytes(R[m.header_offset + 26:m.header_offset + 28], 'little') + int.from_bytes(R[m.header_offset + 28:m.header_offset + 30], 'little'); assert R[o:o + m.file_size] == src[m.filename]; I['files'][m.filename] = [[N, o, m.file_size]]
assert 'machino_lite.glb' in I['gz']; I['packs'].append(len(R)); I['urls'].append(f'PENDING{N}'); json.dump(I, open('vfs_index.json', 'w')); print(p, len(R), len(src), hashlib.sha256(R).hexdigest())
