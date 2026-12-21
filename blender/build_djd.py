# DRAGONIC JADE - Mythic jade pump shotgun (showcase detail kit). Ref: Mythic Grade/Dragonic Jade.jpg (3/4 side, de-sheared 0.08,
# grid refs/myth/djd_grid.png, 0.74 mm/px, bore V 230, muzzle left). Parts: barrel + crown; two ported carbon heat shields (gold-ringed
# holes lit green, gold trims), stamped bracket, gold + green pipes; mag tube with green ring + gold cap, gold barrel band; ribbed red pump
# with ornate gold caps + green strip (RecoilSlide); red engraved receiver with gold filigree panels, green-lit chamber window with a
# spinning jade shell drum (SpinCore), CAUSTIC BLOODSPATTER stamp, green side slit, screws, safety lever, gold rail, gold hammer scroll;
# ornate red-dot with hood + green lens + holo screen; black grip with knurl + gold; trigger + guard; carbon stock with gold trim lines,
# scrolls, red panels, gold band + butt pad, sling loop.
import os, math, random
import bpy, bmesh
from mathutils import Vector, Matrix
GID, ASSETS, GLB = 'djd', 'assets_leg_djd', 'djd.glb'
_d = os.path.dirname(os.path.abspath(__file__))
exec(open(os.path.join(_d, 'leg_common.py'), encoding='utf8').read())
PX0, PY0, MMPX = 0, 230, 0.74
C0 = (-0.50, 0, -0.05)
def rel(dx, dy, dz): return (C0[0] + dx * 1.25, C0[1] + dy * 1.25, C0[2] + dz * 1.25)
SHOTS = {'side': (rel(0.0, 2.0, 0.0), C0), 'hero': (rel(1.1, 1.3, 0.45), C0),
         'q_front_hi': (rel(1.1, 0.9, 0.7), C0), 'q_rear_hi': (rel(-1.1, 0.9, 0.7), C0),
         'q_front_low': (rel(1.1, -1.0, -0.38), C0), 'q_rear_right': (rel(-1.1, -1.1, 0.38), C0),
         'front': (rel(2.0, 0.0, 0.0), C0), 'rear': (rel(-2.0, 0.0, 0.0), C0),
         'top': (rel(0.0, 0.001, 2.0), C0), 'under': (rel(0.0, 0.001, -2.0), C0),
         'zrcv': ((-0.50, 0.36, 0.10), (-0.58, 0, 0.0)), 'zfront': ((0.02, 0.40, 0.08), (-0.18, 0, -0.02)), 'zrear': ((-0.80, -0.42, 0.06), (-0.88, 0, -0.08))}
GROUPS = {'upper': ['Barrel', 'Shield', 'Optic', 'GlowVents', 'GlowLens', 'SpinCore'], 'lower': ['Receiver', 'RecoilSlide', 'MagTube', 'Trigger', 'Guard'], 'attach': ['Stock', 'Grip']}
exec(open(os.path.join(_d, 'fcb_helpers.txt'), encoding='utf8').read())
exec(open(os.path.join(_d, 'leg_detail.py'), encoding='utf8').read())
_src = open(os.path.join(_d, 'form3d.py'), encoding='utf8').read()
_i = _src.index('def pocket'); _j = _src.index('def gear_badge')
exec(_src[_i:_j].replace('for k in range(8):', 'for k in range(2):').replace('t = k / 8', 't = k / 2'))
random.seed(6131)

def materials():
    base_materials()
    M['cf'] = wornH('djd_cf', '#141518', '#24262a', metal=0.3, rough=0.28, wear='#4c4c56', edge=1.0, scratch=0.5, dirt=0.4, seed=61311)
    M['red'] = wornH('djd_red', '#6a0c12', '#4a060a', metal=0.8, rough=0.2, wear='#c03038', edge=1.2, scratch=0.6, dirt=0.4, seed=61312)
    M['gld'] = wornH('djd_gld', '#c49a4c', '#9a742e', metal=1.0, rough=0.22, wear='#f6dc9c', edge=1.5, scratch=0.6, dirt=0.5, seed=61313)
    M['blk'] = wornH('djd_blk', '#101014', '#1a1a20', metal=0.5, rough=0.3, wear='#4a4a52', edge=1.2, scratch=0.6, seed=61314)
    M['grp'] = wornH('djd_grp', '#0e0e14', '#181822', metal=0.2, rough=0.5, wear='#40404c', edge=1.2, seed=61315)
    M['stl'] = M['gld']; M['scl'] = M['blk']; M['gun'] = M['blk']
    energy('lens', '#0c3a1a', 1.0); energy('vg', '#30ff60', 3.0); energy('cy', '#20c048', 2.0); energy('tp', '#a0ffb8', 3.0)

