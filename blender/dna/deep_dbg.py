# Deep form study of one D2 weapon (NUMBERS ONLY - nothing is copied or saved from the reference file).
# blender -b --factory-startup --disable-autoexec <gun.blend> --python deep_study.py -- <out.json> <rarity>
# Measures what makes a gun NOT a slab:
#  sections  : 60 cross-sections along the length -> width/height profile, fill ratio (1.0 = box slab), chamfer corners,
#              separate islands (layered parts / gaps), width steps
#  side map  : 1.5 mm ray grid from the side -> depth layers, step sizes, flat fraction, surface-change rhythm per 100 mm,
#              through-openings (holes you can see through)
#  top map   : same from above -> top-face crown / slope
#  normals   : area share of flat / soft-bevel / 45-chamfer / curved surfaces
#  parts     : per mesh part: role, bbox, share of length, its own width vs body width, tris
import bpy, sys, json, math
import numpy as np
from mathutils import Vector

argv = sys.argv[sys.argv.index('--') + 1:]
OUT, RAR = argv[0], argv[1]
ROLES = [('glass', ['glass', 'lens']), ('reticle', ['reticle', 'reticule']), ('counter', ['ammo counter', 'ammo bar', 'display', 'light', 'screen']),
         ('decal', ['decal']), ('mag', ['magazine', 'mag', 'ammo', 'cartridge', 'drum']), ('cylinder', ['cylinder']),
         ('scope', ['scope', 'sight', 'red dot', 'hcs', 'ors', 'raptor', 'thermal', 'spo-']), ('stock', ['stock', 'butt']),
         ('barrel', ['barrel', 'muzzle', 'front', 'handguard']), ('grip', ['grip']), ('body', ['main', 'body', 'frame', 'receiver', 'top', 'middle', 'base', 'reciever'])]
def role(name, mats):
    s = (' '.join(mats) + ' ' + name).lower()
    for r, keys in ROLES:
        if any(k in s for k in keys): return r
    return 'other'

def wb(o):
    lo = Vector((1e9,) * 3); hi = -lo
    for c in o.bound_box:
        w = o.matrix_world @ Vector(c); lo = Vector(map(min, lo, w)); hi = Vector(map(max, hi, w))
    return lo, hi
dg = bpy.context.evaluated_depsgraph_get()
keep = []
for o in bpy.data.objects:
    if o.type != 'MESH': continue
    lo, hi = wb(o); d = hi - lo
    if o.hide_render or o.name.lower().startswith(('plane', 'background', 'floor', 'pedestal')) or max(d) > 1.9 or len(o.data.polygons) < 2 or (RAR == 'ours' and o.parent is None):
        o.hide_viewport = True; o.hide_set(True); continue
    keep.append(o)
dg.update()
# triangles in world space
T, owner = [], []
for i, o in enumerate(keep):
    ev = o.evaluated_get(dg); me = ev.to_mesh(); me.calc_loop_triangles(); mw = o.matrix_world
    co = np.array([tuple(mw @ v.co) for v in me.vertices], dtype=np.float64)
    tri = np.array([tuple(t.vertices) for t in me.loop_triangles], dtype=np.int64)
    if len(tri): T.append(co[tri]); owner += [i] * len(tri)
    ev.to_mesh_clear()
T = np.concatenate(T); owner = np.array(owner)
lo, hi = T.reshape(-1, 3).min(0), T.reshape(-1, 3).max(0); D = hi - lo
LA = 0 if D[0] > D[1] else 1; WA = 1 - LA            # long / width axes, Z up
L = D[LA]; Wmax = D[WA]; H = D[2]
# muzzle end: the end with the smaller section area over its last 10%
def endarea(sgn):
    s = (T[..., LA].mean(1) - lo[LA]) / L
    m = (s > 0.9) if sgn > 0 else (s < 0.1)
    return m.sum()
fwd = 1 if endarea(1) < endarea(-1) else -1           # +1 = muzzle at max of long axis
def u_of(x): return (x - lo[LA]) / L if fwd > 0 else (hi[LA] - x) / L   # 0 = butt/rear, 1 = muzzle

