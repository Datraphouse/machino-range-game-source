# Conform a built gun's side silhouette to the traced reference, part region by part region, keeping all detail.
# Per region: rasterise the parts' side projection (x fwd, z up, mm, 0.5 mm/px), compare with the reference mask
# (renders/trace/<gid>_side_refmask.png) clipped to the same region, then remap every vertex
#   1) per column: model [zbot, ztop] -> ref [zbot, ztop]      2) per row: model [xback, xfront] -> ref [xback, xfront]
# Usage inside a build script, after O = build_all():
#   exec(open(os.path.join(<blender dir>, 'conform.py')).read()); conform(O, 'shotgun', REGIONS)
# REGIONS: list of (name, (x0, x1, z0, z1) mm, [object names] or None = objects whose side-bbox centre is inside)
import json as _cj, numpy as _np, bpy as _bpy
from mathutils import Matrix as _Mx, Vector as _Vc

def _load_png(path):
    im = _bpy.data.images.load(path, check_existing=False); w, h = im.size
    a = _np.empty(w * h * 4, _np.float32); im.pixels.foreach_get(a); _bpy.data.images.remove(im)
    return a.reshape(h, w, 4)[::-1]   # top row first (refmask is NOT mirrored; only the trace's side_modelmask is)
def _raster(tris, H, W):
    """tris: (n,3,2) pixel coords (col,row) -> bool mask"""
    m = _np.zeros((H, W), bool)
    for t in tris:
        c0, r0 = _np.floor(t.min(0)).astype(int); c1, r1 = _np.ceil(t.max(0)).astype(int)
        c0, r0 = max(c0, 0), max(r0, 0); c1, r1 = min(c1, W - 1), min(r1, H - 1)
        if c1 < c0 or r1 < r0: continue
        cc, rr = _np.meshgrid(_np.arange(c0, c1 + 1) + 0.5, _np.arange(r0, r1 + 1) + 0.5)
        (x0, y0), (x1, y1), (x2, y2) = t
        d = (y1 - y2) * (x0 - x2) + (x2 - x1) * (y0 - y2)
        if abs(d) < 1e-9: continue
        a = ((y1 - y2) * (cc - x2) + (x2 - x1) * (rr - y2)) / d; b = ((y2 - y0) * (cc - x2) + (x0 - x2) * (rr - y2)) / d
        m[r0:r1 + 1, c0:c1 + 1] |= (a >= -0.01) & (b >= -0.01) & (a + b <= 1.01)
    return m

