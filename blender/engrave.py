# engrave.py - surface-conforming engraving. exec AFTER rmp_parts' header (needs snap2, V3, X, Z, mat, mk, M, GP).
# line() now draws a true straight-cornered polyline and remembers its points; snap2()/conform_glow() re-lay it on the
# real surface by raycast, and DROP any stretch with no surface under it (through-holes, past an edge), so it can never hang in air.
from mathutils.bvhtree import BVHTree as _BVH
ENG = {'kept': 0.0, 'cut': 0.0}
def _ptube(ws, r, m, sides=5, name='ln'):
    ws = [w for i, w in enumerate(ws) if i == 0 or (w - ws[i - 1]).length > 1e-3]
    if len(ws) < 2: return None
    bm = bmesh.new(); prev = None; n = len(ws); closed = (ws[0] - ws[-1]).length < 1e-2
    for i, w in enumerate(ws):
        a = ws[i] - ws[i - 1] if i else (ws[0] - ws[-2] if closed else ws[1] - ws[0])
        b = ws[i + 1] - ws[i] if i < n - 1 else (ws[1] - ws[0] if closed else ws[-1] - ws[-2])
        a = a.normalized(); b = b.normalized(); T = a + b; T = T.normalized() if T.length > 0.2 else b
        N1 = Vector((0, 1, 0)); N1 = N1 - T * N1.dot(T); N1 = N1.normalized() if N1.length > 1e-3 else Vector((0, 0, 1)); N2 = T.cross(N1)
        k = min(1.8, 1.0 / max(0.4, T.dot(b)))
        rg = [bm.verts.new(w + r * (math.cos(2 * math.pi * j / sides) * N1 + k * math.sin(2 * math.pi * j / sides) * N2)) for j in range(sides)]
        if prev:
            for j in range(sides): bm.faces.new((prev[j], prev[(j + 1) % sides], rg[(j + 1) % sides], rg[j]))
        else: bm.faces.new(rg[::-1])
        prev = rg
    bm.faces.new(prev); bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    return mat(mk(name, bm), m)
LN = {}
def line(pts, y, m, rr=0.45):
    o = _ptube([V3(u, v, y) for u, v in pts], rr, m)
    if abs(y) < 5: return o                                         # centre-line parts (sling rings) are solid, not engraving
    o['eng'] = str(len(LN)); LN[len(LN)] = ([V3(u, v, y) for u, v in pts], y, m, rr); return o
def spiral(cu, cv, r0, turns, sgn, y, m, rr=0.9, flip=1):
    N = int(turns * 14); return line([(cu + r0 * (1 - i / N * 0.85) * math.cos(flip * i / 14 * 6.2832), cv + r0 * (1 - i / N * 0.85) * math.sin(flip * i / 14 * 6.2832)) for i in range(N + 1)], y, m, rr)
def ring(cu, cv, r, y, m, rr=0.5, n=32):
    return line([(cu + r * math.cos(i * 2 * math.pi / n), cv + r * math.sin(i * 2 * math.pi / n)) for i in range(n + 1)], y, m, rr)
def _rdp(p, eps):
    if len(p) < 3: return p
    a, b = p[0], p[-1]; d = b - a; L = d.length; bi, bd = 0, 0
    for i in range(1, len(p) - 1):
        e = (p[i] - a).length if L < 1e-6 else (p[i] - a).cross(d).length / L
        if e > bd: bi, bd = i, e
    return [a, b] if bd < eps else _rdp(p[:bi + 1], eps)[:-1] + _rdp(p[bi:], eps)
def _tree(objs):
    bpy.context.view_layer.update(); bm = bmesh.new()
    for o in objs:
        me = o.data.copy(); me.transform(o.matrix_world); bm.from_mesh(me); bpy.data.meshes.remove(me)
    t = _BVH.FromBMesh(bm); bm.free(); return t
_join_old = join
def join(name, objs):                                              # joining engraved strokes (runes) keeps every stroke's path
    objs = [o for o in objs if o]; ids = [o['eng'] for o in objs if 'eng' in o]; full = len(ids) == len(objs)
    r = _join_old(name, objs)
    if r is not None and ids:
        if full: r['eng'] = ','.join(ids)
        elif 'eng' in r: del r['eng']
    return r
def conform(o, tree, **k):
    out = []
    for i in o['eng'].split(','): out += _conform1(LN[int(i)], tree, **k)
    bpy.data.objects.remove(o); return out
def _conform1(rec, tree, tol=12.0, step=1.2, jump=2.0):
    pts, y, m, rr = rec; sgn = 1 if y > 0 else -1; runs = [[]]
    for a, b in zip(pts, pts[1:]):
        n = max(4, int((b - a).length / step))
        for i in range(n + (1 if b is pts[-1] else 0)):
            w = a.lerp(b, i / n); h = tree.ray_cast(Vector((w.x, sgn * 400.0, w.z)), Vector((0, -sgn, 0)), 400.0)
            ok = h[0] is not None and abs(h[0].y - y) <= tol
            if not ok:
                ENG['cut'] += step
                if runs[-1]: runs.append([])
                continue
            q = Vector((w.x, h[0].y + sgn * rr * 0.35, w.z))
            if runs[-1] and abs(runs[-1][-1].y - q.y) > jump: runs.append([])
            runs[-1].append(q); ENG['kept'] += step
    return [t for t in (_ptube(_rdp(r, 0.07), rr, m) for r in runs if len(r) > 2) if t]
_snap_old = snap2
def snap2(p, maxt=1.9, emb=0.25):
    p = [o for o in p if o]; ln = [o for o in p if 'eng' in o]; rest = _snap_old([o for o in p if 'eng' not in o], maxt, emb); t = _tree(rest); out = list(rest)
    for o in ln: out += conform(o, t)
    return out
def conform_glow(O):
    t = _tree([o for n, o in O.items() if not n.startswith('Glow') and o]); new = []
    for o in GP: new += conform(o, t) if 'eng' in o else [o]
    GP[:] = new; print('ENGRAVE kept_mm=%.0f dropped_mm=%.0f' % (ENG['kept'], ENG['cut']))
