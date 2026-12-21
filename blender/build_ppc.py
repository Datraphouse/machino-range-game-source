# POPCORN POPPER - Mythic grenade launcher. Ref: "Popcorn Popper ref.jpg". Traced on the left profile of "Popcorn Popper ref.jpg" in SOURCE px, 1.08 mm/px, bore py 165; widths from its top view. Kettle = rectangular detachable drum.
import os, math, random
import bpy
from mathutils import Vector, Matrix
GID, ASSETS, GLB = 'ppc', 'assets_leg_ppc', 'ppc.glb'
_d = os.path.dirname(os.path.abspath(__file__))
exec(open(os.path.join(_d, 'leg_common.py'), encoding='utf8').read())
PX0, PY0, MMPX = 55, 165, 1.08
C0 = (-0.42, 0, -0.06)
def rel(dx, dy, dz): return (C0[0] + dx * 1.7, C0[1] + dy * 1.7, C0[2] + dz * 1.7)
SHOTS = {'side': (rel(0.0, 2.0, 0.0), C0), 'hero': (rel(1.1, 1.3, 0.45), C0),
         'q_front_hi': (rel(1.1, 0.9, 0.7), C0), 'q_rear_hi': (rel(-1.1, 0.9, 0.7), C0),
         'q_front_low': (rel(1.1, -1.0, -0.38), C0), 'q_rear_right': (rel(-1.1, -1.1, 0.38), C0),
         'front': (rel(2.0, 0.0, 0.0), C0), 'rear': (rel(-2.0, 0.0, 0.0), C0),
         'top': (rel(0.0, 0.001, 2.0), C0), 'under': (rel(0.0, 0.001, -2.0), C0)}
GROUPS = {'upper': ['Barrels', 'Frame', 'Receiver'], 'lower': ['Stock', 'Trigger', 'RecoilBolt', 'Grip'], 'attach': ['Drum']}
exec(open(os.path.join(_d, 'fcb_helpers.txt'), encoding='utf8').read())
_src = open(os.path.join(_d, 'form3d.py'), encoding='utf8').read()
_i = _src.index('def tube_path'); _j = _src.index('def gear_badge')
exec(_src[_i:_j].replace('for k in range(8):', 'for k in range(2):').replace('t = k / 8', 't = k / 2'))
random.seed(9901)

GL = []; GP = []
def J(name, parts):
    keep = []
    for o in parts:
        if o is None: continue
        m = o.data.materials[0] if o.data.materials else None
        (GL if m == M['lens'] else GP if m in (M['vg'], M['cy'], M['tp']) else keep).append(o)
    return join(name, keep)
def PL(pts, sgn, d, m, t=1.0, ch=0.4):
    return mat(bevel(cprism('pl', cp(pts, 2), t, ch, sgn * d), 0.12, 1), m)
def wire(pts, y, m, r=0.4, n=5): return mat(tube_path('w', [Vector((X(x), y, Z(py))) for x, py in pts], r, m, n), m)
def scr(x, y, sgn, a, b, r=1.4, m=None, n=10): return mat(bevel(cyl('sc', P(x, y), r, *yy(sgn, a - 3.0, b), 'Y', n), 0.2, 1), m or M['stl'])
def slot_screw(x, y, sgn, d, r=1.6, m=None):
    return [scr(x, y, sgn, d, d + 0.8, r, m), mat(gbox('ss', X(x) - r * 1.7, X(x) + r * 1.7, *yy(sgn, d + 0.5, d + 1.0), Z(y) - 0.25, Z(y) + 0.25), M['blk'])]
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
def spl(pts, n=4):
    P_ = pts + pts[:3]; out = []
    for i in range(len(pts)):
        p0, p1, p2, p3 = P_[i], P_[i + 1], P_[i + 2], P_[i + 3]
        for k in range(n):
            t = k / n; t2, t3 = t * t, t * t * t
            out.append(tuple(0.5 * (2 * p1[j] + (-p0[j] + p2[j]) * t + (2 * p0[j] - 5 * p1[j] + 4 * p2[j] - p3[j]) * t2 + (-p0[j] + 3 * p1[j] - 3 * p2[j] + p3[j]) * t3) for j in (0, 1)))
    return out
def strip(pts, w, hw, m, ch=1.0):                                    # flat band along a polyline (guards, loops)
    out = []
    for k in range(len(pts) - 1):
        (u0, v0), (u1, v1) = pts[k], pts[k + 1]; L = math.hypot(u1 - u0, v1 - v0) or 1; nu, nv = -(v1 - v0) / L * w / 2, (u1 - u0) / L * w / 2
        tu, tv = (u1 - u0) / L * 1.5, (v1 - v0) / L * 1.5
        q = [(u0 - tu - nu, v0 - tv - nv), (u1 + tu - nu, v1 + tv - nv), (u1 + tu + nu, v1 + tv + nv), (u0 - tu + nu, v0 - tv + nv)]
        out.append(mat(bevel(cprism('sp', cp(q, 0.2), hw, ch), 0.25, 1), m))
    return out


def ball(u, v, y, r, m):
    x, z = X(u), Z(v); prof = [(x + r * math.cos(math.pi - math.pi * k / 6), r * math.sin(math.pi * k / 6)) for k in range(7)]
    return mat(plathe('bl', prof, 10, z, y), m)


exec(open(os.path.join(_d, 'rdrum_kit.py'), encoding='utf8').read())
RD_PIV = (X(420), 0, Z(223)); RD_GLOW = 'GlowDrum'
def materials():
    base_materials()
    M['red'] = wornH('ppc_red', '#8a1713', '#6c100e', metal=0.35, rough=0.36, wear='#c8705a', edge=0.6, scratch=0.6, dirt=0.55, seed=99101)
    M['brs'] = wornH('ppc_brs', '#a07c40', '#7c5f2c', metal=1.0, rough=0.34, wear='#ead09a', edge=0.8, scratch=0.6, dirt=0.75, seed=99102)
    M['blk'] = wornH('ppc_blk', '#2f3236', '#212327', metal=0.8, rough=0.42, wear='#7a7d83', edge=0.7, scratch=0.5, dirt=0.4, seed=99103)
    M['rub'] = wornH('ppc_rub', '#242527', '#1a1b1c', metal=0.0, rough=0.8, wear='#4a4c50', edge=0.45, dirt=0.4, seed=99104)
    M['stl'] = wornH('ppc_stl', '#7c8086', '#63676d', metal=1.0, rough=0.28, wear='#d8dbe0', edge=0.5, seed=99105)
    M['cop'] = wornH('ppc_cop', '#a5683c', '#7e4a28', metal=1.0, rough=0.3, wear='#efb888', edge=0.6, dirt=0.5, seed=99107)
    for k_, (a_, b_) in enumerate((('#667691', '#5a6c94'), ('#52659a', '#5a5f94'), ('#66608f', '#7a6488'), ('#80687e', '#92705f'), ('#94785a', '#a08a62'), ('#8d8672', '#7f8284'))): M['h%d' % k_] = wornH('ppc_h%d' % k_, a_, b_, metal=1.0, rough=0.24, wear='#c8c4c0', edge=0.4, dirt=0.4, seed=99120 + k_)
    M['str'] = wornH('ppc_str', '#a8854e', '#8a6a6a', metal=1.0, rough=0.24, wear='#e0c898', edge=0.4, seed=99109)
    M['pop'] = wornH('ppc_pop', '#f2cf78', '#d98a34', metal=0.0, rough=0.6, wear='#fff0c0', edge=1.0, dirt=0.5, seed=99110)
    M['dial'] = wornH('ppc_dial', '#e8e2cf', '#dcd4bc', metal=0.0, rough=0.5, wear='#ffffff', edge=0.1, dirt=0.15, seed=99111)
    energy('lens', '#ffe2b0', 0.12); energy('vg', '#ffa22a', 2.2); energy('cy', '#ff4a18', 5.0); energy('tp', '#ffb040', 3.5)