# ---------- normals ----------
e1 = T[:, 1] - T[:, 0]; e2 = T[:, 2] - T[:, 0]; n = np.cross(e1, e2); A = np.linalg.norm(n, axis=1) * 0.5
ok = A > 1e-12; nn = n[ok] / (2 * A[ok, None]); Aw = A[ok]
ax = np.abs(nn).max(1); ang = np.degrees(np.arccos(np.clip(ax, 0, 1)))   # angle to nearest principal axis
cls = {'flat_lt5': float(Aw[ang < 5].sum()), 'soft_5_25': float(Aw[(ang >= 5) & (ang < 25)].sum()),
       'chamfer_25_50': float(Aw[(ang >= 25) & (ang <= 54.8)].sum())}
tot = float(Aw.sum()); cls = {k: round(v / tot, 3) for k, v in cls.items()}
# split curved vs planar chamfer is not separable by angle alone: use normal variance of neighbours via coarse binning
hist = np.histogram(ang, bins=[0, 2, 5, 10, 15, 20, 25, 30, 35, 40, 45, 50, 55], weights=Aw)[0] / tot
# which axis each flat face faces (side / top-bottom / front-back)
dom = np.abs(nn).argmax(1); flat = ang < 5
face_share = {'side': float(Aw[flat & (dom == WA)].sum() / tot), 'topbot': float(Aw[flat & (dom == 2)].sum() / tot),
              'ends': float(Aw[flat & (dom == LA)].sum() / tot)}

# ---------- cross sections ----------
def section(x):
    d = T[..., LA] - x; s = np.sign(d)
    pts = []
    for a, b in ((0, 1), (1, 2), (2, 0)):
        m = s[:, a] * s[:, b] < 0
        if not m.any(): continue
        t = d[m, a] / (d[m, a] - d[m, b]); P = T[m, a] + (T[m, b] - T[m, a]) * t[:, None]
        pts.append(P[:, [WA, 2]])
    return np.concatenate(pts) if pts else np.zeros((0, 2))
def hull(P):
    P = sorted(set(map(tuple, np.round(P, 5))))
    if len(P) < 3: return P
    cr = lambda o, a, b: (a[0] - o[0]) * (b[1] - o[1]) - (a[1] - o[1]) * (b[0] - o[0])
    lo_, up_ = [], []
    for p in P:
        while len(lo_) >= 2 and cr(lo_[-2], lo_[-1], p) <= 0: lo_.pop()
        lo_.append(p)
    for p in reversed(P):
        while len(up_) >= 2 and cr(up_[-2], up_[-1], p) <= 0: up_.pop()
        up_.append(p)
    return lo_[:-1] + up_[:-1]
def islands(P, g=0.002):
    if not len(P): return 0
    q = set(map(tuple, np.floor(P / g).astype(int))); seen = set(); k = 0
    for c in q:
        if c in seen: continue
        k += 1; st = [c]; seen.add(c)
        while st:
            a = st.pop()
            for dx in (-1, 0, 1):
                for dy in (-1, 0, 1):
                    b = (a[0] + dx, a[1] + dy)
                    if b in q and b not in seen: seen.add(b); st.append(b)
    return k
