# blender/sundance/out/m2_mesh.glb -> dist/anim/s1_body.glb (meshes + the joint names they use; the game binds them to its own skeleton), s1_*.webp, s1_cloth.json
import sys, os; sys.path.insert(0, '../blender/sundance'); from glb import *; import cloth; from PIL import Image
D = 'dist/anim/'; S = '../blender/sundance/out/'; b, C = rd(S + 'm2_mesh.glb'); out = bytearray(); nv = []; na = []
def put(x, ty, ct, norm=False, tgt=None, mm=False):
    while len(out) % 4: out.append(0)
    sz = x.dtype.itemsize * x.shape[1]; st = (sz + 3) // 4 * 4; d = x.tobytes() if st == sz or tgt != 34962 else b''.join(r.tobytes() + b'\0' * (st - sz) for r in x); v = dict(buffer=0, byteOffset=len(out), byteLength=len(d))
    if tgt: v['target'] = tgt
    if tgt == 34962 and st != sz: v['byteStride'] = st
    nv.append(v); out.extend(d); c = dict(bufferView=len(nv) - 1, componentType=ct, count=len(x), type=ty)
    if norm: c['normalized'] = True
    if mm: c['min'] = [float(q) for q in x.min(0)]; c['max'] = [float(q) for q in x.max(0)]
    na.append(c); return len(na) - 1
sk = b['skins'][0]; jn = [b['nodes'][k]['name'] for k in sk['joints']]; ibm = acc(b, C, sk['inverseBindMatrices']); M = [n for n in b['nodes'] if 'mesh' in n]; used = set(); G = []
for n in M:
    q, = b['meshes'][n['mesh']]['primitives']; g = {k: acc(b, C, i) for k, i in q['attributes'].items()}; W = g['WEIGHTS_0'].astype(float); W /= W.sum(1, keepdims=True); w = np.round(W * 255).astype(int); w[np.arange(len(w)), w.argmax(1)] += 255 - w.sum(1); J = g['JOINTS_0'].astype(int).copy(); J[w == 0] = J.min() if 0 else 0; used |= set(J[w > 0].ravel()); G.append((n['name'], b['materials'][q['material']]['name'], g, w, J, acc(b, C, q['indices'])))
use = sorted(used); rm = np.zeros(len(jn), int); rm[use] = range(len(use)); nodes = [dict(name=jn[k]) for k in use]; meshes = []; mats = []; tot = 0
for nm, mt, g, w, J, ix in G:
    uv = g.get('TEXCOORD_0', np.zeros((len(w), 2), '<f4')); T = g.get('TANGENT', np.tile(np.float32([1, 0, 0, 1]), (len(w), 1))).copy(); N = g['NORMAL']; bad = ~np.isfinite(T).all(1) | (np.linalg.norm(T[:, :3], axis=1) < .5)
    if bad.any(): t = np.cross(N[bad], [0, 1, 0]); l = np.linalg.norm(t, axis=1) < .1; t[l] = np.cross(N[bad][l], [1, 0, 0]); T[bad, :3] = t / np.linalg.norm(t, axis=1, keepdims=True); T[bad, 3] = 1
    s16 = lambda x: np.round(np.clip(x, -1, 1) * 32767).astype('<i2'); J = rm[J]; J[w == 0] = 0; tot += len(ix) // 3
    at = dict(POSITION=put(g['POSITION'], 'VEC3', 5126, tgt=34962, mm=True), NORMAL=put(s16(N), 'VEC3', 5122, True, 34962), TANGENT=put(s16(T), 'VEC4', 5122, True, 34962), TEXCOORD_0=put(np.round(np.clip(uv, 0, 1) * 65535).astype('<u2'), 'VEC2', 5123, True, 34962), JOINTS_0=put(J.astype('u1'), 'VEC4', 5121, False, 34962), WEIGHTS_0=put(w.astype('u1'), 'VEC4', 5121, True, 34962))
    ix = ix.astype('<u2' if len(N) < 65535 else '<u4'); mats.append({'name': mt.replace('M2_', 'S1_'), 'pbrMetallicRoughness': {}}); meshes.append({'name': nm.replace('M2_', 'S1_'), 'primitives': [dict(attributes=at, indices=put(ix, 'SCALAR', 5123 if ix.dtype == '<u2' else 5125, tgt=34963), material=len(mats) - 1)]}); nodes.append(dict(name=nm.replace('M2_', 'S1_'), mesh=len(meshes) - 1, skin=0)); print(nm, len(N), 'verts', len(ix) // 3, 'tris')
sj = dict(joints=list(range(len(use))), inverseBindMatrices=put(ibm[use], 'MAT4', 5126))
while len(out) % 4: out.append(0)
a = dict(asset=dict(version='2.0'), scene=0, scenes=[dict(nodes=list(range(len(nodes))))], nodes=nodes, meshes=meshes, materials=mats, skins=[sj], accessors=na, bufferViews=nv, buffers=[dict(byteLength=len(out))], extensionsUsed=['KHR_mesh_quantization'], extensionsRequired=['KHR_mesh_quantization'])
s = json.dumps(a, separators=(',', ':')).encode(); s += b' ' * (-len(s) % 4)
open(D + 's1_body.glb', 'wb').write(struct.pack('<4sII', b'glTF', 2, 28 + len(s) + len(out)) + struct.pack('<II', len(s), 0x4E4F534A) + s + struct.pack('<II', len(out), 0x004E4942) + bytes(out)); print('tris', tot, 'joints', len(use), 'MB', (28 + len(s) + len(out)) / 1e6)
P_ = {k: dict(nu=v.shape[1], nv=v.shape[0], r=list(cloth.RECT[k]), p=[round(float(q), 4) for x, y, z in v.reshape(-1, 3) for q in (x, z, -y)]) for k, v in cloth.panels().items()}; json.dump(P_, open(D + 's1_cloth.json', 'w'), separators=(',', ':'))
def conv(p, f, k, size=2048):
    im = Image.open(p).convert('RGB')
    if k == 'normal' and 'cloth' not in f: q = np.array(im); bad = q[..., 2] < 165; q[bad] = (128, 128, 255); print('normal fixed %.2f%%' % (bad.mean() * 100)); im = Image.fromarray(q)
    if k == 'color' and '_legs_' in f: q = np.asarray(im, float) / 255; m = q.max(2, keepdims=True); im = Image.fromarray(np.uint8(np.clip(q * (1 + 1.1 * np.exp(-(m / .26)**2)) + .012, 0, 1) * 255))      # the dark shells keep their rust sheen in daylight
    if im.width != size: im = im.resize((size, size), Image.LANCZOS)
    im.save(f, quality={'color': 88, 'normal': 92, 'orm': 84}[k], method=4); print(f, os.path.getsize(f) // 1024, 'KB')
from concurrent.futures import ThreadPoolExecutor
J_ = [(f'{S}bake/{at}_{k}.png', f'{D}s1_{at.lower()}_{k}.webp', k) for at in ('HEAD', 'UPPER', 'ARMS', 'LEGS') for k in ('color', 'normal', 'orm')] + [(f'{S}cloth_{k}.png', f'{D}s1_cloth_{k}.webp', k) for k in ('color', 'normal', 'orm')]
with ThreadPoolExecutor(3) as ex: list(ex.map(lambda j: conv(*j), J_))