ALT, FD, FV, RCD = [], [], [], []                                       # red coil, drum glass, vial glass, receiver text
def q(pts): return [(X(a), Z(b)) for a, b in pts]
def ct(o, *c): m = o.data.materials[0]; cut(o, *c); return mat(o, m)
def inset(P_, d):                                                      # true mitred outline offset, any winding (d > 0 = smaller)
    n = len(P_); A = sum(P_[i][0] * P_[(i + 1) % n][1] - P_[(i + 1) % n][0] * P_[i][1] for i in range(n)); sg = 1 if A > 0 else -1; out = []
    for i in range(n):
        p, a, c = Vector(P_[i]), Vector(P_[i - 1]), Vector(P_[(i + 1) % n]); u, v = (p - a).normalized(), (c - p).normalized()
        n1, n2 = Vector((-u.y, u.x)) * sg, Vector((-v.y, v.x)) * sg; m_ = n1 + n2; k = d / max(.35, 1 + n1.dot(n2)); out.append(tuple(p + m_ * k))
    return out
def thr(o, pts, ch):                                                    # window with a chamfered lip on both faces
    m = o.data.materials[0]; h = max(abs(v.co.y) for v in o.data.vertices); Q = q(pts); L = lambda d: ro(inset(Q, d), 2.0)
    cut(o, hull([[(x, y, z) for x, z in L(d)] for y, d in ((-h - 1, -ch - 1), (-h + ch, 0), (h - ch, 0), (h + 1, -ch - 1))], m)); return mat(o, m)
def cpr(Q, hw, ch, m, r, yc):
    r = max(.4, r * 1.08); a, b = ro(Q, r), ro(inset(Q, ch), r); return hull([[(x, yc + y, z) for x, z in l] for y, l in ((-hw, b), (-hw + ch, a), (hw - ch, a), (hw, b))], m)
def slabc(pts, hw, ch, m, r=2, yc=0.0, b=.3): return cpr(q(pts), hw, ch, m, r, yc)     # concave outline, big chamfer
def side(pts, s, y, t, m, r=2, ch=.8): return cpr(q(pts), (t + 2) / 2, min(ch, (t + 2) * .45), m, r, s * (y - 2 + (t + 2) / 2))   # plate on a wall, any outline
def lnp(pts, s, y, r, m, n=6): return ln(q(pts), s, y, r, m, n)
def blt(px, py, s, y, r=2.0, m=None): return bolt_(X(px), Z(py), s, y, r, m or M['brs'], M['blk'])
def xr(prof, y, z, m, n=24): return xl(prof[::-1], y, z, m, n)           # profiles written muzzle -> butt
def lx(prof, y, z, m, n=24): return xr([(X(a), r) for a, r in prof], y, z, m, n)
def oval(st, zc, m, n=28, e=.76, b=0):                                  # st = (px, hw, hh)
    L = []
    for px, hw, hh in st:
        ring = []
        for i in range(n):
            a = 2 * math.pi * (i + .5) / n; c, s = math.cos(a), math.sin(a)
            ring.append((X(px), math.copysign(hw * abs(c) ** e, c), zc + math.copysign(hh * abs(s) ** e, s)))
        L.append(ring)
    return hull(L, m, b)
def ycyl(px, py, r, y0, y1, m, n=20): return mat(bevel(cyl('yc', P(px, py), r, min(y0, y1), max(y0, y1), 'Y', n), .4, 1), m)
def zlathe(prof, x, y, m, n=20):                                        # prof = (z, r)
    return hull([[(x + r * math.cos(2 * math.pi * i / n), y + r * math.sin(2 * math.pi * i / n), z) for i in range(n)] for z, r in prof], m)
def lobe(c, r, m, sub=2):
    b = bmesh.new(); bmesh.ops.create_icosphere(b, subdivisions=sub, radius=r); me = bpy.data.meshes.new('lb')
    for v in b.verts: v.co *= random.uniform(.9, 1.07); v.co += Vector(c)
    b.to_mesh(me); b.free(); o = bpy.data.objects.new('lb', me); COL.objects.link(o); return mat(o, m)
def kernel(x, y, z, r, glow):                                           # popped kernel: lumpy lobes round a glowing core
    o = []; k = random.choice((4, 5, 5)); t0 = random.uniform(0, 6)
    for i in range(k + 1):
        h = 1 - 2 * (i + .5) / (k + 1); w = math.sqrt(1 - h * h); a = t0 + i * 2.4
        o.append(lobe((x + r * .52 * w * math.cos(a), y + r * .52 * w * math.sin(a), z + r * .52 * h), r * random.uniform(.44, .58), M['pop']))
    glow.append(lobe((x, y, z), r * .74, M['vg'])); return o