def conform(O, gid, regions, passes=('z', 'x'), maxscale=1.6, smooth_mm=4.0, maxmove=18.0, log=print):
    root = os.path.dirname(os.path.dirname(os.path.abspath(__file__))) if '__file__' in globals() else ROOT
    tdir = os.path.join(root, 'renders', 'trace')
    cam = _cj.load(open(os.path.join(tdir, gid + '_cam.json')))['side']
    X0, Z1, PX = cam['x0'], cam['z1'], cam['px']
    REF = _load_png(os.path.join(tdir, gid + '_side_refmask.png'))[..., 0] > 0.5
    H, W = REF.shape
    _bpy.context.view_layer.update()
    objs = {n: o for n, o in O.items() if o and o.type == 'MESH'}
    def wverts(o):
        M = o.matrix_world; return [M @ v.co * 1000.0 for v in o.data.vertices]
    def centre(o):
        ws = wverts(o)
        if not ws: return None
        xs = [p.x for p in ws]; zs = [p.z for p in ws]
        return ((min(xs) + max(xs)) / 2, (min(zs) + max(zs)) / 2)
    taken = set(); groups = []
    for name, (rx0, rx1, rz0, rz1), names in regions:
        if names is None:
            names = [n for n, o in objs.items() if n not in taken and (c := centre(o)) and rx0 <= c[0] <= rx1 and rz0 <= c[1] <= rz1]
        names = [n for n in names if n in objs]; taken |= set(names)
        groups.append((name, (rx0, rx1, rz0, rz1), names))
    def rmask(names):
        tris = []
        for n in names:
            o = objs[n]; me = o.data; me.calc_loop_triangles()
            co = _np.empty(len(me.vertices) * 3, _np.float32); me.vertices.foreach_get('co', co); co = co.reshape(-1, 3)
            M = _np.array(o.matrix_world); co = (co @ M[:3, :3].T + M[:3, 3]) * 1000.0
            lt = _np.empty(len(me.loop_triangles) * 3, _np.int32); me.loop_triangles.foreach_get('vertices', lt); lt = lt.reshape(-1, 3)
            pc = _np.stack([(co[:, 0] - X0) / PX, (Z1 - co[:, 2]) / PX], 1)
            tris.append(pc[lt])
        return _raster(_np.concatenate(tris), H, W) if tris else _np.zeros((H, W), bool)
    def spans(m, axis):
        # axis 'z': per column -> (top z, bottom z); 'x': per row -> (back x, front x); NaN where empty
        if axis == 'z':
            any_ = m.any(0); top = _np.argmax(m, 0); bot = H - 1 - _np.argmax(m[::-1], 0)
            a = _np.where(any_, Z1 - (top + 0.5) * PX, _np.nan); b = _np.where(any_, Z1 - (bot + 0.5) * PX, _np.nan)
        else:
            any_ = m.any(1); lf = _np.argmax(m, 1); rt = W - 1 - _np.argmax(m[:, ::-1], 1)
            a = _np.where(any_, X0 + (lf + 0.5) * PX, _np.nan); b = _np.where(any_, X0 + (rt + 0.5) * PX, _np.nan)
        k = max(1, int(smooth_mm / PX))
        def sm(v):
            o = v.copy(); n = len(v)
            for i in range(n):
                w = v[max(0, i - k):i + k + 1]; w = w[~_np.isnan(w)]
                if len(w) and not _np.isnan(v[i]): o[i] = _np.median(w)
            return o
        return sm(a), sm(b)
    report = []
    for name, (rx0, rx1, rz0, rz1), names in groups:
        if not names: report.append((name, 'no parts')); continue
        clip = _np.zeros_like(REF)
        c0, c1 = int(max(0, (rx0 - X0) / PX)), int(min(W, (rx1 - X0) / PX)); r0, r1 = int(max(0, (Z1 - rz1) / PX)), int(min(H, (Z1 - rz0) / PX))
        clip[r0:r1, c0:c1] = True
        ref = REF & clip
        iou0 = None
        for ax in passes:
            mod = rmask(names) & clip
            if iou0 is None: iou0 = (mod & ref).sum() / max(1, (mod | ref).sum())
            ra, rb = spans(ref, ax); ma, mb = spans(mod, ax)
            for n in names:
                o = objs[n]; Mi = o.matrix_world.inverted(); me = o.data
                for v in me.vertices:
                    p = o.matrix_world @ v.co * 1000.0
                    if ax == 'z':
                        i = int((p.x - X0) / PX)
                        if not (0 <= i < W): continue
                        A, B, a, b = ra[i], rb[i], ma[i], mb[i]; q = p.z
                    else:
                        i = int((Z1 - p.z) / PX)
                        if not (0 <= i < H): continue
                        A, B, a, b = ra[i], rb[i], ma[i], mb[i]; q = p.x
                    if _np.isnan(A) or _np.isnan(a) or abs(a - b) < 2: continue
                    s = (A - B) / (a - b)
                    if not (1 / maxscale <= s <= maxscale): continue
                    q2 = B + (q - b) * s
                    q2 = q + max(-maxmove, min(maxmove, q2 - q))
                    w = min(p.x - rx0, rx1 - p.x, p.z - rz0, rz1 - p.z) / 10.0
                    if w <= 0: continue
                    q2 = q + min(w, 1.0) * (q2 - q)
                    if ax == 'z': p.z = q2
                    else: p.x = q2
                    v.co = Mi @ (p / 1000.0)
                me.update()
            _bpy.context.view_layer.update()
        mod = rmask(names) & clip
        report.append((name, len(names), round(float(iou0), 3), round(float((mod & ref).sum() / max(1, (mod | ref).sum())), 3)))
    for r in report: log('CONFORM', *r)
    return O

def contour(m):
    """Moore-neighbour trace of the largest 8-connected blob's outer boundary. m: bool HxW. returns list of (r,c)."""
    H, W = m.shape; p = _np.zeros((H + 2, W + 2), bool); p[1:-1, 1:-1] = m
    rs, cs = _np.nonzero(p)
    if not len(rs): return []
    i = _np.lexsort((cs, rs))[0]; start = (rs[i], cs[i])
    nb = [(-1, 0), (-1, 1), (0, 1), (1, 1), (1, 0), (1, -1), (0, -1), (-1, -1)]
    out = [start]; cur = start; d = 6
    for _ in range(4 * H * W):
        for k in range(8):
            dd = (d + k) % 8; r, c = cur[0] + nb[dd][0], cur[1] + nb[dd][1]
            if p[r, c]: cur = (r, c); d = (dd + 5) % 8; break
        else: break
        if cur == start: break
        out.append(cur)
    return [(r - 1, c - 1) for r, c in out]

def dp(pts, eps):
    pts = _np.asarray(pts, float)
    if len(pts) < 3: return pts
    a, b = pts[0], pts[-1]; ab = b - a; n = _np.hypot(*ab) or 1e-9
    d = _np.abs(ab[0] * (pts[:, 1] - a[1]) - ab[1] * (pts[:, 0] - a[0])) / n
    i = int(_np.argmax(d))
    if d[i] > eps: return _np.vstack([dp(pts[:i + 1], eps)[:-1], dp(pts[i:], eps)])
    return _np.vstack([a, b])

def largest(m):
    """keep the biggest 4-connected component (flood labelling)"""
    H, W = m.shape; lab = _np.zeros(m.shape, _np.int32); best, bn, k = 0, 0, 0
    for r0, c0 in zip(*_np.nonzero(m)):
        if lab[r0, c0]: continue
        k += 1; st = [(r0, c0)]; lab[r0, c0] = k; n = 0
        while st:
            r, c = st.pop(); n += 1
            for rr, cc in ((r + 1, c), (r - 1, c), (r, c + 1), (r, c - 1)):
                if 0 <= rr < H and 0 <= cc < W and m[rr, cc] and not lab[rr, cc]: lab[rr, cc] = k; st.append((rr, cc))
        if n > bn: best, bn = k, n
    return lab == best


