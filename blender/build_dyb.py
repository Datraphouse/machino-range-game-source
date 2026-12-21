# DYNABEAM - Mythic twin-prong arc rifle (showcase detail kit). Ref: Mythic Grade/Dynabeam.jpg (3/4 front view, perspective;
# grid refs/myth/dyb_grid.png, lower prong straightened to mirror the upper one, 0.80 mm/px, bore V 270, muzzle left).
# Parts: two prongs (steel plate with blue slots + carbon coil housing with glowing helix), emitter muzzle + engraved bronze drum
# with gold bands, four tube heads, four glowing plasma tubes (SpinCore), engraved bronze receiver top/bottom frames + rail,
# rear steel section with dark cell window, stamp, top glass cell, lightning emblem block, red-dot optic, carbon skeleton stock,
# grip, trigger, mag with steel base.
import os, math, random
import bpy, bmesh
from mathutils import Vector, Matrix
GID, ASSETS, GLB = 'dyb', 'assets_leg_dyb', 'dyb.glb'
_d = os.path.dirname(os.path.abspath(__file__))
exec(open(os.path.join(_d, 'leg_common.py'), encoding='utf8').read())
PX0, PY0, MMPX = 0, 270, 0.80
C0 = (-0.52, 0, -0.04)
def rel(dx, dy, dz): return (C0[0] + dx * 1.25, C0[1] + dy * 1.25, C0[2] + dz * 1.25)
SHOTS = {'side': (rel(0.0, 2.0, 0.0), C0), 'hero': (rel(1.1, 1.3, 0.45), C0),
         'q_front_hi': (rel(1.1, 0.9, 0.7), C0), 'q_rear_hi': (rel(-1.1, 0.9, 0.7), C0),
         'q_front_low': (rel(1.1, -1.0, -0.38), C0), 'q_rear_right': (rel(-1.1, -1.1, 0.38), C0),
         'front': (rel(2.0, 0.0, 0.0), C0), 'rear': (rel(-2.0, 0.0, 0.0), C0),
         'top': (rel(0.0, 0.001, 2.0), C0), 'under': (rel(0.0, 0.001, -2.0), C0),
         'zrcv': ((-0.58, 0.36, 0.10), (-0.66, 0, 0.0)), 'zfront': ((0.02, 0.40, 0.08), (-0.20, 0, 0.0)), 'zrear': ((-0.86, -0.42, 0.06), (-0.92, 0, -0.06))}
GROUPS = {'upper': ['Prongs', 'Barrel', 'SpinCore', 'Optic', 'GlowVents', 'GlowLens', 'GlassTubes', 'GlowArcTubes'], 'lower': ['Receiver', 'Rear', 'Trigger', 'Mag', 'RecoilBolt'], 'attach': ['Stock', 'Grip']}
exec(open(os.path.join(_d, 'fcb_helpers.txt'), encoding='utf8').read())
exec(open(os.path.join(_d, 'leg_detail.py'), encoding='utf8').read())
_src = open(os.path.join(_d, 'form3d.py'), encoding='utf8').read()
_i = _src.index('def pocket'); _j = _src.index('def gear_badge')
exec(_src[_i:_j].replace('for k in range(8):', 'for k in range(2):').replace('t = k / 8', 't = k / 2'))
random.seed(7141)

def materials():
    base_materials()
    M['slv'] = wornH('dyb_slv', '#8a8e94', '#6c7076', metal=1.0, rough=0.26, wear='#d4d8de', edge=1.5, scratch=0.8, dirt=0.5, seed=71411)
    M['brz'] = wornH('dyb_brz', '#7a6a44', '#5c4e30', metal=1.0, rough=0.3, wear='#d8c080', edge=1.5, scratch=0.6, dirt=0.6, seed=71412)
    M['gld'] = wornH('dyb_gld', '#c0a058', '#98783a', metal=1.0, rough=0.22, wear='#f0dca0', edge=1.5, scratch=0.5, dirt=0.4, seed=71413)
    M['cf'] = wornH('dyb_cf', '#18191c', '#26282c', metal=0.3, rough=0.32, wear='#50525a', edge=1.0, scratch=0.5, dirt=0.4, seed=71414)
    M['blk'] = wornH('dyb_blk', '#202226', '#2c2e34', metal=0.6, rough=0.3, wear='#6a6c74', edge=1.2, scratch=0.6, seed=71415)
    M['stl'] = M['slv']; M['scl'] = M['blk']; M['gun'] = M['slv']
    energy('lens', '#0a2a3a', 1.0); energy('vg', '#30e0ff', 3.2); energy('cy', '#3aa0ff', 2.2); energy('tp', '#b0f0ff', 3.0)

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
def line(pts, y, m, rr=0.45): return mat(tube_path('ln', [V3(u, v, y) for u, v in pts], rr, m, 5), m)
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
    return mat(tube_path('sp', pts, rr, m, 6), m)