# ---------------------------------------------------------------- barrels: red top box, twin red pods, brass nose, blued muzzle
def build_barrels():
    p = []; R, B, K, S = M['red'], M['brs'], M['blk'], M['stl']; zc = Z(169)
    tb_ = slabc([(97, 112), (326, 112), (326, 150), (114, 150), (112, 160), (97, 160)], 21, 5.5, R, 2.5)
    p.append(ct(tb_, cyl('h', (0, Z(126)), 9.5, X(112), X(90), 'X', 24)))
    p.append(lx([(95.4, 8), (95.4, 10.2), (97, 11), (112, 11), (112, 6.2), (98.5, 6.2), (96, 6.6), (95.4, 8)], 0, Z(126), S, 24)); p.append(lx([(110, 0), (110, 9), (113, 9), (113, 0)], 0, Z(126), K, 16))
    for s in (1, -1):                                                                       # double brass pinstripe round the top box
        for d, r in ((0, 1.25), (3.2, .8)): p.append(lnp([(110 + d, 118), (110 + d, 122 - d * .3), (115 + d * .5, 128 - d), (305 - d * .5, 128 - d), (310 - d, 122 - d * .3), (310 - d, 118)], s, 21, r, B))
        for x_, y_ in ((120, 121), (302, 121), (104, 152)): p += blt(x_, y_, s, 20.8, 1.7)
        p.append(side([(284, 137), (290, 135), (311, 135), (313, 131), (322, 131), (322, 142), (284, 142)], s, 21, 1.8, B, 1.5)); p += blt(317, 136, s, 22.8, 1.8)
    p.append(slabc([(101, 101), (111, 101), (118, 108), (139, 110), (139, 114), (101, 114)], 4.5, 1.2, B, 1)); p.append(slabc([(100, 109), (142, 110.5), (142, 114), (100, 114)], 8, 1.4, B, .8))
    p += [zlathe([(Z(112.5), 2.2), (Z(110.5), 2.2), (Z(110.2), 1.6)], X(q_), 0, B, 8) for q_ in (298, 318)]
    pod = oval([(146, 43, 27.5), (326, 43, 27.5)], zc, R)                                   # red pods
    for k in range(8):
        a = 182 + 10 * k; sl = [(a, 146.5), (a + 4.4, 145.5), (a + 7, 156), (a + 6, 159), (a + 3.2, 159)]
        for s in (1, -1):
            yin = lambda py: 25 + (py - 145.5) * 1.0
            ct(pod, hull([[(X(u_), s * yin(v_), Z(v_)) for u_, v_ in sl], [(X(u_), s * 60, Z(v_)) for u_, v_ in sl]], R))
            GP.append(hull([[(X(u_), s * (yin(v_) - 1.5), Z(v_)) for u_, v_ in sl], [(X(u_), s * (yin(v_) + .8), Z(v_)) for u_, v_ in sl]], M['vg']))
    p.append(pod)
    nose = oval([(112, 27, 22.5), (113, 29, 24.5), (124, 43.5, 28), (148, 44.5, 28.5)], zc, B)
    for s in (1, -1):
        for y_, py in ((31.5, 154.5), (35, 168.5), (31.5, 182.5)): ct(nose, cyl('h', (s * y_, Z(py)), 4.9, X(131), X(100), 'X', 18)); p.append(lx([(128, 0), (128, 5.3), (132, 5.3), (132, 0)], s * y_, Z(py), K, 14))
    p.append(nose)
    for a, b in ((146, 157), (264, 274)):                                                   # brass straps with bolted tabs
        p.append(oval([(a, 44.2, 28.6), (a + .8, 46.4, 30.6), (b - .8, 46.4, 30.6), (b, 44.2, 28.6)], zc, B))
        for s in (1, -1):
            p.append(hull([[(X(x_), s * y_, z_) for x_ in (a + 1, b - 1)] + [(X(x_), s * (y_ + 3), z_ + .6) for x_ in (b - 1, a + 1)] for y_, z_ in ((29, Z(146)), (21, Z(141)), (20.5, Z(131)))], B)); p += blt((a + b) / 2, 135.5, s, 23.4, 2.4)
            p.append(side([(a + 1.5, 194), (b - 1.5, 194), (b - 1.5, 205), (a + 1.5, 205)], s, 17, 3, B, 1.5)); p += blt((a + b) / 2, 201, s, 20, 1.9)
    for s in (1, -1):                                                                       # copper side pipe, elbows, unions
        z = Z(170); p.append(tb([(X(168), s * 38, z), (X(168), s * 49, z), (X(170), s * 53, z), (X(174), s * 55, z), (X(298), s * 55, z), (X(302), s * 53, z), (X(304), s * 49, z), (X(304), s * 38, z)], 4.7, M['cop'], 12))
        for u in (168, 304): p.append(ycyl(u, 170, 9.2, s * 39, s * 45.4, B)); p.append(ycyl(u, 170, 7, s * 45, s * 47.4, B))
        for u in (187, 288): p += [lx([(u - 4, 0), (u - 4, 6.4), (u + 4, 6.4), (u + 4, 0)], s * 55, z, B, 14), lx([(u - 1.2, 0), (u - 1.2, 7.4), (u + 1.2, 7.4), (u + 1.2, 0)], s * 55, z, B, 14)]
    z0 = 0.0                                                                                # heat-blued, perforated muzzle
    segs = ((55, 58.5, 'h0'), (58.5, 63, 'h1'), (63, 67.5, 'h2'), (67.5, 72, 'h3'), (72, 78, 'h4'), (78, 86, 'h5'), (86, 116, 'stl'))
    for a, b, m in segs: p.append(lx([(a, 18.5), (a + (1.2 if a == 55 else 0), 23.2), (a + (1.8 if a == 55 else 0), 23.8), (b, 23.8), (b, 18.5), (a, 18.5)], 0, z0, M[m], 40))
    p.append(lx([(94, 0), (94, 18.7), (98, 18.7), (98, 0)], 0, z0, K, 24)); GP.append(lx([(92.4, 0), (92.4, 12.5), (94.4, 12.5), (94.4, 0)], 0, z0, M['vg'], 20))
    for k in range(18): p.append(mat(rotX(gbox('rf', X(94), X(58), -1.0, 1.0, z0 + 16.6, z0 + 18.9), 2 * math.pi * k / 18, z0), M['str']))
    for u, n0 in ((82, 0), (91, 0), (103, .5)):
        for k in range(16): p.append(rotX(hull([[(X(u) + 2.7 * math.cos(j * math.pi / 4), 2.7 * math.sin(j * math.pi / 4), h) for j in range(8)] for h in (22.5, 24.05)], K), 2 * math.pi * (k + n0) / 16, z0))
    p.append(slabc([(97, 170), (114, 168), (114, 193), (97, 193)], 26.5, 4, B, 2)); [p.append(side([(100, 173), (112, 172.5), (112, 175), (100, 175.5)], s, 26.5, .9, B, .5, .3)) for s in (1, -1)]
    p.append(slabc([(72, 191), (98, 190), (112, 194), (330, 192), (330, 205), (90, 207), (74, 200)], 17.5, 4.5, R, 1.5))
    for s in (1, -1): p.append(lnp([(82, 193), (180, 197)], s, 17.4, .7, B, 4))
    return J('Barrels', p)

