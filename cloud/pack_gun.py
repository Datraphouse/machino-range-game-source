# Pack one finished gun for the cloud, gzipping models + sounds. usage: python -I pack_gun.py <id> [sfxdir=myth]
# Adds pack<N>.zip and a PENDING<N> url to vfs_index.json; upload it, then replace PENDING<N> with /_blob/<id>.
import json, gzip, glob, os, sys, zipfile, hashlib, shutil
os.chdir(os.path.dirname(os.path.abspath(__file__))); g = sys.argv[1]; sd = sys.argv[2] if len(sys.argv) > 2 else 'myth'; A = '../game/dist/anim'
I = json.load(open('vfs_index.json')); N = len(I['packs']); gz = set(I.get('gz', [])); assert 'PENDING' not in json.dumps(I['urls'])
fs = sorted(glob.glob(f'{A}/{g}.glb') + glob.glob(f'{A}/{g}_*.webp') + glob.glob(f'{A}/sfx/{sd}/{g}_*.wav') + (glob.glob(f'{A}/sfx/{sd}/magma_*.wav') if g == 'mgc' else [])); assert fs; p = f'pack{N}.zip'; src = {}
with zipfile.ZipFile(p, 'w', zipfile.ZIP_STORED) as z:
    for f in fs:
        k = os.path.relpath(f, A).replace('\\', '/'); d = open(f, 'rb').read(); c = gzip.compress(d, 9, mtime=0) if not k.endswith('.webp') else d
        s = len(c) < len(d) * 0.9; src[k] = d; (gz.add if s else gz.discard)(k); z.writestr(zipfile.ZipInfo(k), c if s else d)
R = open(p, 'rb').read()
with zipfile.ZipFile(p) as z:
    for m in z.infolist():
        h = m.header_offset; o = h + 30 + int.from_bytes(R[h + 26:h + 28], 'little') + int.from_bytes(R[h + 28:h + 30], 'little'); d = R[o:o + m.file_size]
        assert (gzip.decompress(d) if m.filename in gz else d) == src[m.filename]; I['files'][m.filename] = [[N, o, m.file_size]]
I['gz'] = sorted(gz); I['packs'].append(len(R)); I['urls'].append(f'PENDING{N}'); json.dump(I, open('vfs_index.json', 'w')); shutil.copy(f'{A}/anim.js', 'anim.js')
print(p, len(fs), 'files', len(R), hashlib.sha256(R).hexdigest())