GL = []; GP = []
def J(name, parts):
    keep = []
    for o in parts:
        if o is None: continue
        m = o.data.materials[0] if o.data.materials else None
        (GL if m == M['lens'] else GP if m in (M['vg'], M['cy'], M['tp']) else keep).append(o)
    return join(name, keep)
def PL(pts, sgn, d, m, t=1.0, ch=0.4): return mat(bevel(cprism('pl', cp(pts, 2), t, ch, sgn * d), 0.12, 1), m)
def V3(u, v, y): return Vector((X(u), y, Z(v)))
def line(pts, y, m, rr=0.45): return mat(tube_path('ln', [V3(u, v, y) for u, v in pts], rr, m, 4), m)
def rotX(o, a, zc, yc=0.0):
    o.data.transform(Matrix.Translation((0, yc, zc)) @ Matrix.Rotation(a, 4, 'X') @ Matrix.Translation((0, -yc, -zc))); return o
def text_plate(txt, ux, vy, size_px, sgn, d, m, ext=0.15):
    cu = bpy.data.curves.new('tx', 'FONT'); cu.body = txt; cu.size = size_px * MMPX; cu.extrude = ext; cu.align_x = 'CENTER'; cu.align_y = 'CENTER'
    ob = bpy.data.objects.new('tx', cu); bpy.context.scene.collection.objects.link(ob)
    ob.rotation_euler = (math.pi / 2, 0, math.pi if sgn > 0 else 0); ob.location = (X(ux), sgn * d, Z(vy))
    dg = bpy.context.evaluated_depsgraph_get(); me = bpy.data.meshes.new_from_object(ob.evaluated_get(dg)); me.transform(ob.matrix_world)
    bpy.data.objects.remove(ob); bpy.data.curves.remove(cu)
    o = bpy.data.objects.new('tx', me); bpy.context.scene.collection.objects.link(o)
    return mat(o, m)
