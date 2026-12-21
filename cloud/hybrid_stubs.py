# Build a cloud guns.bin that matches what the cloud actually has: new stub where the cloud glb is current, old stub otherwise.
import json, gzip, struct, os, sys
os.chdir(os.path.dirname(os.path.abspath(__file__))); A = '../game/dist/anim'
I = json.load(open('vfs_index.json')); O = json.load(open(sys.argv[1])); gz = set(I['gz']); ogz = set(O['gz'])
def rd(ix, z, k):
    n, o, sz = ix['files'][k][0]
    with open(f'pack{n}.zip', 'rb') as f: f.seek(o); c = f.read(sz)
    return gzip.decompress(c) if k in z else c
def parse(b):
    n = struct.unpack('<I', b[:4])[0]; h = json.loads(b[4:4 + n]); return {g: b[4 + n + o:4 + n + o + l] for g, (o, l) in h.items()}
new = parse(open(f'{A}/guns.bin', 'rb').read()); old = parse(rd(O, ogz, 'guns.bin')); out = {}; stale = []
for g in new:
    k = g + '.glb'; cur = k in I['files'] and rd(I, gz, k) == open(f'{A}/{k}', 'rb').read()
    if cur or g not in old: out[g] = new[g]
    else: out[g] = old[g]; stale.append(g)
idx = {}; off = 0; body = []
for g, b in out.items(): idx[g] = [off, len(b)]; off += len(b); body.append(b)
h = json.dumps(idx, separators=(',', ':')).encode(); h += b' ' * (-len(h) % 4)
open('guns_cloud.bin', 'wb').write(struct.pack('<I', len(h)) + h + b''.join(body)); print('stale (old stub kept):', stale)