SEC = []
for i in range(60):
    u = (i + 0.5) / 60; x = lo[LA] + (u if fwd > 0 else 1 - u) * L
    P = section(x)
    if len(P) < 6: SEC.append(None); continue
    w = float(P[:, 0].max() - P[:, 0].min()); h = float(P[:, 1].max() - P[:, 1].min())
    Hh = hull(P); area = 0.0; ch = [];
    for j in range(len(Hh)):
        a, b = Hh[j], Hh[(j + 1) % len(Hh)]; area += a[0] * b[1] - b[0] * a[1]
        dx, dy = b[0] - a[0], b[1] - a[1]; ln = math.hypot(dx, dy)
        an = math.degrees(math.atan2(abs(dy), abs(dx)))
        if ln > 0.002 and 18 < an < 72: ch.append(ln)
    area = abs(area) / 2
    # upper half width (crown/taper of the top): width at 85% height vs 50% height
    zt = P[:, 1].min() + 0.85 * h; zm = P[:, 1].min() + 0.5 * h
    def wat(z, tol=0.004):
        m = np.abs(P[:, 1] - z) < tol
        return float(P[m, 0].max() - P[m, 0].min()) if m.sum() > 1 else None
    SEC.append({'u': round(u, 3), 'w': round(w * 1000, 1), 'h': round(h * 1000, 1), 'zlo': round(float(P[:, 1].min()) * 1000, 1),
                'fill': round(area / max(w * h, 1e-9), 3), 'chamfers': len(ch), 'chamfer_mm': round(float(np.median(ch)) * 1000, 1) if ch else 0,
                'islands': islands(P), 'w85': round((wat(zt) or 0) * 1000, 1), 'w50': round((wat(zm) or 0) * 1000, 1)})

# ---------- ray maps ----------
scn = bpy.context.scene
def raymap(axis_dir, g=0.0015):
    # cast along -axis_dir from outside; grid over the other two axes; returns hit coordinate along axis (nan = miss)
    if axis_dir == 'side':
        A1, A2, AD = LA, 2, WA
    else:
        A1, A2, AD = LA, WA, 2
    n1 = int(D[A1] / g) + 1; n2 = int(D[A2] / g) + 1
    M = np.full((n2, n1), np.nan)
    start = hi[AD] + 0.05
    for j in range(n2):
        for i in range(n1):
            o = [0, 0, 0]; o[A1] = lo[A1] + i * g; o[A2] = lo[A2] + j * g; o[AD] = start
            dv = [0, 0, 0]; dv[AD] = -1
            r = scn.ray_cast(dg, Vector(o), Vector(dv), distance=D[AD] + 0.1)
            if r[0]: M[j, i] = r[1][AD]
    return M
def fill_holes(M):
    hitm = ~np.isnan(M); h, w = hitm.shape
    outside = np.zeros_like(hitm); st = [(j, i) for j in range(h) for i in (0, w - 1)] + [(j, i) for i in range(w) for j in (0, h - 1)]
    st = [p for p in st if not hitm[p]]
    for p in st: outside[p] = True
    while st:
        j, i = st.pop()
        for a, b in ((j + 1, i), (j - 1, i), (j, i + 1), (j, i - 1)):
            if 0 <= a < h and 0 <= b < w and not hitm[a, b] and not outside[a, b]: outside[a, b] = True; st.append((a, b))
    holes = (~hitm) & (~outside)
    # count hole blobs >= 4 px
    lab = np.zeros_like(holes, dtype=int); k = 0; sizes = []
    for j in range(h):
        for i in range(w):
            if holes[j, i] and not lab[j, i]:
                k += 1; st = [(j, i)]; lab[j, i] = k; c = 0
                while st:
                    a, b = st.pop(); c += 1
                    for p in ((a + 1, b), (a - 1, b), (a, b + 1), (a, b - 1)):
                        if 0 <= p[0] < h and 0 <= p[1] < w and holes[p] and not lab[p]: lab[p] = k; st.append(p)
                sizes.append(c)
    return holes, [s for s in sizes if s >= 4]
G = 0.0015
S = raymap('side', G)
hit = ~np.isnan(S); depth = (hi[WA] - S)                           # 0 = outermost surface
dv = depth[hit] * 1000
# depth layers: 1 mm bins with >= 2% of side area
hb = np.bincount(np.clip(dv.astype(int), 0, 60), minlength=61) / max(len(dv), 1)
layers = [i for i in range(61) if hb[i] >= 0.02]
# surface changes along rows (rhythm): |d depth| > 1.5 mm, per 100 mm of length
chg = []
for j in range(S.shape[0]):
    row = depth[j]; m = ~np.isnan(row)
    if m.sum() < 30: continue
    r = row[m]; c = (np.abs(np.diff(r)) > 0.0015).sum()
    chg.append(c / (m.sum() * G / 0.1))