def blob(name, u, v, y, rx, ry, rz, m, seg=12, rot=0.0):
    bm = bmesh.new(); bmesh.ops.create_uvsphere(bm, u_segments=seg, v_segments=max(6, seg * 2 // 3), radius=1.0)
    c, s_ = math.cos(rot), math.sin(rot)
    for vt in bm.verts:
        x, yy_, z = vt.co.x * rx, vt.co.y * ry, vt.co.z * rz
        vt.co = Vector((X(u) + x * c - z * s_, y + yy_, Z(v) + x * s_ + z * c))
    return mat(mk(name, bm), m)
def zap(u0, u1, v, amp, y, seed, r=0.7, n=14):
    random.seed(seed); pts = [V3(u0 + (u1 - u0) * i / n, v + (random.uniform(-amp, amp) if 0 < i < n else 0), y) for i in range(n + 1)]
    GP.append(mat(tube_path('zp', pts, r, M['vg'], 6), M['vg']))
def lightning(box, y, seed, n=5, r=0.6):
    """branching void lightning across a panel box (u0, v0, u1, v1)"""
    random.seed(seed); u0, v0, u1, v1 = box
    for k in range(n):
        a = (random.uniform(u0, u1), random.uniform(v0, v1)); pts = [a]
        for i in range(7):
            pu, pv = pts[-1]; pts.append((min(max(pu + random.uniform(8, 18) * (1 if k % 2 else -1), u0 + 2), u1 - 2), min(max(pv + random.uniform(-7, 7), v0 + 2), v1 - 2)))
        GP.append(mat(tube_path('lt', [V3(u, v, y) for u, v in pts], r, M['vg'], 5), M['vg']))
        bu, bv = pts[3]; br = [(bu, bv), (bu + random.uniform(-10, 10), min(max(bv + random.uniform(-10, 10), v0 + 2), v1 - 2))]
        GP.append(mat(tube_path('lb', [V3(u, v, y) for u, v in br], r * 0.7, M['vg'], 5), M['vg']))

def bez(p0, p1, p2, n=6): return [p0 * (1 - t) ** 2 + p1 * 2 * (1 - t) * t + p2 * t * t for t in [i / n for i in range(n + 1)]]
def horn(pts, r0, m, flat=0.5, sides=6, r1=0.15):
    """curved tapered blade spike along a 3D path (mm); flattened across the bend plane"""
    bm = bmesh.new(); rings = []; n = len(pts)
    for i, p in enumerate(pts):
        t = i / (n - 1); r = r0 * (1 - t) ** 0.85 + r1 * t
        d = (pts[min(i + 1, n - 1)] - pts[max(i - 1, 0)]).normalized()
        a = Vector((0, 1, 0)) if abs(d.y) < 0.8 else Vector((1, 0, 0))
        s1 = (a - d * a.dot(d)).normalized(); s2 = d.cross(s1).normalized()
        rings.append([bm.verts.new(p + s1 * (r * flat * math.cos(2 * math.pi * k / sides)) + s2 * (r * math.sin(2 * math.pi * k / sides))) for k in range(sides)])
    for i in range(n - 1):
        for k in range(sides):
            k2 = (k + 1) % sides; bm.faces.new((rings[i][k], rings[i][k2], rings[i + 1][k2], rings[i + 1][k]))
    bm.faces.new(rings[0]); bm.faces.new(list(reversed(rings[-1])))
    return mat(mk('hn', bm), m)
def spk(b, md, tp, r0, m, y=0.0, ym=None, yt=None, flat=0.5, sides=6):
    ym = y if ym is None else ym; yt = ym if yt is None else yt
    return horn(bez(V3(b[0], b[1], y), V3(md[0], md[1], ym), V3(tp[0], tp[1], yt)), r0, m, flat, sides)
def diamond_side(u, v, sgn, ysurf, a, b, m, t=1.2):
    """proud diamond scale plate on a side wall (a, b half-diagonals in px)"""
    pts = [(u - a, v), (u, v - b), (u + a, v), (u, v + b)]
    return mat(bevel(cprism('dm', cp(pts, 0.4), t, 0.5, sgn * ysurf), 0.1, 1), m)
def scale_patch(u0, u1, v0, v1, sgn, ysurf, m, a=7, b=5, t=1.2):
    out = []; row = 0; v = v0 + b
    while v <= v1 - b + 0.1:
        u = u0 + a + (a if row % 2 else 0)
        while u <= u1 - a + 0.1:
            yv = ysurf(u) if callable(ysurf) else ysurf
            out.append(diamond_side(u, v, sgn, yv, a, b, m, t)); u += 2 * a
        v += b; row += 1
    return out
def diamond_top(u, y, ztop, a_mm, b_mm, m, h=1.6):
    pts = [(X(u) - a_mm, y), (X(u), y - b_mm), (X(u) + a_mm, y), (X(u), y + b_mm)]
    return mat(bevel(prism('dt', pts, 'Z', ztop - 0.8, ztop + h), 0.3, 1), m)

def spiral(cu, cv, r0, turns, sgn, y, m, rr=0.9, flip=1):
    pts = []
    for i in range(int(turns * 16) + 1):
        a = flip * i / 16 * 2 * math.pi; r = r0 * (1 - i / (turns * 16) * 0.85)
        pts.append(V3(cu + r * math.cos(a), cv + r * math.sin(a), y))
    return mat(tube_path('sp', pts, rr, m, 4), m)

def scrolls(box, sgn, y, seed, n=10, r=10):
    """flowing gold acanthus: sine vines across the panel with scroll curls budding off them"""
    random.seed(seed); u0, v0, u1, v1 = box; out = []; H = v1 - v0
    rows = max(1, int(H // (r * 2.6)))
    for j in range(rows):
        vc = v0 + H * (j + 0.5) / rows; ph = random.uniform(0, 6.28); per = r * 5.0
        pts = [(u, vc + r * 0.8 * math.sin(ph + (u - u0) / per * 6.28)) for u in [u0 + 2 + (u1 - u0 - 4) * i / 24 for i in range(25)]]
        out.append(line(pts, y, M['gld'], 0.6))
        for i in range(3, 24, 7):
            cu, cv = pts[i]; up = 1 if (i // 5) % 2 else -1
            cr = r * random.uniform(0.55, 0.8); cv2 = min(max(cv + up * cr, v0 + cr), v1 - cr)
            out.append(spiral(cu + cr * 0.3, cv2, cr, 1.5, sgn, y, M['gld'], 0.5, up))
            out.append(mat(tube_path('lf', [V3(cu, cv, y), V3(cu + cr * 0.6, (cv + cv2) / 2 - up * 2, y), V3(cu + cr * 1.2, cv2 + up * cr * 0.6, y)], 0.45, M['gld'], 5), M['gld']))
    return out

def ring(cu, cv, r, y, m, rr=0.5, n=14): return mat(tube_path('rg', [V3(cu + r * math.cos(i * 2 * math.pi / n), cv + r * math.sin(i * 2 * math.pi / n), y) for i in range(n + 1)], rr, m, 6), m)
def band(u0, u1, vt, vb, hw, m, grow=1.2, ch=3.0):
    return mat(oloft('bd', ostep(u0, u1, vt - grow / MMPX, vb + grow / MMPX, hw + grow, ch, ch), crown=0.6, sh=0.45), m)
def filigree(box, sgn, y, seed, r=7):
    u0, v0, u1, v1 = box
    return [line([(u0, v0), (u1, v0), (u1, v1), (u0, v1), (u0, v0)], y, M['gld'], 0.5)] + scrolls((u0 + 3, v0 + 3, u1 - 3, v1 - 3), sgn, y, seed, 6, r)
BV = 230
HW = 39.0

def build_barrel():
    p = [mat(plathe('Barrel', [(X(6), 0), (X(6), 12.5), (X(640), 12.5), (X(640), 0)], 32, Z(BV)), M['blk'])]
    p.append(mat(plathe('bo', [(X(5), 0), (X(5), 9.0), (X(7), 9.0), (X(7), 0)], 24, Z(BV)), M['blk']))
    p.append(mat(bevel(plathe('cr', [(X(6), 9.5), (X(6), 14.0), (X(26), 14.0), (X(26), 9.5)], 32, Z(BV)), 0.5, 1), M['blk']))
    return J('Barrel', p)

def build_shield():                                                   # ported carbon heat shields with green-lit holes, gold trims, gold pipes
    p = []
    for (u0, u1, vt, vb, holes) in ((30, 352, 180, 250, [(45 + k * 50, 197) for k in range(6)] + [(70 + k * 50, 222) for k in range(6)]),
                                    (440, 586, 183, 242, [(470 + k * 42, 200) for k in range(3)] + [(490 + k * 42, 224) for k in range(2)])):
        hs = 24.0 if u0 < 100 else 31.0
        sh = oloft('Shield', ostep(u0, u1, vt, vb, hs, 9.0, 9.0), crown=0.7, sh=0.45)
        for k in range(int((u1 - u0) // 40)): p.append(mat(bevel(gbox('ts', X(u0 + 16 + k * 40), X(u0 + 6 + k * 40), -6.0, 6.0, Z(vt) + 1.6, Z(vt) - 1.0), 0.4, 1), M['gld']))
        for (hu, hv) in holes: pocket(sh, [(hu - 8 + 8 * math.cos(a * math.pi / 6) , hv + 7 * math.sin(a * math.pi / 6)) for a in range(12)], hs, 3.5, (1, -1), 0.6)
        p.append(mat(sh, M['cf']))
        for sgn in (1, -1):
            for (hu, hv) in holes:
                GP.append(mat(cprism('gh', cp([(hu - 8 + 6.5 * math.cos(a * math.pi / 6), hv + 5.6 * math.sin(a * math.pi / 6)) for a in range(12)], 0.0), 1.4, 0.0, sgn * (hs - 3.6)), M['vg']))
                p.append(ring(hu - 8, hv, 8.2, sgn * hs, M['gld'], 0.55))
            p.append(line([(u0 + 4, vt + 10), (u1 - 4, vt + 10)], sgn * (hs - 0.7), M['gld'], 0.6))
            p.append(line([(u0 + 4, vb - 16), (u1 - 4, vb - 16)], sgn * (hs - 0.4), M['gld'], 0.6))
        p.append(mat(bevel(plathe('sc', [(X(u0), 0), (X(u0), 20.0), (X(u0 + 6), 20.0), (X(u0 + 6), 0)], 28, Z(BV) + 2), 0.4, 1), M['gld']) if False else None)
    p.append(mat(bevel(cprism('br', cp(rrect(352, 186, 442, 216, 3), 1.0), 16.0, 4.0), 0.4, 1), M['blk']))
    for sgn in (1, -1):
        p += dstamp(['CAUSTIC BLOOD WORKS', 'JADE 12 GA'], 397, 201, sgn, 16.0, 26.0, M['gld'])
        for k, dv in enumerate((0, 8)):
            pts = [(240, 246 + dv), (330, 244 + dv), (400, 252 + dv), (470, 246 + dv), (560, 248 + dv), (600, 240 + dv)]
            (GP if k else p).append(mat(tube_path('pp', [V3(u, v, sgn * 15.0) for u, v in pts], 2.2, M['vg'] if k else M['gld'], 8), M['vg'] if k else M['gld']))
    return J('Shield', [q for q in p if q])

def build_magtube():
    p = [mat(plathe('MagTube', [(X(52), 0), (X(52), 11.0), (X(640), 11.0), (X(640), 0)], 28, Z(295)), M['blk'])]
    GP.append(mat(plathe('mr', [(X(56), 8.0), (X(56), 11.6), (X(66), 11.6), (X(66), 8.0)], 28, Z(295)), M['vg']))
    p.append(mat(bevel(plathe('mc', [(X(48), 0), (X(48), 10.0), (X(54), 10.0), (X(54), 0)], 28, Z(295)), 0.4, 1), M['gld']))
    for sgn in (1, -1): p.append(mat(bevel(gbox('hb', X(160), X(100), *yy(sgn, 8.0, 12.0), Z(300), Z(240)), 0.6, 1), M['gld']))   # barrel band
    return J('MagTube', p)

def build_pump():                                                     # ribbed red pump with ornate gold caps + green strip
    p = [mat(oloft('RecoilSlide', ostep(155, 545, 262, 358, 35.0, 9.0, 11.0), crown=0.7, sh=0.45), M['red'])]
    for (u0, u1) in ((155, 212), (505, 545)):
        p.append(band(u0, u1, 262, 358, 35.0, M['gld'], 1.0))
        for sgn in (1, -1): p += filigree((u0 + 4, 296, u1 - 4, 350), sgn, sgn * 36.3, 70 + u0 + (sgn > 0), 5)
    for k in range(29):
        p.append(mat(bevel(gbox('rb', X(224 + k * 10), X(218 + k * 10), -36.6, 36.6, Z(356), Z(298)), 0.6, 1), M['red']))
    for sgn in (1, -1):
        p.append(PL(rrect(214, 270, 502, 292, 3), sgn, 35.0, M['gld'], 1.0, 0.3))
        GP.append(mat(bevel(cprism('gs', cp(rrect(222, 277, 494, 285, 2), 0.3), 0.6, 0.2, sgn * 36.0), 0.1, 1), M['vg']))
    return J('RecoilSlide', p)

RCV = [(585, 182, 262, 30.0), (640, 180, 324, 35.0), (700, 180, 324, 39.0), (840, 180, 324, 39.0), (846, 180, 300, 37.0), (1046, 182, 262, 32.0)]
def build_receiver():
    p = []
    rc = oloft('Receiver', [(X(u), Z(vt), Z(vb), hw, 11.0, 8.0) for u, vt, vb, hw in RCV], crown=0.62, sh=0.42)
    pocket(rc, rrect(692, 205, 830, 260, 5), HW, 20.0, (1, -1), 0.8)
    p.append(mat(rc, M['red']))
    for sgn in (1, -1):
        y = sgn * HW
        GP.append(mat(bevel(cprism('cw', cp(rrect(694, 207, 828, 258, 4), 0.5), 0.8, 0.2, sgn * (HW - 19.6)), 0.1, 1), M['vg']))
        p.append(PL(rrect(688, 201, 834, 264, 6), sgn, HW, M['gld'], 1.0, 0.3) if False else None)
        p.append(line([(690, 203), (832, 203), (832, 262), (690, 262), (690, 203)], sgn * (HW + 0.2), M['gld'], 0.9))
        p += filigree((600, 192, 684, 256), sgn, sgn * (HW + 0.4), 81 + (sgn > 0), 6)
        p += filigree((846, 192, 1030, 232), sgn, sgn * (HW + 0.4), 83 + (sgn > 0), 6)
        p += filigree((656, 270, 830, 314), sgn, sgn * (HW + 0.4), 85 + (sgn > 0), 6)
        p.append(PL(rrect(852, 266, 1024, 296, 3), sgn, HW, M['red'], 1.0, 0.3))
        p += dstamp(['CAUSTIC BLOODSPATTER'], 936, 278, sgn, HW + 1.0, 58.0, M['gld'])
        p += dstamp(['DJ-12 PUMP   NO. 0617'], 936, 289, sgn, HW + 1.0, 40.0, M['gld'])
        p.append(PL(rrect(900, 236, 1032, 250, 4), sgn, HW - 0.4, M['blk'], 0.9, 0.2))
        GP.append(mat(bevel(cprism('rw', cp(rrect(904, 239, 1028, 247, 3), 0.3), 0.5, 0.1, sgn * (HW + 0.6)), 0.1, 1), M['vg']))
        p += dscrews([(1034, 196)], sgn, HW, 1.3, M['gld'], 0.8)
        p += dlever([(716, 286), (744, 282), (746, 292), (716, 294)], sgn, HW + 0.4, M['blk'])
    p.append(drail(630, 700, 179, 10.0, M['gld'], 8, 4.0))
    for (a, b, w) in ((846, 1040, 14.0), (870, 1010, 8.0)): p.append(mat(bevel(gbox('tp', X(b), X(a), -w, w, Z(180) + (2.0 if w > 10 else 4.0), Z(180) - 1.0), 0.6, 1), M['gld'] if w < 10 else M['red']))
    p.append(mat(tube_path('hm', [V3(906, 185, 0), V3(912, 160, 0), V3(930, 150, 0), V3(950, 156, 0), V3(962, 172, 0), V3(958, 184, 0)], 3.0, M['gld'], 8), M['gld']))
    p.append(spiral(930, 168, 8, 1.5, 1, 0.0, M['gld'], 1.2) if False else None)
    return J('Receiver', [q for q in p if q])

def build_spin():                                                     # glowing jade shell cylinder in the chamber window (spins)
    p = [mat(plathe('SpinCore', [(X(700), 0), (X(700), 13.0), (X(820), 13.0), (X(820), 0)], 6, Z(232)), M['gld'])]
    GP.append(mat(plathe('sg', [(X(704), 0), (X(704), 14.0), (X(816), 14.0), (X(816), 0)], 8, Z(232)), M['cy']))
    for k in range(4): p.append(mat(plathe('sb', [(X(712 + k * 32), 13.5), (X(712 + k * 32), 16.2), (X(718 + k * 32), 16.2), (X(718 + k * 32), 13.5)], 8, Z(232)), M['gld']))
    return J('SpinCore', p)

def build_optic():                                                    # ornate red-dot with green holo screen
    p = []
    p.append(mat(bevel(cprism('Optic', cp([(712, 142), (884, 142), (888, 160), (872, 172), (722, 172)], 3), 17.0, 4.0), 0.5, 1), M['blk']))
    p.append(mat(bevel(cprism('hood', cp(rrect(712, 80, 762, 144, 6), 2), 15.0, 4.0), 0.5, 1), M['blk']))
    through(p[-1], rrect(720, 88, 754, 136, 5), ch=0.5, hw=60) if False else None
    GL.append(mat(bevel(cprism('gl', cp(rrect(720, 88, 754, 136, 5), 0.5), 15.4, 0.0), 0.1, 1), M['lens']))
    GP.append(mat(cprism('scr', [(X(766), Z(90)), (X(846), Z(90)), (X(846), Z(132)), (X(766), Z(132))], 0.7, 0.0), M['cy']))
    for sgn in (1, -1):
        p += filigree((726, 148, 880, 168), sgn, sgn * 17.4, 91 + (sgn > 0), 4)
        p += dscrews([(722, 158), (876, 158)], sgn, 17.0, 1.2, M['gld'], 0.8)
    p.append(mat(bevel(gbox('pst', X(846), X(842), -2.0, 2.0, Z(146), Z(128)), 0.3, 1), M['blk']))
    p.append(mat(bevel(gbox('mnt', X(700), X(640), -9.0, 9.0, Z(176), Z(170)), 0.3, 1), M['blk']) if False else None)
    p.append(mat(bevel(cprism('ml', cp(rrect(724, 168, 876, 178, 2), 0.6), 11.0, 2.0), 0.3, 1), M['gld']))
    return J('Optic', [q for q in p if q])

GRIP = [(930, 282), (1000, 276), (1010, 318), (1072, 456), (1074, 482), (1040, 494), (1008, 488), (974, 400)]
def build_grip():
    p = [mat(bevel(cprism('Grip', cp(GRIP, 8), 16.0, 6.0), 0.5, 1), M['grp'])]
    for sgn in (1, -1):
        p.append(dknurl(990, 1050, 380, 470, sgn, 16.0, 9, M['blk'], vertical=False, t=0.8, rib=0.6))
        p.append(line([(1004, 486), (1070, 478)], sgn * 15.0, M['gld'], 0.8))
        p += [mat(tube_path('gf', [V3(986 + k * 10, 340 + k * 28, sgn * 16.3), V3(1004 + k * 10, 352 + k * 28, sgn * 16.3)], 0.6, M['gld'], 5), M['gld']) for k in range(4)]
    return J('Grip', p)

def build_guard():
    pts = [(846, 320), (848, 356), (860, 362), (930, 360), (938, 340)]
    out = []
    for k in range(len(pts) - 1):
        (u0, v0), (u1, v1) = pts[k], pts[k + 1]; L = math.hypot(u1 - u0, v1 - v0); nu, nv = -(v1 - v0) / L * 3, (u1 - u0) / L * 3
        tu, tv = (u1 - u0) / L * 1.5, (v1 - v0) / L * 1.5
        q = [(u0 - tu - nu, v0 - tv - nv), (u1 + tu - nu, v1 + tv - nv), (u1 + tu + nu, v1 + tv + nv), (u0 - tu + nu, v0 - tv + nv)]
        out.append(mat(bevel(cprism('gd', cp(q, 0.2), 8.0, 2.0), 0.25, 1), M['blk']))
    return J('Guard', out)
TRG = [(894, 282), (906, 282), (908, 338), (902, 354), (896, 350), (900, 336)]

ST = [(1040, 182, 262, 31.0), (1100, 214, 292, 26.0), (1170, 204, 320, 25.0), (1330, 200, 384, 22.0)]
def build_stock():
    p = []
    st = oloft('Stock', [(X(u), Z(vt), Z(vb), hw, 12.0, 10.0) for u, vt, vb, hw in ST], crown=0.6, sh=0.42)
    p.append(mat(st, M['cf']))
    p.append(mat(bevel(cprism('bp', cp(rrect(1328, 198, 1356, 388, 5), 2), 23.0, 8.0), 0.5, 1), M['grp']))
    p.append(band(1318, 1328, 200, 384, 22.0, M['gld'], 1.0))
    for sgn in (1, -1):
        y = sgn * 26.0
        p.append(line([(1060, 262), (1150, 300), (1310, 368)], y - sgn * 1.2, M['gld'], 0.9))
        p += scrolls((1180, 226, 1300, 300), sgn, y - sgn * 0.6, 95 + (sgn > 0), 2, 7)
    p.append(dloop((1300, 392), -1, 20.0, 5.0, M['blk']))
    return J('Stock', p)

def build_all():
    materials()
    O = {}
    O['Barrel'] = build_barrel(); O['Shield'] = build_shield(); O['MagTube'] = build_magtube(); O['RecoilSlide'] = build_pump()
    O['Receiver'] = build_receiver(); O['SpinCore'] = build_spin(); O['Optic'] = build_optic(); O['Grip'] = build_grip(); O['Guard'] = build_guard()
    O['Stock'] = build_stock()
    O['Trigger'] = mat(bevel(cprism('Trigger', cp(TRG, 1.0), 3.5, 1.0), 0.2, 1), M['gld'])
    O['GlowVents'] = join('GlowVents', [g for g in GP if g])
    if any(GL): O['GlowLens'] = join('GlowLens', [g for g in GL if g])
    tri_report(O)
    par = {n: 'Receiver' for n in O if n != 'Receiver'}
    return finish(O, 'Rifle', par, {'Trigger': P3(900, 324), 'RecoilSlide': P3(350, 300), 'SpinCore': P3(760, 232)})

run(build_all, 'djd')