def scrolls(box, sgn, y, seed, n=10, r=10):
    """flowing gold acanthus: sine vines across the panel with scroll curls budding off them"""
    random.seed(seed); u0, v0, u1, v1 = box; out = []; H = v1 - v0
    rows = max(1, int(H // (r * 2.6)))
    for j in range(rows):
        vc = v0 + H * (j + 0.5) / rows; ph = random.uniform(0, 6.28); per = r * 5.0
        pts = [(u, vc + r * 0.8 * math.sin(ph + (u - u0) / per * 6.28)) for u in [u0 + 2 + (u1 - u0 - 4) * i / 60 for i in range(61)]]
        out.append(line(pts, y, M['gld'], 0.6))
        for i in range(4, 60, 7):
            cu, cv = pts[i]; up = 1 if (i // 7) % 2 else -1
            cr = r * random.uniform(0.55, 0.8); cv2 = min(max(cv + up * cr, v0 + cr), v1 - cr)
            out.append(spiral(cu + cr * 0.3, cv2, cr, 1.5, sgn, y, M['gld'], 0.5, up))
            out.append(mat(tube_path('lf', [V3(cu, cv, y), V3(cu + cr * 0.6, (cv + cv2) / 2 - up * 2, y), V3(cu + cr * 1.2, cv2 + up * cr * 0.6, y)], 0.45, M['gld'], 5), M['gld']))
    return out

def ring(cu, cv, r, y, m, rr=0.5, n=32): return mat(tube_path('rg', [V3(cu + r * math.cos(i * 2 * math.pi / n), cv + r * math.sin(i * 2 * math.pi / n), y) for i in range(n + 1)], rr, m, 6), m)
def band(u0, u1, vt, vb, hw, m, grow=1.2, ch=3.0):
    return mat(oloft('bd', ostep(u0, u1, vt - grow / MMPX, vb + grow / MMPX, hw + grow, ch, ch), crown=0.6, sh=0.45), m)
def filigree(box, sgn, y, seed, r=7):
    u0, v0, u1, v1 = box
    return [line([(u0, v0), (u1, v0), (u1, v1), (u0, v1), (u0, v0)], y, M['gld'], 0.5)] + scrolls((u0 + 3, v0 + 3, u1 - 3, v1 - 3), sgn, y, seed, 6, r)

HW = 38.0
def coil(u0, u1, vc, r, y, m, turns=9, rr=1.4):              # glowing helix seen through a window
    n = turns * 14; pts = [V3(u0 + (u1 - u0) * i / n, vc + r * math.sin(i / 14 * 2 * math.pi), y + 4.0 * math.cos(i / 14 * 2 * math.pi)) for i in range(n + 1)]
    return mat(tube_path('cl', pts, rr, m, 5), m)

def prong(vt, vb, up):                                       # steel plate side + carbon coil housing; up=+1 upper prong (plate on top)
    p = []
    vp0, vp1 = (vt, vt + 62) if up > 0 else (vb - 62, vb)        # steel plate band
    vw0, vw1 = (vt + 70, vb) if up > 0 else (vt, vb - 70)       # coil housing band
    tip = 70 if up > 0 else 95
    pl = oloft('Prongs', ostep(tip, 528, vp0, vp1, 20.0, 12.0 if up > 0 else 5.0, 5.0 if up > 0 else 12.0, 17.0, vp0 + 6, vp1 - 4), crown=0.62, sh=0.42)
    pocket(pl, rrect(160, vp0 + 18, 495, vp1 - 18, 6), 20.0, 3.0, (1, -1), 0.6)
    p.append(mat(pl, M['slv']))
    p.append(mat(bevel(cprism('nose', cp([(tip - 2, vp0), (tip + 40, vp0), (tip + 60, vw1 if up > 0 else vw0), (tip + 26, vw1 if up > 0 else vw0)] if up > 0 else
                                        [(tip + 26, vw0), (tip + 60, vw0), (tip + 40, vp1), (tip - 2, vp1)], 2), 24.0, 6.0), 0.5, 1), M['cf']))
    hs = oloft('cw', ostep(tip + 40, 520, vw0, vw1, 38.0, 11.0, 11.0, 35.0, vw0 + 4, vw1 - 4), crown=0.6, sh=0.45)
    through(hs, rrect(235, vw0 + 10, 505, vw1 - 10, 5), ch=0.6, hw=40) if False else pocket(hs, rrect(235, vw0 + 10, 505, vw1 - 10, 5), 38.0, 34.0, (1, -1), 0.6)
    p.append(mat(hs, M['cf']))
    for sgn in (1, -1):
        for k in range(3): GP.append(mat(bevel(cprism('sl', cp(rrect(255 + k * 75, (vp0 + vp1) / 2 - 3, 315 + k * 75, (vp0 + vp1) / 2 + 3, 2), 0.3), 0.8, 0.2, sgn * 18.4), 0.1, 1), M['vg']))
        p.append(PL(rrect(165, vp0 + 22, 490, vp1 - 22, 4), sgn, 18.0, M['blk'], 0.5, 0.2))
        p.append(mat(bevel(cprism('cb', cp(rrect(236, vw0 + 11, 504, vw1 - 11, 4), 0.3), 0.6, 0.1, sgn * 4.4), 0.1, 1), M['cf']))
        GP.append(coil(240, 500, (vw0 + vw1) / 2, (vw1 - vw0) / 2 - 16, sgn * 16.0, M['vg'], 10))
        for u in (235, 370, 505): p.append(mat(bevel(gbox('rb', X(u + 4), X(u - 4), *yy(sgn, 4.0, 37.0), Z(vw0 + 2), Z(vw1 - 2)), 0.5, 1), M['slv']))
    return p

def build_prongs():
    return J('Prongs', prong(115, 255, 1) + prong(285, 425, -1))

def build_barrel():                                          # emitter muzzle + engraved bronze drum
    p = [mat(plathe('Barrel', [(X(462), 0), (X(462), 20.0), (X(470), 30.0), (X(520), 30.0), (X(540), 36.0), (X(560), 36.0), (X(560), 0)], 40, Z(270)), M['slv'])]
    p.append(mat(plathe('em', [(X(458), 0), (X(458), 12.0), (X(464), 16.0), (X(464), 0)], 32, Z(270)), M['blk']))
    GP.append(mat(plathe('er', [(X(459), 9.0), (X(459), 13.5), (X(461), 13.5), (X(461), 9.0)], 32, Z(270)), M['vg']))
    GP.append(mat(plathe('eb', [(X(598), 37.0), (X(598), 40.0), (X(606), 40.0), (X(606), 37.0)], 32, Z(270)), M['vg']))
    p.append(mat(plathe('dr0', [(X(560), 0), (X(560), 38.0), (X(620), 38.0), (X(625), 42.0), (X(790), 42.0), (X(800), 36.0), (X(800), 0)], 40, Z(270)), M['slv']))
    p.append(mat(plathe('drum', [(X(632), 41.0), (X(632), 44.5), (X(782), 44.5), (X(782), 41.0)], 40, Z(270)), M['brz']))
    for k in range(5):
        u = 640 + k * 34
        p.append(mat(plathe('db', [(X(u), 44.0), (X(u), 45.6), (X(u + 3), 45.6), (X(u + 3), 44.0)], 40, Z(270)), M['gld']))
    for sgn in (1, -1):
        p += scrolls((572, 250, 616, 290), sgn, sgn * 38.6, 31 + (sgn > 0), 3, 6)
        p.append(blob('bs', 656, 270, sgn * 43.0, 6.0, 2.0, 6.0, M['slv'], 12))
    for k in range(4):                                       # 4 tube heads
        v = 238 + k * 21
        p.append(mat(bevel(cyl('th', 'X' if False else 'Y', 9.0, 9.0, 0, 0), 0.1, 1), M['slv']) if False else None)
        p.append(mat(plathe('hd', [(X(796), 0), (X(796), 9.5), (X(840), 9.5), (X(844), 7.0), (X(844), 0)], 16, Z(v), 0.0), M['slv']))
    return J('Barrel', [q for q in p if q])

TUBES = [[(830, 238, 0), (866, 226, 8), (900, 198, 14), (945, 194, 16), (985, 214, 12), (1008, 232, 8)],
         [(830, 259, 0), (870, 250, -10), (910, 228, -19), (955, 236, -19), (992, 248, -11), (1008, 252, -7)],
         [(830, 281, 0), (870, 292, 10), (910, 314, 19), (955, 306, 19), (992, 292, 11), (1008, 288, 7)],
         [(830, 302, 0), (866, 314, -8), (900, 324, -14), (945, 322, -16), (985, 314, -12), (1008, 306, -8)]]
def tpts(tb, n=40):                                          # smooth Catmull-Rom through the control points
    P = [V3(u, v, y) for u, v, y in tb]; out = []
    for i in range(len(P) - 1):
        p0, p1, p2, p3 = P[max(i - 1, 0)], P[i], P[i + 1], P[min(i + 2, len(P) - 1)]
        for k in range(n // (len(P) - 1)):
            t = k / (n // (len(P) - 1))
            out.append(0.5 * (2 * p1 + (-p0 + p2) * t + (2 * p0 - 5 * p1 + 4 * p2 - p3) * t * t + (-p0 + 3 * p1 - 3 * p2 + p3) * t ** 3))
    out.append(P[-1]); return out
TUBE_OBJS = {}
def build_spin():                                            # core spindle the tubes feed + sockets; tubes are separate glass/arc objects
    p = [mat(plathe('SpinCore', [(X(840), 0), (X(840), 14.0), (X(990), 14.0), (X(990), 0)], 16, Z(270)), M['blk'])]
    for k in range(6): p.append(mat(plathe('sr', [(X(850 + k * 24), 13.5), (X(850 + k * 24), 16.0), (X(858 + k * 24), 16.0), (X(858 + k * 24), 13.5)], 16, Z(270)), M['slv']))
    glass, arcs, sock = [], [], []
    for tb in TUBES:
        pts = tpts(tb)
        glass.append(mat(tube_path('GlassTube', pts, 9.5, M['cy'], 14), M['cy']))
        arcs.append(mat(tube_path('GlowArcT', pts, 1.6, M['tp'], 6), M['tp']))
        u, v, y = tb[-1]
        sock.append(mat(bevel(plathe('sk', [(X(990), 9.0), (X(990), 13.0), (X(1002), 13.0), (X(1002), 9.0)], 20, Z(v), y), 0.4, 1), M['slv']))
        u, v, y = tb[0]
        sock.append(mat(bevel(plathe('sh', [(X(838), 9.0), (X(838), 12.5), (X(850), 12.5), (X(850), 9.0)], 20, Z(v), y), 0.4, 1), M['gld']))
    TUBE_OBJS['GlassTubes'] = join('GlassTubes', glass); TUBE_OBJS['GlowArcTubes'] = join('GlowArcTubes', arcs)
    p += sock
    return J('SpinCore', p)

RT = [(520, 110, 172, 28.0), (545, 104, 172, 33.0), (760, 104, 172, 38.0), (990, 106, 172, 36.0), (1000, 150, 172, 34.0)]
RB = [(520, 330, 416, 30.0), (545, 330, 424, 35.0), (760, 330, 440, 40.0), (1000, 330, 400, 36.0)]
def build_receiver():                                        # engraved bronze top + bottom frames, open core
    p = []
    for st, ct, cb in ((RT, 26.0, 8.0), (RB, 8.0, 26.0)):
        o = oloft('Receiver', [(X(u), Z(vt), Z(vb), hw, ct, cb) for u, vt, vb, hw in st], crown=0.62, sh=0.42)
        p.append(mat(o, M['slv']))
    for sgn in (1, -1):
        y = sgn * 42.0
        for (box, sd) in (((560, 122, 975, 158), 41), ((560, 344, 755, 404), 43), ((765, 344, 990, 388), 45)):
            p.append(PL(rrect(*box, 4), sgn, 36.0, M['brz'], 1.0, 0.3))
            p += scrolls((box[0] + 6, box[1] + 4, box[2] - 6, box[3] - 4), sgn, sgn * 37.2, sd + (sgn > 0), 4, 7)
        p.append(PL(rrect(535, 175, 1000, 186, 3), sgn, 30.0, M['blk'], 0.8, 0.2) if False else None)
        for k in range(3): p.append(mat(bevel(gbox('rib', X(830 + k * 50 + 10), X(830 + k * 50), *yy(sgn, 0.0, 41.0), Z(172) + 0.0, Z(176)), 0.3, 1), M['slv']) if False else None)
        p.append(PL(rrect(588, 176, 652, 184, 2), sgn, 34.0, M['blk'], 0.6, 0.2) if False else None)
    p.append(drail(560, 800, 104, 12.0, M['slv'], 14, 4.0))
    p.append(mat(bevel(gbox('web', X(1000), X(805), -3.0, 3.0, Z(172), Z(330)), 0.6, 1), M['blk']))   # centre web behind the tubes
    return J('Receiver', [q for q in p if q])

def build_rear():                                            # rear steel section + window + glass cell + lightning block
    p = []
    r = oloft('Rear', ostep(990, 1185, 150, 330, 40.0, 26.0, 22.0, 37.0, 154, 326), crown=0.6, sh=0.42)
    pocket(r, rrect(1010, 198, 1180, 250, 5), 40.0, 10.0, (1, -1), 0.6)
    p.append(mat(r, M['slv']))
    p.append(mat(oloft('blk', ostep(1180, 1316, 100, 326, 44.0, 30.0, 26.0, 36.0, 110, 320), crown=0.55, sh=0.42), M['slv']))
    p.append(mat(plathe('cell', [(X(1066), 0), (X(1066), 14.0), (X(1184), 14.0), (X(1184), 0)], 24, Z(136)), M['slv']))
    GP.append(mat(plathe('cg', [(X(1080), 0), (X(1080), 15.0), (X(1170), 15.0), (X(1170), 0)], 24, Z(136)), M['cy']))
    for sgn in (1, -1):
        p.append(mat(plathe('rc', [(X(1014), 0), (X(1014), 18.0), (X(1176), 18.0), (X(1176), 0)], 20, Z(224)), M['cf']) if sgn > 0 else None)
        p += dstamp(['DYNABEAM // MK-IV', 'ARC CELL 40 kJ', 'LOT 2207'], 1150, 216, sgn, 30.0, 50.0, M['slv'])
        p.append(PL(rrect(990, 266, 1180, 280, 3), sgn, 40.0, M['brz'], 0.8, 0.2))
        p.append(PL(rrect(1196, 280, 1312, 320, 4), sgn, 42.0, M['blk'], 0.8, 0.3))
        p.append(line([(1250, 135), (1300, 160)], sgn * 42.4, M['slv'], 0.8))
        p.append(line([(1266, 145), (1290, 182), (1270, 182), (1296, 222)], sgn * 42.6, M['blk'], 1.0))
        p.append(ring(1275, 180, 28, sgn * 42.5, M['blk'], 0.7, 18))
        p += dscrews([(1030, 290)], sgn, 40.0, 1.5, M['slv'], 0.9)
        GP.append(mat(bevel(cprism('lc', cp(rrect(1000, 254, 1028, 262, 3), 0.3), 0.6, 0.1, sgn * 40.4), 0.1, 1), M['vg']))
    return J('Rear', [q for q in p if q])

def build_stock():                                           # carbon skeleton: rear strut + bottom shoe
    p = [mat(bevel(cprism('Stock', cp([(1225, 300), (1292, 300), (1290, 336), (1092, 482), (1058, 470)], 6), 22.0, 7.0), 0.5, 1), M['cf'])]
    p.append(mat(bevel(cprism('sh', cp([(1040, 458), (1100, 462), (1098, 488), (1046, 486)], 5), 24.0, 7.0), 0.5, 1), M['cf']))
    for sgn in (1, -1): p.append(line([(1240, 318), (1080, 468)], sgn * 22.2, M['slv'], 0.8))
    return J('Stock', p)

def build_grip():
    p = [mat(bevel(cprism('Grip', cp([(990, 326), (1046, 326), (1084, 470), (1046, 486), (1022, 420)], 6), 19.0, 6.0), 0.5, 1), M['cf'])]
    for sgn in (1, -1): p.append(dknurl(1000, 1060, 350, 460, sgn, 19.0, 8, M['blk'], vertical=False, t=0.7, rib=0.6))
    return J('Grip', p)

def build_mag():
    p = [mat(bevel(cprism('Mag', cp([(780, 410), (930, 410), (930, 530), (920, 542), (790, 542), (780, 530)], 5), 26.0, 11.0), 0.5, 1), M['blk'])]
    p.append(mat(bevel(cprism('mb', cp(rrect(778, 528, 932, 546, 4), 2), 28.0, 6.0), 0.5, 1), M['slv']))
    for sgn in (1, -1):
        p.append(PL([(860, 440), (912, 440), (912, 470), (880, 500), (860, 500)], sgn, 26.0, M['slv'], 0.8, 0.3))
        GP.append(mat(bevel(cprism('mw', cp(rrect(800, 450, 840, 456, 2), 0.2), 0.5, 0.1, sgn * 26.4), 0.1, 1), M['vg']))
    return J('Mag', p)

def build_optic():
    p = [mat(bevel(cprism('Optic', cp([(812, 84), (948, 84), (946, 100), (814, 100)], 3), 14.0, 4.0), 0.4, 1), M['slv'])]
    p.append(mat(bevel(cprism('oh', cp([(862, 30), (940, 30), (946, 84), (850, 84)], 5), 13.0, 4.0), 0.4, 1), M['blk']))
    GL.append(mat(bevel(cprism('og', cp(rrect(872, 40, 932, 76, 6), 0.5), 13.6, 0.0), 0.1, 1), M['lens']))
    for sgn in (1, -1):
        GP.append(ring(921, 58, 9.0, sgn * 14.0, M['vg'], 0.7, 16))
        GP.append(mat(bevel(cprism('oc', cp(rrect(880, 50, 896, 66, 3), 0.3), 0.6, 0.1, sgn * 13.8), 0.1, 1), M['vg']))
        p += dscrews([(826, 92), (936, 92)], sgn, 14.0, 1.1, M['blk'], 0.7)
    p.append(mat(bevel(gbox('om', X(930), X(830), -10.0, 10.0, Z(104), Z(98)), 0.3, 1), M['blk']))
    return J('Optic', p)

TRG = [(966, 300), (980, 300), (984, 330), (976, 350), (968, 346), (972, 328)]
def build_guard():
    return J('Guard', [mat(bevel(cprism('gd', cp([(936, 400), (1000, 400), (1004, 410), (940, 410)], 0.5), 7.0, 2.0), 0.3, 1), M['cf'])])

def build_all():
    materials()
    O = {}
    O['Prongs'] = build_prongs(); O['Barrel'] = build_barrel(); O['SpinCore'] = build_spin(); O['Receiver'] = build_receiver()
    O['Rear'] = build_rear(); O['Stock'] = build_stock(); O['Grip'] = build_grip(); O['Mag'] = build_mag(); O['Optic'] = build_optic()
    O['Trigger'] = mat(bevel(cprism('Trigger', cp(TRG, 1.0), 3.5, 1.0), 0.2, 1), M['slv'])
    O['RecoilBolt'] = mat(bevel(cprism('RecoilBolt', cp(rrect(1100, 186, 1150, 196, 3), 1.0), 41.6, 1.0), 0.2, 1), M['blk'])
    O.update(TUBE_OBJS)
    O['GlowVents'] = join('GlowVents', [g for g in GP if g])
    if any(GL): O['GlowLens'] = join('GlowLens', [g for g in GL if g])
    tri_report(O)
    par = {n: 'Receiver' for n in O if n != 'Receiver'}
    return finish(O, 'Rifle', par, {'Trigger': P3(972, 302), 'Mag': P3(855, 410), 'RecoilBolt': P3(1125, 191), 'SpinCore': P3(915, 270)})

run(build_all, 'dyb')