# ---------------------------------------------------------------- frame: angled red foregrip in a brass loop, red foot, lower rod, cradle, bulkhead
def build_frame():
    p = []; R, B, K, S = M['red'], M['brs'], M['blk'], M['stl']
    hole = [(259, 200), (298, 200), (304, 206), (304, 266), (298, 272), (281, 272), (275, 268), (253, 215), (253, 206)]
    post = slabc([(178, 198), (330, 198), (330, 303), (234, 303), (193, 206)], 16.5, 4, R, 2)
    loop = slabc([(238, 197), (329, 197), (329, 301), (274, 301), (238, 212)], 19.5, 4, B, 2)
    for o in (post, loop): p.append(thr(o, hole, .8))
    for s in (1, -1):
        p.append(lnp([(250, 206), (250, 217), (273, 271), (281, 276), (296, 276), (305, 271), (307, 263), (307, 209), (303, 200)], s, 18.9, 1.0, B))
        p.append(side([(207, 199), (238, 199), (272, 296), (247, 296)], s, 16.5, 3.4, R, 2, 1.0)); p.append(rim(q([(204, 197.5), (240, 197.5), (275, 298), (245, 298)]), s, 18.7, 1.5, B))
        for a, b in ((213, 203), (237, 203), (250, 292), (266, 292)): p += blt(a, b, s, 19.6, 1.6)
        p.append(ycyl(320, 222, 9.5, s * 15, s * 24, B)); p.append(ycyl(320, 222, 6, s * 23, s * 26, K)); p.append(ycyl(320, 222, 3.2, s * 25, s * 27.4, B, 6))
    p.append(bx([(X(320), (29, Z(301), Z(364), 6, 6)), (X(236), (30, Z(300), Z(365), 6, 7)), (X(232), (26, Z(304), Z(361), 5, 6))], R, .8))
    for s in (1, -1):
        p.append(side([(238, 306), (314, 306), (314, 358), (242, 358), (238, 352)], s, 29.6, 1.4, R, 3, 1.0))
        for a, b in ((244, 313), (310, 312), (246, 350), (310, 350)): p += blt(a, b, s, 31, 2.2)
    p.append(bx([(X(398), (12, Z(338), Z(363), 4, 4)), (X(318), (14, Z(337), Z(364), 4.5, 4.5))], K, .5))                      # lower rod
    for s in (1, -1): p.append(side([(326, 343), (393, 344), (393, 359), (326, 359)], s, 12.7, 1.2, K, 1.5, .5)); p += blt(331, 352, s, 14, 1.8); p += blt(388, 352, s, 13.4, 1.8)
    zr = Z(348); p.append(lx([(396, 0), (396, 10.6), (612, 10.6), (612, 0)], 0, zr, K, 24))
    for a, b in ((397, 412), (479, 495)): p.append(lx([(a, 0), (a, 13), (a + 1, 14), (a + 3, 14), (a + 4, 12.8), (b - 4, 12.8), (b - 3, 14), (b - 1, 14), (b, 13), (b, 0)], 0, zr, B, 24))
    p += [slabc([(372, 309.5), (463, 309.5), (469, 318), (377, 318)], 17, 3, K, 1), slabc([(383, 327.5), (475, 327.5), (490, 341), (396, 341)], 17, 3, K, 1), slabc([(373, 311), (394, 311), (406, 339), (392, 339)], 16.4, 3, K, 1), slabc([(443, 311), (464, 311), (488, 339), (458, 339)], 16.4, 3, K, 1)]
    for s in (1, -1): p.append(lnp([(379, 314), (391, 334.5), (476, 334.5)], s, 16.8, .9, B, 4))
    p.append(bx([(X(430), (44, Z(308.8), Z(312), 1.2, 1.2)), (X(388), (44, Z(308.8), Z(312), 1.2, 1.2))], K, .4)); [p.append(bx([(X(428), (3.4, Z(308.6), Z(311), .6, .6)), (X(390), (3.4, Z(308.6), Z(311), .6, .6))], B, 0, s * 38)) for s in (1, -1)]
    BH = (66, Z(133), Z(308), 24, 22); bh = bx([(X(329.4), ind(BH, 2)), (X(328), BH), (X(320), BH), (X(317), ind(BH, 3))], K, .5)          # bulkhead the drum seats against
    for s in (1, -1):
        for z0, z1 in ((150, 188), (194, 240), (246, 290)): ct(bh, bx([(X(322.5), (13, Z(z0), Z(z1), 4, 4)), (X(312), (13, Z(z0), Z(z1), 4, 4))], K, 0, s * 44))
        p += [xbolt(X(317), 1, s * y_, Z(v_), 2.6, B) for y_, v_ in ((60, 191), (60, 243), (28, 148))]
    p.append(bh); RG = (68.5, Z(131), Z(310), 25, 23); p.append(hol(collar(X(327), X(322.5), RG, B, 1.2, .3), RG, 5))
    p.append(lx([(326, 0), (326, 9), (330.4, 9), (331, 7.5), (331, 0)], 0, Z(223), S, 20))
    return J('Frame', p)