def _holes(blob, extra_bg=None, minpx=120):
    inv = ~blob if extra_bg is None else (~blob | extra_bg)
    rs, cs = _np.nonzero(blob); r0, r1, c0, c1 = rs.min(), rs.max(), cs.min(), cs.max()
    sub = inv[r0:r1 + 1, c0:c1 + 1]; lab = _np.zeros(sub.shape, _np.int32); k = 0; out = []
    for a, b in zip(*_np.nonzero(sub)):
        if lab[a, b]: continue
        k += 1; st = [(a, b)]; lab[a, b] = k; cells = []; edge = False
        while st:
            r, c = st.pop(); cells.append((r, c))
            if r in (0, sub.shape[0] - 1) or c in (0, sub.shape[1] - 1): edge = True
            for rr, cc in ((r + 1, c), (r - 1, c), (r, c + 1), (r, c - 1)):
                if 0 <= rr < sub.shape[0] and 0 <= cc < sub.shape[1] and sub[rr, cc] and not lab[rr, cc]: lab[rr, cc] = k; st.append((rr, cc))
        if not edge and len(cells) > minpx:
            hm = _np.zeros(blob.shape, bool); cl = _np.array(cells); hm[cl[:, 0] + r0, cl[:, 1] + c0] = True; out.append(hm)
    return out

def rebuild(O, gid, name, rect, main, hw=None, bev=2.5, eps=1.2, trim=True, log=print, white_holes=True):
    """Replace the side shape of O[main] by the traced reference outline (+ through-holes) inside rect (mm)."""
    root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    tdir = os.path.join(root, 'renders', 'trace')
    cam = _cj.load(open(os.path.join(tdir, gid + '_cam.json')))['side']; X0, Z1, PX = cam['x0'], cam['z1'], cam['px']
    REF = _load_png(os.path.join(tdir, gid + '_side_refmask.png'))[..., 0] > 0.5
    RGB = _load_png(os.path.join(tdir, gid + '_side_ref.png'))[..., :3]
    WHITE = (RGB.min(2) > 0.84) & (RGB.max(2) - RGB.min(2) < 0.09)
    H, W = REF.shape; rx0, rx1, rz0, rz1 = rect
    clip = _np.zeros_like(REF); clip[int(max(0, (Z1 - rz1) / PX)):int(min(H, (Z1 - rz0) / PX)), int(max(0, (rx0 - X0) / PX)):int(min(W, (rx1 - X0) / PX))] = True
    blob = largest(REF & clip)
    tomm = lambda rc: (X0 + (rc[1] + 0.5) * PX, Z1 - (rc[0] + 0.5) * PX)
    def loop(m):
        pts = [tomm(rc) for rc in dp(contour(m), eps / PX)]
        a = sum(pts[i][0] * pts[i - 1][1] - pts[i - 1][0] * pts[i][1] for i in range(len(pts)))
        return pts if a < 0 else pts[::-1]
    outer = loop(blob)
    holes = [loop(h) for h in _holes(blob, WHITE if white_holes else None)]
    ob = O[main]; _bpy.context.view_layer.update()
    Mw = ob.matrix_world.copy(); Mi = Mw.inverted()
    ys = [(Mw @ v.co).y * 1000 for v in ob.data.vertices]
    if hw is None: hw = max(4.0, (max(ys) - min(ys)) / 2 * 0.92)
    yc = (max(ys) + min(ys)) / 2
    sh = prism(name + '_shell', smooth([(x, z, 0) for x, z in outer], 1), 'Y', yc - hw, yc + hw)
    cs = [prism('c', smooth([(x, z, 0) for x, z in h], 1), 'Y', yc - hw - 30, yc + hw + 30) for h in holes]
    if cs: cut(sh, *cs)
    bevel(sh, bev, 3, 40)
    if ob.data.materials: sh.data.materials.append(ob.data.materials[0])
    # bring the shell into the part's local space (mm -> m)
    for v in sh.data.vertices: v.co = Mi @ (v.co / 1000.0)
    sh.matrix_world = Mw
    if trim:   # trim the old part to the reference silhouette (keeps its details where they fit)
        def mcut(c, op):
            for v in c.data.vertices: v.co = v.co / 1000.0
            m = ob.modifiers.new('b', 'BOOLEAN'); m.operation = op; m.object = c; m.solver = 'EXACT'
            bake_mods(ob); _bpy.data.objects.remove(c)
        Y0, Y1 = min(ys) - 3, max(ys) + 3
        mcut(prism('trim', outer, 'Y', Y0, Y1), 'INTERSECT')
        for h in holes: mcut(prism('c', h, 'Y', Y0, Y1), 'DIFFERENCE')
    j = join(ob.name, [ob, sh]); O[main] = j
    log('REBUILD', name, main, len(outer), 'pts', len(holes), 'holes', 'hw', round(hw, 1))
    return O
