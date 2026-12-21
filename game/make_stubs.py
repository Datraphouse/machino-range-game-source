# guns.bin: one tiny "shell" GLB per gun (same nodes, names, transforms, materials; every mesh replaced by the 8 corners of its box).
# The game rigs all guns from these at start and streams the real <gun>.glb + maps when a gun is picked up.  Re-run after packing a gun: python make_stubs.py
import struct, json, os, re
D = 'dist/anim/'; ids = sorted(f[:-4] for f in os.listdir(D) if f.endswith('.glb') and os.path.exists(D + f[:-4] + '_upper_color.webp') and not f.startswith(('rls_', 'machino'))); out = []; idx = {}; off = 0
for g in ids:
    p = D + g + '.glb'
    if not os.path.exists(p): print('missing', g); continue
    f = open(p, 'rb'); h = f.read(20); n = struct.unpack('<I', h[12:16])[0]; j = json.loads(f.read(n)); A = j['accessors']; acc = []; b = bytearray(struct.pack('<4H', 0, 1, 2, 0)); bv = [{'buffer': 0, 'byteOffset': 0, 'byteLength': 6}]; acc.append({'bufferView': 0, 'componentType': 5123, 'count': 3, 'type': 'SCALAR'})
    for m in j['meshes']:
        for q in m['primitives']:
            a = A[q['attributes']['POSITION']]; lo, hi = a['min'], a['max']; o = len(b)
            for k in range(8): b += struct.pack('<3f', *[(hi if k >> i & 1 else lo)[i] for i in range(3)])
            bv.append({'buffer': 0, 'byteOffset': o, 'byteLength': 96}); acc.append({'bufferView': len(bv) - 1, 'componentType': 5126, 'count': 8, 'type': 'VEC3', 'min': lo, 'max': hi})
            q['attributes'] = {'POSITION': len(acc) - 1}; q['indices'] = 0
    j['accessors'] = acc; j['bufferViews'] = bv; j['buffers'] = [{'byteLength': len(b)}]
    for k in ('images', 'textures', 'samplers'): j.pop(k, None)
    s = json.dumps(j, separators=(',', ':')).encode(); s += b' ' * (-len(s) % 4); b += b'\0' * (-len(b) % 4)
    o = struct.pack('<4sII', b'glTF', 2, 28 + len(s) + len(b)) + struct.pack('<II', len(s), 0x4E4F534A) + s + struct.pack('<II', len(b), 0x004E4942) + bytes(b); idx[g] = [off, len(o)]; off += len(o); out.append(o)
h = json.dumps(idx, separators=(',', ':')).encode(); h += b' ' * (-len(h) % 4)
open(D + 'guns.bin', 'wb').write(struct.pack('<I', len(h)) + h + b''.join(out)); print(len(idx), 'guns', os.path.getsize(D + 'guns.bin') // 1000, 'KB')
