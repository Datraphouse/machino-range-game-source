# machino_lite.glb: same model, animation keys that linear interpolation already reproduces are dropped (max error 0.02 deg / 0.02 % of the limb)
import struct, json, numpy as np
D = 'dist/anim/'; b = open(D + 'machino_mixamo.glb', 'rb').read(); n = struct.unpack('<I', b[12:16])[0]; j = json.loads(b[20:20 + n]); B = b[28 + n:]; A = j['accessors']; V = j['bufferViews']; W = {'SCALAR': 1, 'VEC3': 3, 'VEC4': 4}
used = set()
for m in j['meshes']:
    for q in m['primitives']: used |= set(q['attributes'].values()) | {q['indices']}
for s in j.get('skins', []): used.add(s['inverseBindMatrices'])
out = bytearray(); nv = []; na = []; mp = {}
def view(d, t=None):
    while len(out) % 4: out.append(0)
    nv.append({'buffer': 0, 'byteOffset': len(out), 'byteLength': len(d), **({'target': t} if t else {})}); out.extend(d); return len(nv) - 1
vm = {}
for i in sorted(used):
    a = dict(A[i]); v = V[a['bufferView']]
    if a['bufferView'] not in vm:
        o = v.get('byteOffset', 0); vm[a['bufferView']] = view(B[o:o + v['byteLength']], v.get('target'))
        if 'byteStride' in v: nv[-1]['byteStride'] = v['byteStride']
    a['bufferView'] = vm[a['bufferView']]; na.append(a); mp[i] = len(na) - 1
for m in j['meshes']:
    for q in m['primitives']: q['attributes'] = {k: mp[x] for k, x in q['attributes'].items()}; q['indices'] = mp[q['indices']]
for s in j.get('skins', []): s['inverseBindMatrices'] = mp[s['inverseBindMatrices']]
def arr(i): a = A[i]; v = V[a['bufferView']]; o = v.get('byteOffset', 0) + a.get('byteOffset', 0); assert a['componentType'] == 5126 and 'byteStride' not in v; return np.frombuffer(B, '<f4', a['count'] * W[a['type']], o).reshape(a['count'], -1)
tc = {}; k0 = k1 = 0
def put(x, ty):
    key = (ty, x.tobytes())
    if key not in tc:
        na.append({'bufferView': view(x.astype('<f4').tobytes()), 'componentType': 5126, 'count': len(x), 'type': ty, **({'min': [float(x.min())], 'max': [float(x.max())]} if ty == 'SCALAR' else {})}); tc[key] = len(na) - 1
    return tc[key]
def keep(t, y, e):
    N = len(t)
    if N < 3: return np.arange(N)
    if np.abs(y - y[0]).max() < e: return np.array([0, N - 1])
    K = [0]; i = 0
    while i < N - 1:
        lo, hi, st = i + 1, i + 1, 1
        def ok(m):
            if m <= i + 1: return True
            u = ((t[i + 1:m] - t[i]) / (t[m] - t[i]))[:, None]; return np.abs(y[i] + (y[m] - y[i]) * u - y[i + 1:m]).max() < e
        while hi < N and ok(min(hi, N - 1)):
            lo = min(hi, N - 1); st *= 2; hi = lo + st
            if lo == N - 1: break
        hi = min(hi, N - 1)
        while hi - lo > 1:
            m = (lo + hi) // 2
            if ok(m): lo = m
            else: hi = m
        K.append(lo); i = lo
    return np.array(K)
for an in j['animations']:
    path = {c['sampler']: c['target']['path'] for c in an['channels']}
    for si, s in enumerate(an['samplers']):
        t = arr(s['input'])[:, 0]; y = arr(s['output']); assert s.get('interpolation', 'LINEAR') in ('LINEAR', 'STEP'), s; e = 1.7e-4 if path.get(si) == 'rotation' else max(1e-6, 2e-4 * float(np.abs(y).max()))
        y0 = y
        if path.get(si) == 'rotation': sg = np.cumprod(np.r_[1, np.where((y[1:] * y[:-1]).sum(1) < 0, -1, 1)]); y = y * sg[:, None]
        K = keep(t, y, e) if s.get('interpolation', 'LINEAR') == 'LINEAR' else np.arange(len(t)); k0 += len(t); k1 += len(K)
        s['input'] = put(t[K][:, None], 'SCALAR'); s['output'] = put(y0[K] if path.get(si) != 'rotation' else y[K], A[s['output']]['type'])
j['accessors'] = na; j['bufferViews'] = nv; j['buffers'] = [{'byteLength': len(out)}]; s = json.dumps(j, separators=(',', ':')).encode(); s += b' ' * (-len(s) % 4)
while len(out) % 4: out.append(0)
open(D + 'machino_lite.glb', 'wb').write(struct.pack('<4sII', b'glTF', 2, 28 + len(s) + len(out)) + struct.pack('<II', len(s), 0x4E4F534A) + s + struct.pack('<II', len(out), 0x004E4942) + bytes(out)); print('keys', k0, '->', k1, 'MB', (28 + len(s) + len(out)) / 1e6)
