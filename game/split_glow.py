# split_glow.py id drum glow [glow..] : glow shells that sit on a detachable drum become their own node <glow>Drum, so they leave with it
import sys, json, struct, shutil, os, numpy as np
class cKDTree:   # brute-force nearest distance (numpy only)
    def __init__(s, P): s.P = np.unique(np.round(P, 4), axis=0).astype('f4')
    def query(s, v):
        v = v[::max(1, len(v)//24)].astype('f4'); return (np.array([np.sqrt(((s.P-q)**2).sum(1).min()) for q in v]),)
def comps(F, m):
    r = np.arange(m)
    while True:
        k = r[F].min(1); q = r.copy(); np.minimum.at(q, F.ravel(), np.repeat(k, 3)); q = q[q]
        if (q == r).all(): return np.unique(r, return_inverse=True)[1].ravel()
        r = q
g, drum, glows = sys.argv[1], sys.argv[2], sys.argv[3:]; p = f'dist/anim/{g}.glb'; bk = f'glb_presplit/{g}.glb'
os.makedirs('glb_presplit', exist_ok=True)
if not os.path.exists(bk): shutil.copy(p, bk)
b = open(bk, 'rb').read(); n = struct.unpack('<I', b[12:16])[0]; j = json.loads(b[20:20+n]); o = 20+n; bl = struct.unpack('<I', b[o:o+4])[0]; B = bytearray(b[o+8:o+8+bl])
CT = {5120: 'i1', 5121: 'u1', 5122: 'i2', 5123: 'u2', 5125: 'u4', 5126: 'f4'}; NC = {'SCALAR': 1, 'VEC2': 2, 'VEC3': 3, 'VEC4': 4}
def get(i):
    a = j['accessors'][i]; v = j['bufferViews'][a['bufferView']]; dt = np.dtype('<'+CT[a['componentType']]); c = NC[a['type']]; st = v.get('byteStride', dt.itemsize*c); s = v.get('byteOffset', 0)+a.get('byteOffset', 0)
    raw = np.frombuffer(bytes(B[s:s+st*(a['count']-1)+dt.itemsize*c]), 'u1'); idx = np.arange(a['count'])[:, None]*st+np.arange(dt.itemsize*c); return raw[idx].copy().view(dt).reshape(a['count'], c), a
def put(arr, like, tgt):
    while len(B) % 4: B.append(0)
    j['bufferViews'].append({'buffer': 0, 'byteOffset': len(B), 'byteLength': arr.nbytes, 'target': tgt}); B.extend(arr.tobytes())
    a = {k: like[k] for k in ('componentType', 'type', 'normalized') if k in like}; a.update(bufferView=len(j['bufferViews'])-1, count=len(arr))
    if like['type'] == 'VEC3' and tgt == 34962: a.update(min=arr.min(0).tolist(), max=arr.max(0).tolist())
    j['accessors'].append(a); return len(j['accessors'])-1
N = {x.get('name'): x for x in j['nodes']}
def pts(nd): return np.vstack([get(q['attributes']['POSITION'])[0] for q in j['meshes'][nd['mesh']]['primitives']]) + np.array(nd.get('translation', [0, 0, 0]))
D = pts(N[drum]); lo, hi = D.min(0)-.003, D.max(0)+.003; td = cKDTree(D); to = cKDTree(np.vstack([pts(x) for k, x in N.items() if 'mesh' in x and k != drum and not k.startswith(('Glow', 'Holo', 'Decal', 'Ammo'))]))
for gl in glows:
    nd = N[gl]; assert 'rotation' not in nd and 'scale' not in nd; T = np.array(nd.get('translation', [0, 0, 0])); pr = j['meshes'][nd['mesh']]['primitives']; new = []
    for q in list(pr):
        P, _ = get(q['attributes']['POSITION']); I, ia = get(q['indices']); F = I.reshape(-1, 3).astype(int); W = P+T
        _, w = np.unique(np.round(W, 5), axis=0, return_inverse=True); w = w.ravel(); G = w[F]; m = w.max()+1
        lab = comps(G, m); L = lab[w]; ok = np.zeros(L.max()+1, bool)
        for c in np.unique(L):
            v = W[L == c]; ok[c] = (v.min(0) > lo).all() and (v.max(0) < hi).all() and td.query(v)[0].mean() < to.query(v)[0].mean()
        fk = ok[L[F[:, 0]]]; print(g, gl, 'shells', len(ok), 'on drum', int(ok.sum()), 'tris', int(fk.sum()), '/', len(F))
        if not fk.any(): continue
        def sub(F2):
            u, inv = np.unique(F2, return_inverse=True); r = {k: put(get(ai)[0][u], j['accessors'][ai], 34962) for k, ai in q['attributes'].items()}
            return dict(q, attributes=r, indices=put(inv.reshape(-1, 1).astype('<u4'), {'componentType': 5125, 'type': 'SCALAR'}, 34963))
        if fk.all(): new.append(dict(q)); pr.remove(q); assert pr, gl + ' is all on the drum: carry it whole'; continue
        new.append(sub(F[fk])); keep = sub(F[~fk]); q.clear(); q.update(keep)
    if new:
        j['meshes'].append({'name': gl+'Drum', 'primitives': new}); j['nodes'].append(dict({'name': gl+'Drum', 'mesh': len(j['meshes'])-1}, **({'translation': nd['translation']} if 'translation' in nd else {})))
        i, k = j['nodes'].index(nd), len(j['nodes'])-1; par = next((x for x in j['nodes'] if i in x.get('children', [])), None); (par['children'] if par else j['scenes'][0]['nodes']).append(k)
while len(B) % 4: B.append(0)
j['buffers'][0]['byteLength'] = len(B); s = json.dumps(j, separators=(',', ':')).encode(); s += b' '*(-len(s) % 4)
open(p, 'wb').write(struct.pack('<4sII', b'glTF', 2, 28+len(s)+len(B))+struct.pack('<II', len(s), 0x4E4F534A)+s+struct.pack('<II', len(B), 0x004E4942)+bytes(B))