# ---------------------------------------------------------------- receiver: brass/black bridge, stepped shell, emblem, valve, sight, feed vial
def build_receiver():
    p = []; R, B, K, S = M['red'], M['brs'], M['blk'], M['stl']
    p.append(bx([(X(438), (17, Z(112), Z(129), 5, 2)), (X(322), (17.5, Z(111.5), Z(134), 5, 2))], B, .4)); p.append(bx([(X(532), (17, Z(112), Z(135), 5, 3)), (X(437), (16.4, Z(112.6), Z(135), 5, 3))], K, .4)); p.append(bx([(X(580), (14, Z(127), Z(136), 2, 2.5)), (X(330), (14, Z(127), Z(136), 2, 2.5))], K, .4))
    p.append(slabc([(311, 111.5), (330, 111.5), (330, 140), (311, 134)], 19, 3, B, 1.5))
    for s in (1, -1):
        for v in (121.5, 125, 128.5): p.append(lnp([(346, v), (528, v)], s, 17.6, 1.9, B, 8))
        p += [ycyl(350, 125, 5.6, s * 16, s * 21.4, B, 16), ycyl(350, 125, 3, s * 21, s * 22.6, K, 6)]
        for u in (385, 440): p.append(side([(u, 119), (u + 7, 119), (u + 7, 131), (u, 131)], s, 17, 3.6, B, 1, .6))
    p.append(bx([(X(506), (10, Z(108.6), Z(113), 1.6, 1)), (X(446), (10, Z(108.6), Z(113), 1.6, 1))], K, .3)); p += [bx([(X(499 - 14 * k), (5.5, Z(107.9), Z(110), .6, .6)), (X(491 - 14 * k), (5.5, Z(107.9), Z(110), .6, .6))], S) for k in range(4)]
    p.append(bx([(X(517), (13, Z(138.5), Z(144.5), 2, 2)), (X(491), (13, Z(138.5), Z(144.5), 2, 2))], K, .4)); p.append(zlathe([(Z(139), 6), (Z(135), 6)], X(504), 0, K, 12)); p.append(zlathe([(Z(149.5), 4), (Z(148.8), 4.8), (Z(144), 4.8)], X(504), 0, S, 6))
    for y_ in (-4, 0, 4): p.append(tb([(X(515), y_, Z(141)), (X(526), y_, Z(143 + abs(y_) * .3)), (X(540), y_, Z(141)), (X(552), y_, Z(135))], 1.5, M['cop'], 6))
    # stepped upper shell
    p.append(slabc([(572, 124), (640, 124), (650, 146), (663, 166), (640, 170), (616, 172), (600, 182), (588, 211), (554, 211), (566, 184), (588, 152)], 23.5, 5, K, 2))
    p.append(slabc([(506, 105.5), (524, 104.5), (546, 108), (560, 109.5), (630, 110), (633, 113), (634, 124), (643, 134), (643, 142), (637, 151), (596, 151), (591, 138), (580, 127), (532, 127), (524, 121), (520, 115)], 27, 6, K, 1.5))
    for s in (1, -1):
        p.append(side([(604, 116), (629, 116), (631, 125), (640, 135), (639, 145), (600, 145), (597, 128)], s, 27, 3, K, 2, 1.2)); p.append(side([(532, 111), (582, 111), (586, 123), (536, 123), (530, 118)], s, 27, 1.3, K, 1.5, .6))
        for t, w, u, v in (('KETTLE No.7', 31, 556, 114.5), ('HOT LOAD - PRESSURE FED', 38, 557, 119.5)): RCD.append(txt(t, w, X(u), Z(v), s, 28.4))
        c = (X(614), Z(131)); star = [(c[0] + r_ * 1.08 * math.sin(a), c[1] + r_ * 1.08 * math.cos(a)) for a, r_ in [(math.pi * k / 8, (14 if k % 4 == 0 else 12 if k % 2 == 0 else 8)) for k in range(16)]]   # sunburst crest
        p.append(pl(star, s * 29, s * 31.4, B)); p.append(hull([[(x_, s * 31, z_) for x_, z_ in ngon(*c, 8, 8, .39)], [(x_, s * 32.8, z_) for x_, z_ in ngon(*c, 6.6, 8, .39)]], K)); p.append(hull([[(x_, s * 32.5, z_) for x_, z_ in ngon(*c, 5.6, 12)], [(x_, s * 34.6, z_) for x_, z_ in ngon(*c, 2.6, 12)]], B))
        for k in range(8): a = math.pi * k / 4; p.append(tb([(c[0] + 6.8 * math.sin(a), s * 31.7, c[1] + 6.8 * math.cos(a)), (c[0] + 11 * math.sin(a), s * 31.7, c[1] + 11 * math.cos(a))], .75, B, 4))
        p += blt(636, 139, s, 30, 2.0); p += blt(580, 203, s, 23.5, 1.9); p += blt(619, 164, s, 23.5, 1.9)
        p.append(ycyl(592, 114.5, 6.2, s * 26, s * 30.5, B)); p.append(ycyl(592, 114.5, 3.2, s * 30, s * 31.6, K, 6))
        p.append(lnp([(558, 211), (583, 211), (590, 195), (603, 179), (618, 171), (634, 170)], s, 24.4, 1.7, B))
    # feed cradle under the vial + brass lip
    p += [slabc([(512, 197), (526, 197), (539, 208), (572, 209), (572, 213), (512, 213)], 14, 1.6, K, .5), slabc([(552, 209), (568, 180), (586, 180), (578, 209)], 14, 2.5, K, 1)]; [p.append(lnp([(512, 196.5), (526, 197), (538, 207), (547, 209.5), (557, 205), (571, 182)], s, 14, 1.8, B)) for s in (1, -1)]
    # valve
    p.append(bx([(X(548), (15, Z(103), Z(110), 1.5, .8)), (X(516), (15, Z(103), Z(110), 1.5, .8))], B, .3)); p.append(bx([(X(544), (12, Z(100), Z(103.5), 1.2, .5)), (X(520), (12, Z(100), Z(103.5), 1.2, .5))], B, .3))
    p.append(zlathe([(Z(100.5), 6.5), (Z(98), 6.5), (Z(96), 3), (Z(92.5), 3), (Z(92), 4.6), (Z(88), 4.6), (Z(87), 3), (Z(86.8), 1)], X(531), 0, B, 16))
    for k in range(4): a = math.pi / 2 * k; p.append(tb([(X(531) + 3 * math.cos(a), 3 * math.sin(a), Z(90)), (X(531) + 11 * math.cos(a), 11 * math.sin(a), Z(90))], 2.1, B, 8)); p.append(lobe((X(531) + 11 * math.cos(a), 11 * math.sin(a), Z(90)), 3.0, B))
    # rear sight: hooded brass frame with braces
    p.append(slabc([(579, 102), (606, 101), (621, 110), (621, 112), (579, 112)], 17, 2.5, K, 1.2))
    fr = lambda a, zt, zb, x_, r, m: p.append(tb([(x_, a, zb), (x_, a * .56, zt - 3), (x_, a * .42, zt), (x_, -a * .42, zt), (x_, -a * .56, zt - 3), (x_, -a, zb)], r, m, 8))
    fr(16.5, Z(65), Z(104), X(586), 2.6, K); fr(16.5, Z(65), Z(104), X(590), 2.2, B)
    for s in (1, -1): p.append(tb([(X(589), s * 10.5, Z(76)), (X(607), s * 13, Z(104))], 1.8, K, 6)); p.append(tb([(X(588), s * 8, Z(103)), (X(588), s * 7, Z(92)), (X(588), s * 3.4, Z(87.5))], .9, B, 6))
    p.append(tb([(X(588), 0, Z(103)), (X(588), 0, Z(86.2))], 1.0, B, 6)); GP.append(lobe((X(588), 0, Z(86.2)), 1.5, M['vg']))
    # tilted glass feed vial
    v = []; cx, cz = X(548), Z(161); L = 42
    v.append(xr([(cx + L, 0), (cx + L, 8), (cx + L - 9, 8), (cx + L - 9, 0)], 0, cz, K, 16)); v.append(xr([(cx + L - 7, 0), (cx + L - 7, 14), (cx + L - 9, 16.4), (cx + L - 13, 16.4), (cx + L - 14, 15), (cx + L - 17, 15), (cx + L - 18, 16.4), (cx + L - 21, 16.4), (cx + L - 21, 0)], 0, cz, B, 28))
    v.append(xr([(cx - L + 12, 0), (cx - L + 12, 16.4), (cx - L + 9, 16.4), (cx - L + 8, 15), (cx - L + 5, 15), (cx - L + 4, 16.4), (cx - L + 1, 16.4), (cx - L - 1, 14), (cx - L - 1, 0)], 0, cz, B, 28)); v.append(xr([(cx - L, 0), (cx - L, 11), (cx - L - 11, 11), (cx - L - 11, 0)], 0, cz, K, 16))
    g0 = []; v.append(xr([(cx + L - 20, 0), (cx + L - 20, 2), (cx - L + 11, 2), (cx - L + 11, 0)], 0, cz, S, 8))
    for k in range(5): a = k * 2.3; v += kernel(cx + 15 - 10 * k, 6.2 * math.cos(a), cz + 6.2 * math.sin(a), 8.2, g0)
    gl = xr([(cx + L - 20.5, 14.6), (cx - L + 11.5, 14.6), (cx - L + 11.5, 13.9), (cx + L - 20.5, 13.9), (cx + L - 20.5, 14.6)], 0, cz, M['glass'], 28); FV.append(gl)
    T = Matrix.Translation((cx, 0, cz)) @ Matrix.Rotation(math.radians(28.4), 4, 'Y') @ Matrix.Translation((-cx, 0, -cz))
    for o in v + g0 + [gl]: o.data.transform(T)
    GP.extend(g0); p += v
    return J('Receiver', p)

