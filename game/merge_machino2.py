# new Machino meshes (blender/machino2/out/m2_mesh.glb) into the game GLB: skeleton, gun bones, sockets and all clips stay byte-exact; only the body meshes change. Vertex data is packed (KHR_mesh_quantization).
import sys; sys.path.insert(0, '../blender/machino2'); from glb import *
import os, shutil; D = 'dist/anim/'; O = D + 'machino_lite_old.glb'
if not os.path.exists(O): shutil.copy(D + 'machino_lite.glb', O)
a, A = rd(O); b, C = rd('../blender/machino2/out/m2_mesh.glb'); out = bytearray(); nv = []; na = []
def put(x, ty, ct, norm=False, tgt=None, mm=False):
    while len(out) % 4: out.append(0)
    w = x.shape[1]; sz = x.dtype.itemsize * w; st = (sz + 3) // 4 * 4; d = x.tobytes() if st == sz or tgt != 34962 else b''.join(r.tobytes() + b'\0' * (st - sz) for r in x); v = dict(buffer=0, byteOffset=len(out), byteLength=len(d))
    if tgt: v['target'] = tgt
    if tgt == 34962 and st != sz: v['byteStride'] = st
    nv.append(v); out.extend(d); c = dict(bufferView=len(nv) - 1, componentType=ct, count=len(x), type=ty)
    if norm: c['normalized'] = True
    if mm: c['min'] = [float(q) for q in x.min(0)]; c['max'] = [float(q) for q in x.max(0)]
    na.append(c); return len(na) - 1
an_ = [n['name'] for n in a['nodes']]; ja = [an_[k] for k in a['skins'][0]['joints']]; rm = np.array([ja.index(b['nodes'][k]['name']) for k in b['skins'][0]['joints']]); assert len(ja) < 256
meshes = []; mats = []; nodes = []; tot = 0
for n in b['nodes']:
    if 'mesh' not in n: continue
    q, = b['meshes'][n['mesh']]['primitives']; g = {k: acc(b, C, i) for k, i in q['attributes'].items()}; W = g['WEIGHTS_0'].astype(float); W /= W.sum(1, keepdims=True); w = np.round(W * 255).astype(int); w[np.arange(len(w)), w.argmax(1)] += 255 - w.sum(1); J = rm[g['JOINTS_0']]; J[w == 0] = 0; uv = g.get('TEXCOORD_0', np.zeros((len(w), 2), '<f4')); assert uv.min() > -1e-4 and uv.max() < 1.0001, (uv.min(), uv.max())
    T = g.get('TANGENT', np.tile(np.float32([1, 0, 0, 1]), (len(w), 1))).copy(); bad = ~np.isfinite(T).all(1) | (np.linalg.norm(T[:, :3], axis=1) < .5); N = g['NORMAL']
    if bad.any(): t = np.cross(N[bad], [0, 1, 0]); l = np.linalg.norm(t, axis=1) < .1; t[l] = np.cross(N[bad][l], [1, 0, 0]); T[bad, :3] = t / np.linalg.norm(t, axis=1, keepdims=True); T[bad, 3] = 1
    s16 = lambda x: np.round(np.clip(x, -1, 1) * 32767).astype('<i2'); ix = acc(b, C, q['indices']); tot += len(ix) // 3
    at = dict(POSITION=put(g['POSITION'], 'VEC3', 5126, tgt=34962, mm=True), NORMAL=put(s16(N), 'VEC3', 5122, True, 34962), TANGENT=put(s16(T), 'VEC4', 5122, True, 34962), TEXCOORD_0=put(np.round(np.clip(uv, 0, 1) * 65535).astype('<u2'), 'VEC2', 5123, True, 34962), JOINTS_0=put(J.astype('u1'), 'VEC4', 5121, False, 34962), WEIGHTS_0=put(w.astype('u1'), 'VEC4', 5121, True, 34962))
    ix = ix.astype('<u2' if len(N) < 65535 else '<u4'); mats.append({'name': b['materials'][q['material']]['name'], 'pbrMetallicRoughness': {}}); meshes.append({'name': n['name'], 'primitives': [dict(attributes=at, indices=put(ix, 'SCALAR', 5123 if ix.dtype == '<u2' else 5125, tgt=34963), material=len(mats) - 1)]}); nodes.append(n['name']); print(n['name'], len(N), 'verts', len(ix) // 3, 'tris', 'bad tangents', int(bad.sum()))
# old nodes: mesh nodes are reused for the new meshes, the rest are dropped
old = [i for i, n in enumerate(a['nodes']) if 'mesh' in n]; use = old[:len(nodes)]; gone = set(old[len(nodes):])
for i, n, m in zip(use, nodes, range(99)): a['nodes'][i] = dict(name=n, mesh=m, skin=0)
keep = [i for i in range(len(a['nodes'])) if i not in gone]; mp = {o: k for k, o in enumerate(keep)}
assert not any(a['nodes'][i].get('children') for i in gone)
for n in a['nodes']:
    if 'children' in n:
        n['children'] = [mp[c] for c in n['children'] if c in mp]
        if not n['children']: del n['children']
for s in a['scenes']: s['nodes'] = [mp[c] for c in s['nodes'] if c in mp]
sk = a['skins'][0]; sk['joints'] = [mp[c] for c in sk['joints']]; sk.pop('skeleton', None); sk['inverseBindMatrices'] = put(acc(a, A, sk['inverseBindMatrices']), 'MAT4', 5126); a['skins'] = [sk]; am = {}
def mv(i):
    if i not in am: q = a['accessors'][i]; am[i] = put(acc(a, A, i), q['type'], q['componentType'], mm=q['type'] == 'SCALAR')
    return am[i]
for an in a['animations']:
    for c in an['channels']: c['target']['node'] = mp[c['target']['node']]
    for s in an['samplers']: s['input'] = mv(s['input']); s['output'] = mv(s['output'])
a['nodes'] = [a['nodes'][i] for i in keep]; a.update(meshes=meshes, materials=mats, accessors=na, bufferViews=nv, extensionsUsed=['KHR_mesh_quantization'], extensionsRequired=['KHR_mesh_quantization'])
for k in ('textures', 'images', 'samplers'): a.pop(k, None)
while len(out) % 4: out.append(0)
a['buffers'] = [dict(byteLength=len(out))]; s = json.dumps(a, separators=(',', ':')).encode(); s += b' ' * (-len(s) % 4)
open(D + 'machino_lite.glb', 'wb').write(struct.pack('<4sII', b'glTF', 2, 28 + len(s) + len(out)) + struct.pack('<II', len(s), 0x4E4F534A) + s + struct.pack('<II', len(out), 0x004E4942) + bytes(out)); print('tris', tot, 'MB', (28 + len(s) + len(out)) / 1e6)
from PIL import Image
def fixn(im, k):   # texels whose bake ray hit the inside of a shell: flat normal instead of a black spot
    if k != 'normal': return im
    q = np.array(im); bad = q[..., 2] < 165; q[bad] = (128, 128, 255); print('normal fixed %.2f%%' % (bad.mean() * 100)); return Image.fromarray(q)
for at in ('HEAD', 'UPPER', 'ARMS', 'LEGS'):
    for k in ('color', 'normal', 'orm'):
        p = f'../blender/machino2/out/bake/{at}_{k}.png'
        if os.path.exists(p): f = f'{D}m2_{at.lower()}_{k}.webp'; fixn(Image.open(p).convert('RGB'), k).resize((2048, 2048), Image.LANCZOS).save(f, quality={'color': 88, 'normal': 92, 'orm': 84}[k], method=6); print(f, os.path.getsize(f) // 1024, 'KB')