holes, hs = fill_holes(S)
sil = hit | holes
import numpy as _n
_img=_n.zeros(hit.shape+(3,),dtype=_n.uint8); _img[hit]=(120,120,120); _img[holes]=(255,0,0)
_n.save('C:/Users/USER/AppData/Local/Temp/claude/s/830798825371/scratchpad/holes.npy', _img)
# flat fraction: share of side area within 1 mm of the most common depth
mode = int(np.argmax(hb)); flatfrac = float(hb[max(0, mode - 1):mode + 2].sum())
# plate step sizes: gaps between consecutive significant layers
steps = [b - a for a, b in zip(layers, layers[1:])]
# along-length depth profile at 5 heights (shows stepping)
prof = []
for f in (0.2, 0.4, 0.6, 0.8):
    j = int(f * (S.shape[0] - 1)); row = depth[j]
    prof.append([None if np.isnan(v) else round(float(v) * 1000, 1) for v in row[::max(1, int(0.01 / G))]])
Tm = raymap('top', G); th = ~np.isnan(Tm)
topz = (hi[2] - Tm)
tz = topz[th] * 1000
# depth measured below the top of the main mass: ignore the highest 2% of top-view area (thin sight cards/posts)
if len(tz): tz = np.clip(tz - np.percentile(tz, 2), 0, None)
tb = np.bincount(np.clip(tz.astype(int), 0, 120), minlength=121) / max(len(tz), 1)
top_layers = [i for i in range(121) if tb[i] >= 0.02]

# ---------- parts ----------
parts = []
bodyW = float(np.median([s['w'] for s in SEC if s])) if any(SEC) else 0
for i, o in enumerate(keep):
    m = owner == i
    if not m.any(): continue
    P = T[m].reshape(-1, 3); a, b = P.min(0), P.max(0)
    u0, u1 = sorted((u_of(a[LA]), u_of(b[LA])))
    mats = [s.material.name for s in o.material_slots if s.material]
    parts.append({'name': o.name, 'role': role(o.name, mats), 'mats': mats[:4], 'tris': int(m.sum()),
                  'u0': round(u0, 3), 'u1': round(u1, 3), 'w_mm': round(float(b[WA] - a[WA]) * 1000, 1),
                  'h_mm': round(float(b[2] - a[2]) * 1000, 1), 'z0': round(float(a[2] - lo[2]) * 1000, 1), 'z1': round(float(b[2] - lo[2]) * 1000, 1)})
mats_all = {}
for i, o in enumerate(keep):
    for s in o.material_slots:
        if s.material: mats_all[s.material.name] = mats_all.get(s.material.name, 0) + int((owner == i).sum())

ws = [s['w'] for s in SEC if s]
wsteps = sum(1 for a, b in zip(ws, ws[1:]) if abs(a - b) > 3)
res = {'rarity': RAR, 'file': bpy.data.filepath, 'L_mm': round(L * 1000, 1), 'H_mm': round(H * 1000, 1), 'W_mm': round(Wmax * 1000, 1),
       'tris': int(len(T)), 'n_parts': len(parts),
       'normals': cls, 'normal_hist_0_55': [round(float(x), 3) for x in hist], 'flat_faces_by_dir': {k: round(v, 3) for k, v in face_share.items()},
       'sections': SEC, 'width_steps_gt3mm': wsteps, 'body_w_median': bodyW,
       'side': {'layers_mm': layers, 'steps_mm': steps, 'flat_frac': round(flatfrac, 3), 'changes_per_100mm': round(float(np.median(chg)) if chg else 0, 2),
                'holes': len(hs), 'hole_area_frac': round(float(sum(hs)) / max(int(sil.sum()), 1), 3), 'max_depth_mm': round(float(np.nanmax(dv)) if len(dv) else 0, 1),
                'profiles': prof},
       'top': {'layers_mm': top_layers},
       'parts': parts, 'materials_tris': mats_all}
json.dump(res, open(OUT, 'w'), indent=0)
np.save(OUT.replace('.json', '_side.npy'), np.where(np.isnan(depth), -1, depth).astype(np.float32))
print('OK', OUT, res['L_mm'], len(parts))