# ---------------------------------------------------------------- stock: red skeleton body, brass inlays, ribbed butt
def build_stock():
    p = []; R, B, K, S = M['red'], M['brs'], M['blk'], M['stl']
    gd = slabc([(510.5, 199), (526, 199), (538, 209), (580, 209), (580, 272), (562, 266), (526, 266), (510.5, 271)], 15, 4, R, 1.5); p.append(thr(gd, [(517, 222), (546, 222), (556, 227), (560, 236), (559, 250), (553, 257), (521, 257), (516.5, 252)], .8))
    st = slabc([(562, 209), (586, 209), (592, 196), (604, 181), (622, 172), (650, 158), (642, 134), (676, 143), (703, 149), (707, 134), (713, 132.5), (792, 151), (818, 157), (818, 297), (804, 301), (700, 350), (662, 365.5), (645, 367), (614, 362), (605, 354), (629, 350), (606, 292), (595, 272), (562, 270)], 25, 7.5, R, 2.5)
    thr(st, [(609, 206), (614, 200), (796, 198.5), (801, 203), (801, 250), (796, 258), (664, 319), (654, 320.5), (646, 314), (608.5, 226)], 1.6)
    pill = [(633, 170), (636, 162), (643, 159.5), (692, 159.5), (699, 162), (702, 170), (699, 178), (692, 181), (643, 181), (636, 178)]
    for s in (1, -1): ct(st, pl(q(pill), s * 13, s * 40, R))
    p.append(st)
    for s in (1, -1):
        p.append(rim(q(pill), s, 25.2, 1.9, B)); p.append(pl(q([(634, 160), (701, 160), (701, 180), (634, 180)]), s * 11, s * 13.6, K))
        for v in (156, 184): p.append(ycyl(668, v, 5.4, s * 23, s * 27, B, 14)); p += blt(668, v, s, 27, 1.6)
        p.append(lnp([(702, 170), (786, 170), (793, 167), (797, 160), (798, 154)], s, 25, 1.7, B))
        p.append(side([(712, 142), (790, 158), (786, 166), (706, 166), (704, 158)], s, 25, 1.4, R, 2, .8)); p.append(side([(640, 186), (790, 186), (792, 194), (622, 194)], s, 25, 1.2, R, 2, .7))
        for a, b in ((710, 163), (786, 163.5), (709, 179), (791, 177), (618, 179)): p += blt(a, b, s, 26.0 if b < 170 else 24.8, 1.9)
        p.append(side([(589, 240), (598, 230), (607, 227), (630, 280), (626, 281), (597, 268)], s, 25, 2.2, R, 2, 1.2)); p.append(side([(564, 219), (584, 219), (584, 221), (564, 221)], s, 24.6, .8, K, .5, .3)); p.append(lnp([(578, 223), (573, 230), (570, 268)], s, 24.6, .7, K, 4))
        p.append(side([(630, 302), (642, 328), (645, 330), (642, 333), (632, 330), (619, 300)], s, 25, 1.4, R, 2, .8))
        p.append(lnp([(665, 354), (672, 339), (786, 285), (792, 286), (797, 293)], s, 24.6, 1.6, B))
        for a, b, c_, d in ((672, 341, 690, 347), (679, 336, 698, 343), (687, 332, 706, 339), (780, 289, 772, 306), (786, 287, 780, 302), (791, 288, 788, 298)): p.append(lnp([(a, b), (c_, d)], s, 24.6, 1.5, B))
        p.append(side([(690, 334), (764, 300), (762, 311), (700, 339)], s, 25, 1.2, R, 1.5, .6))
        p.append(ycyl(645, 344, 7, s * 24, s * 27.6, B)); p.append(ycyl(645, 344, 3.8, s * 27, s * 29, K, 6))
    # red tube + brass unions in the top channel
    d = (X(708) - X(640), Z(141) - Z(127)); at = lambda t: (X(640) + d[0] * t, 0, Z(128.5) + d[1] * t)
    p.append(tb([at(-.05), at(.5)], 8.2, R, 14)); p.append(tb([at(.48), at(.98)], 7.4, B, 14)); [p.append(tb([at(t), at(t + .1)], 9.0, B, 14)) for t in (.5, .68, .86)]
    # butt
    BT = (33.5, Z(139), Z(312), 17, 17); p.append(bx([(X(822), BT), (X(812), ind(BT, 2)), (X(808), ind(BT, 7))], K, .8)); p.append(bx([(X(853), ind(BT, 1.6)), (X(820), ind(BT, 1.6))], K))
    for k in range(4): p.append(collar(X(829 + 7.6 * k), X(823.5 + 7.6 * k), (34.6, Z(138), Z(313), 17.5, 17.5), B, 1.4, .3))
    p.append(bx([(X(863), ind(BT, 7)), (X(858), ind(BT, 2.5)), (X(853), BT)], M['rub'], .8))
    for k in range(14): p.append(bx([(X(865.5), (23, Z(152 + 11 * k), Z(158 + 11 * k), 1.2, 1.2)), (X(861), (24, Z(151.4 + 11 * k), Z(158.6 + 11 * k), 1.2, 1.2))], M['rub'], .3))
    for v in (147, 306): p.append(lx([(859, 0), (859, 4.6), (864, 4.6), (864, 2.6), (862.5, 2.4), (862.5, 0)], 0, Z(v), S, 14))
    return J('Stock', p)

def build_grip():
    p = [slabc([(565, 268), (592, 268), (610, 292), (633, 350), (607, 355), (602, 350)], 21, 8, M['rub'], 2.5)]
    for s in (1, -1):
        p.append(side([(576, 279), (589, 279), (596, 285), (618, 341), (608, 345)], s, 20.5, 1.8, M['rub'], 2, 1.0))
        for k in range(8): p.append(lnp([(582 + 3.4 * k, 286 + 7.4 * k), (595 + 3.0 * k, 285 + 7.4 * k)], s, 22.0, .9, M['rub'], 4))
        p += blt(612, 348, s, 19.8, 1.7)
    return J('Grip', p)

def build_bolt():                                                       # twin steel charging bolts in the brass slots (slide back on every shot)
    p = [bx([(X(664), (17, Z(166), Z(174), 2, 2)), (X(656), (17, Z(166), Z(174), 2, 2))], M['stl'])]
    for s in (1, -1):
        p.append(lx([(638, 0), (638, 7), (639, 8.4), (658, 8.4), (658.6, 7.4), (661, 7.4), (661.6, 8.4), (680, 8.4), (681, 7), (681, 0)], s * 22, Z(170), M['stl'], 24)); p.append(lx([(658.8, 0), (658.8, 8.0), (661.2, 8.0), (661.2, 0)], s * 22, Z(170), M['brs'], 20)); p.append(lx([(637.6, 0), (637.6, 4.6), (640, 4.6), (640, 0)], s * 22, Z(170), M['blk'], 14))
    return J('RecoilBolt', p)

