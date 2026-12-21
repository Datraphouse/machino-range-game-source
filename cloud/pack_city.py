# city.bin (already gzipped) -> next pack + PENDING url in vfs_index.json
import json, zipfile, os, hashlib
os.chdir(os.path.dirname(os.path.abspath(__file__))); I = json.load(open('vfs_index.json')); N = len(I['packs']); k = 'assets_map/city.bin'; d = open('../game/dist/anim/' + k, 'rb').read(); p = f'pack{N}.zip'
with zipfile.ZipFile(p, 'w', zipfile.ZIP_STORED) as z: z.writestr(zipfile.ZipInfo(k), d)
R = open(p, 'rb').read(); o = 30 + int.from_bytes(R[26:28], 'little') + int.from_bytes(R[28:30], 'little'); assert R[o:o + len(d)] == d
I['files'][k] = [[N, o, len(d)]]; I['packs'].append(len(R)); I['urls'].append(f'PENDING{N}'); json.dump(I, open('vfs_index.json', 'w')); print(p, len(R), hashlib.sha256(R).hexdigest())