# ---------------------------------------------------------------- THE DRUM: rectangular pressurised glass kettle, lifts out to the side by its own handle
CELLS = [(y, Z(v)) for v in (170, 223, 276) for y in (-31, 31)]
def build_drum():
    p = []; R, B, K, S = M['red'], M['brs'], M['blk'], M['stl']; W = (68, Z(142), Z(304), 24, 24); C = (74, Z(139.5), Z(307), 27, 27)
    p += plate_holes(X(338), X(332.6), ind(C, 5), CELLS, 21, K, B)                                                  # chamber face
    C2 = (75.6, Z(138.2), Z(308.2), 27.6, 27.6)
    p.append(hol(collar(X(347), X(333), C, B, 2.4, .4), C, 13)); p.append(hol(collar(X(343.5), X(341), C2, B, .9, .2), C2, 9)); p.append(hol(collar(X(352), X(346), ind(C, 3), K, 1, .3), C, 14))
    for s in (1, -1):                                                                                             # hinge pin and clasp on the bezel
        p.append(lnp([(339, 162), (339, 238)], s, 75.5, 2.0, B, 8)); p.append(side([(335, 226), (343, 226), (343, 238), (335, 238)], s, 74, 5.4, B, 1.2, .9)); p.append(side([(335, 166), (343, 166), (343, 173), (335, 173)], s, 74, 5, B, 1.2, .9)); p += blt(339, 262, s, 74, 2.2)
    for y, z in CELLS: p += gren(X(378), X(331.4), y, z, 19.2, B, S, B, 12, .34)                                   # unpopped core shells, noses in the mouths
    # brass armour with the slanted perforated window, both walls
    pan = [(348, 168), (404, 170), (426, 173), (438, 182), (445, 197), (445, 224), (406, 262), (384, 281), (348, 281)]
    wn = [(353, 210), (359, 204), (418, 204), (427, 210), (429, 222), (424, 231), (390, 268), (382, 273), (359, 273), (353, 267)]
    for s in (1, -1):
        p.append(ct(side(pan, s, 68, 4.6, B, 3, 1.6), pl(q(wn), s * 60, s * 80, B)))
        iw = [(X(388) + (x_ - X(388)) * .86, Z(236) + (z_ - Z(236)) * .86) for x_, z_ in q(wn)]; p.append(ct(side(wn, s, 68, 5.8, K, 2.5, 1.0), pl(iw, s * 60, s * 80, K)))
        iw = [(X(388) + (x_ - X(388)) * .9, Z(236) + (z_ - Z(236)) * .9) for x_, z_ in q(wn)]; m_ = pl(iw, s * 67.4, s * 68.6, B); ct(m_, pl(q([(340, 236), (450, 236), (450, 300), (340, 300)]), s * 60, s * 80, B))
        ho = [(359.5 + 6.2 * i + (3.1 if j % 2 else 0), 211 + 5.4 * j) for j in range(5) for i in range(11)]
        ct(m_, *[cyl('pf', P(u_, v_), 2.1, *yy(s, 60, 80), 'Y', 8) for u_, v_ in ho if u_ < 422]); p.append(m_)
        for u_, v_ in ((365, 196), (437, 191), (355, 277), (440, 212)): p += blt(u_, v_, s, 72.2, 1.9)
        p.append(rim(q([(350, 170.5), (404, 172.5), (425, 175.5), (436, 184), (442.5, 198), (442.5, 223), (404, 260), (383, 278.5), (350, 278.5)]), s, 72.4, .7, B))
        # side carry handles on the rear yoke
        z = Z(236); y = s * 108
        p.append(lx([(372, 0), (372, 6.5), (373, 8), (380, 8), (380, 0)], y, z, S, 18)); p.append(lx([(377, 0), (377, 11), (379, 13.4), (479, 13.4), (481, 11.5), (481, 0)], y, z, M['rub'], 28)); p.append(lx([(480, 0), (480, 12.2), (483, 12.2), (484, 10.4), (494, 10.4), (495, 12), (497, 12), (497, 0)], y, z, B, 22)); p.append(lx([(496, 0), (496, 10.8), (507, 10.8), (508.5, 9), (508.5, 0)], y, z, S, 20))
        for k in range(11): p.append(lx([(385 + 8.6 * k, 0), (385 + 8.6 * k, 13), (385.6 + 8.6 * k, 13.9), (390 + 8.6 * k, 13.9), (390.5 + 8.6 * k, 13), (390.5 + 8.6 * k, 0)], y, z, M['rub'], 18))
        p.append(bx([(X(508), (28, z + 8, z - 8, 2.5, 2.5)), (X(497), (28, z + 8, z - 8, 2.5, 2.5))], K, .6, s * 78)); p.append(bx([(X(508.4), (5, z + 10, z - 10, 2, 2)), (X(496.4), (5, z + 10, z - 10, 2, 2))], B, .4, s * 70))
        p.append(bx([(X(506), (7, z + 15, z + 10, 1.5, .8)), (X(482), (4.5, z + 13.6, z + 11, 1, .6))], K, .3, y))                             # thumb release
    # rear yoke: stepped brass collars
    for a_, b_, d_ in ((489, 495, 14), (495.6, 501, 9), (501.6, 508, 16)): p.append(collar(X(b_), X(a_), ind(W, d_), B, 1.8, .3))
    p.append(collar(X(507.2), X(486), ind(W, 20), K, 1)); p.append(hol(collar(X(491), X(485), ind(W, 6), K, 1.4, .3), W, 16))
    for y_ in (-33, 33):                                                                                          # back plate: brass louvre panels with lit slots, bolts
        p.append(bx([(X(509.2), (11.5, Z(171), Z(275), 4, 4)), (X(508.6), (13, Z(169.5), Z(276.5), 4.5, 4.5)), (X(506), (13, Z(169.5), Z(276.5), 4.5, 4.5))], B, .3, y_))
        for k in range(7):
            v = 183 + 13.3 * k; p.append(bx([(X(509.55), (8.4, Z(v - 4), Z(v + 4), 1.6, 1.6)), (X(508.6), (8.4, Z(v - 4), Z(v + 4), 1.6, 1.6))], K, .2, y_)); RDG.append(bx([(X(509.9), (6.6, Z(v - 1.6), Z(v + 1.6), .8, .8)), (X(509), (6.6, Z(v - 1.6), Z(v + 1.6), .8, .8))], M['vg'], 0, y_))
        p += [xbolt(X(507.2), -1, y_ * f_, Z(v), 2.6, S) for f_, v in ((.45, 166), (.45, 280))]
    # floor and spine: riveted brass keel, core shaft, agitator vanes, red heating coil
    p.append(bx([(X(488), (34, Z(302.5), Z(306.4), 1.2, 1.2)), (X(346), (34, Z(302.5), Z(306.4), 1.2, 1.2))], B, .4)); p.append(bx([(X(488), (17, Z(140), Z(143), .8, .8)), (X(346), (17, Z(140), Z(143), .8, .8))], B, .4))
    for k in range(6): p += [zlathe([(Z(143), 2.2), (Z(139.6), 2.2), (Z(139.1), 1.5)], X(358 + 24 * k), y_, S, 8) for y_ in (-12, 12)]
    zc = Z(223); p.append(lx([(345, 0), (345, 9), (488, 9), (488, 0)], 0, zc, K, 16)); p.append(lx([(449, 0), (449, 30), (451, 32), (453, 32), (453, 0)], 0, zc, K, 24)); p.append(lx([(480, 0), (480, 40), (486, 44), (486, 0)], 0, zc, K, 24))
    N = 30 * 9; coil = []
    for i in range(N):
        t = 2 * math.pi * i / N; a = 2 * math.pi * i / 9; c, s_ = math.cos(t), math.sin(t); cy, cz_ = math.copysign(45 * abs(c) ** .7, c), math.copysign(62 * abs(s_) ** .7, s_)
        coil.append((X(466) + 9.5 * math.cos(a), cy + c * 9.5 * math.sin(a), zc + cz_ + s_ * 9.5 * math.sin(a)))
    ALT.append(tb(coil, 2.0, M['cy'], 5, True))
    for k in range(6): a = math.pi * k / 3 + .3; p.append(tb([(X(466), 8 * math.cos(a), zc + 8 * math.sin(a)), (X(466), 46 * math.cos(a), zc + 60 * math.sin(a))], 1.8, B, 6))
    # popcorn packed against the glass
    kn = []; tries = 0; r = 11.5
    while len(kn) < 36 and tries < 9000:
        tries += 1; x_ = random.uniform(X(446), X(388)); f = random.random()
        if f < .7: y_ = random.choice((1, -1)) * random.uniform(54.5, 56); z_ = random.uniform(Z(292), Z(158)) if f < .5 else random.uniform(Z(292), Z(245))
        else: y_ = random.uniform(-36, 36); z_ = random.choice((Z(302) + r + 1.5, Z(143) - r - 1.5))
        if abs(y_) > 46 and (z_ > Z(142) - 24 or z_ < Z(304) + 24): continue
        if all((x_ - a) ** 2 + (y_ - b) ** 2 + (z_ - c) ** 2 > (r * 1.75) ** 2 for a, b, c in kn): kn.append((x_, y_, z_)); p += kernel(x_, y_, z_, r * random.uniform(.95, 1.12), RDG)
    log('kernels', len(kn))
    FD.append(bx([(X(490), ind(W, 13)), (X(486), ind(W, 6)), (X(478), ind(W, 1.6)), (X(468), W), (X(347), W)], M['glass'], 1.2))      # clear glass shell, softened rear shoulders
    def fitting(s):                                                                                                # valve body with knurled cap
        p.append(ycyl(418, 184, 10.5, s * 70, s * 75, K, 24)); p.append(ycyl(418, 184, 8.4, s * 74, s * 80, B, 6)); p.append(ycyl(418, 184, 6.2, s * 79, s * 88, B, 18)); p.append(ycyl(418, 184, 8, s * 87, s * 92, B, 20)); p.append(ycyl(418, 184, 3, s * 91.5, s * 93.4, K, 6))
        for k in range(20): a = math.pi * k / 10; p.append(tb([(X(418) + 8 * math.cos(a), s * 87.4, Z(184) + 8 * math.sin(a)), (X(418) + 8 * math.cos(a), s * 91.6, Z(184) + 8 * math.sin(a))], .6, B, 4))
    fitting(1); fitting(-1); gx, gz = X(429), Z(154)
    p.append(tb([(X(420), 83.5, Z(183)), (X(424), 83.5, Z(174)), (gx, 83.5, gz - 11)], 3.0, B, 10)); p += [tb([(X(421.4 + 1.5 * k) - 4.6, 83.5, Z(177 - 3 * k)), (X(421.4 + 1.5 * k) + 4.6, 83.5, Z(177 - 3 * k))], 1.0, S, 6) for k in range(3)]
    p.append(hull([[(gx + r_ * math.cos(2 * math.pi * i / 32), y_, gz + r_ * math.sin(2 * math.pi * i / 32)) for i in range(32)] for y_, r_ in ((77.5, 11), (78.5, 13.6), (87.6, 14.2), (89.2, 13.4), (89.2, 11.8), (87.4, 11.6))], B))
    p.append(hull([[(x_, y_, z_) for x_, z_ in ngon(gx, gz, 11.7, 32)] for y_ in (86.6, 87.8)], M['dial']))
    for k in range(13): a = math.radians(225 - 22.5 * k); l_ = 8.2 if k % 3 == 0 else 9.4; p.append(tb([(gx - l_ * math.cos(a), 88.1, gz + l_ * math.sin(a)), (gx - 11 * math.cos(a), 88.1, gz + 11 * math.sin(a))], .6, K if k < 10 else R, 4))
    a = math.radians(40); p.append(tb([(gx + 3 * math.cos(a), 88.3, gz - 3 * math.sin(a)), (gx - 8.4 * math.cos(a), 88.3, gz + 8.4 * math.sin(a))], .9, K, 4)); p.append(ycyl(429, 154, 1.9, 87.6, 89, B, 10))
    p.append(bx([(X(424), (3.5, Z(178), Z(188), 1, 1)), (X(412), (3.5, Z(178), Z(188), 1, 1))], B, .3, -96)); p.append(ycyl(418, 184, 3, -91, -94, B, 10))
    return join('Drum', [o for o in p if o])

TRG = [(544, 219), (552, 222), (558, 232), (558, 246), (548, 254.5), (545, 253), (551, 243), (550, 232)]
def build_all():
    materials(); O = {}
    O['Barrels'] = build_barrels(); O['Frame'] = build_frame(); O['Receiver'] = build_receiver(); O['Stock'] = build_stock(); O['Grip'] = build_grip(); O['RecoilBolt'] = build_bolt(); O['Drum'] = build_drum()
    O['Trigger'] = slabc(TRG, 4.2, 1.2, M['blk'], .6)
    O['GlowVents'] = join('GlowVents', [g for g in GP if g]); O['Glow2Drum'] = join('Glow2Drum', ALT); O['OpticFrostDrum'] = join('OpticFrostDrum', FD); O['OpticFrostVial'] = join('OpticFrostVial', FV)
    O['Decals'] = join('Decals', [mat(o, M['decal']) for o in RCD])
    tri_report(O); par = {n: 'Receiver' for n in O if n != 'Receiver'}
    return finish(O, 'Rifle', par, {'Trigger': P3(548, 221), 'RecoilBolt': P3(660, 170), 'Drum': Vector(RD_PIV)})

run(build_all, 'ppc')
