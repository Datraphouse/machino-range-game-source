# DAMN FINE - Mythic thunder bullpup (showcase detail kit). Ref: Mythic Grade/Damn Fine.jpg (3/4 side, de-sheared grid refs/myth/dmf_grid.png,
# 0.78 mm/px, bore V 188, muzzle left). Parts: square carbon emitter barrel (crenellated muzzle slots, bore, cyan rings, dot-matrix glow disc,
# lightning, screws); collar; open lightning frame (carbon top shroud with vents + front sight, two gunmetal rails, cyan core tube in glass,
# gold engraved block, gas cylinder, carbon lower handguard with black plate, rivets, glow edge); gunmetal receiver with gold-framed
# engraved carbon panel (scrolls, two gold bolts), charging knob, cyan port in gold ring, lever, slots, stamps, rail; red-dot optic with
# cyan glass + arcs; carbon stock with THUNDEROUS RAGE plate, engraved panel, gold butt plate + black pad, sling loop; black mag with gold
# outline + ribs; rubber grip with ridges + lightning; carbon D-handle guard. Moving: Trigger, Mag, RecoilBolt, SpinCore.
import os, math, random
import bpy
from mathutils import Vector, Matrix
GID, ASSETS, GLB = 'dmf', 'assets_leg_dmf', 'dmf.glb'
_d = os.path.dirname(os.path.abspath(__file__))
exec(open(os.path.join(_d, 'leg_common.py'), encoding='utf8').read())
PX0, PY0, MMPX = 0, 188, 0.78
C0 = (-0.40, 0, -0.05)
def rel(dx, dy, dz): return (C0[0] + dx * 1.8, C0[1] + dy * 1.8, C0[2] + dz * 1.8)
SHOTS = {'side': (rel(0.0, 2.0, 0.0), C0), 'hero': (rel(1.1, 1.3, 0.45), C0),
         'q_front_hi': (rel(1.1, 0.9, 0.7), C0), 'q_rear_hi': (rel(-1.1, 0.9, 0.7), C0),
         'q_front_low': (rel(1.1, -1.0, -0.38), C0), 'q_rear_right': (rel(-1.1, -1.1, 0.38), C0),
         'front': (rel(2.0, 0.0, 0.0), C0), 'rear': (rel(-2.0, 0.0, 0.0), C0),
         'top': (rel(0.0, 0.001, 2.0), C0), 'under': (rel(0.0, 0.001, -2.0), C0)}
GROUPS = {'upper': ['Barrel', 'Frame', 'Optic', 'GlowVents', 'GlowLens'], 'lower': ['Receiver', 'Trigger', 'Guard', 'RecoilBolt', 'SpinCore'], 'attach': ['Stock', 'Grip', 'Mag']}
exec(open(os.path.join(_d, 'fcb_helpers.txt'), encoding='utf8').read())
exec(open(os.path.join(_d, 'leg_detail.py'), encoding='utf8').read())
_src = open(os.path.join(_d, 'form3d.py'), encoding='utf8').read()
_i = _src.index('def pocket'); _j = _src.index('def gear_badge')
exec(_src[_i:_j].replace('for k in range(8):', 'for k in range(2):').replace('t = k / 8', 't = k / 2'))
random.seed(9908)

def materials():
    base_materials()
    M['cf'] = wornH('dmf_cf', '#16171a', '#26272c', metal=0.3, rough=0.32, wear='#4c4c56', edge=1.2, scratch=0.5, dirt=0.4, seed=99981)
    M['gun'] = wornH('dmf_gun', '#55585e', '#40434a', metal=0.9, rough=0.3, wear='#a8acb4', edge=1.8, scratch=1.0, dirt=0.6, seed=99982)
    M['blk'] = wornH('dmf_blk', '#161618', '#0e0e10', metal=0.7, rough=0.34, wear='#55565e', edge=1.5, scratch=0.7, seed=99983)
    M['gld'] = wornH('dmf_gld', '#b8924a', '#94722e', metal=1.0, rough=0.24, wear='#f2d896', edge=1.6, scratch=0.7, dirt=0.5, seed=99984)
    M['grp'] = wornH('dmf_grp', '#1a1a1e', '#232328', metal=0.1, rough=0.62, wear='#4a4a50', edge=1.2, seed=99985)
    energy('lens', '#1a7f88', 1.0); energy('vg', '#30f0ff', 7.0); energy('cy', '#20c0d0', 3.0); energy('tp', '#a0ffff', 4.0)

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
    return [scr(x, y, sgn, d, d + 0.8, r, m), mat(gbox('ss', X(x) - r * 1.8, X(x) + r * 1.8, *yy(sgn, d + 0.5, d + 1.0), Z(y) - 0.25, Z(y) + 0.25), M['blk'])]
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







import random
from mathutils import Vector
import random
from mathutils import Vector
import random
from mathutils import Vector
import random
from mathutils import Vector
def xtube(u0, u1, v, r, m, n=24): return mat(bevel(plathe('xt', [(X(u0), 0), (X(u0), r), (X(u1), r), (X(u1), 0)], n, Z(v)), 0.3, 1), m)
def blk(u0, u1, v0, v1, hw, m, ch=0.4): return mat(bevel(gbox('bk', X(u1), X(u0), -hw, hw, Z(v1), Z(v0)), ch, 1), m)
def V3(u, v, y): return Vector((X(u), y, Z(v)))

def blob(name, u, v, y, rx, ry, rz, m, seg=14, rough=0.0, rot=0.0, seed=1):
    """ellipsoid (radii mm) at image px (u, v) and side offset y; optional fur jitter + tilt about Y"""
    bm = bmesh.new(); bmesh.ops.create_uvsphere(bm, u_segments=seg, v_segments=max(6, seg * 2 // 3), radius=1.0)
    rnd = random.Random(seed)
    for vt in bm.verts:
        j = 1.0 + (rnd.uniform(-rough, rough) if rough else 0)
        x, yy_, z = vt.co.x * rx * j, vt.co.y * ry * j, vt.co.z * rz * j
        c, s_ = math.cos(rot), math.sin(rot)
        vt.co = Vector((X(u) + x * c - z * s_, y + yy_, Z(v) + x * s_ + z * c))
    ob = mk(name, bm); return mat(ob, m)

def rat(hu, hv, L, H, sgn, m, seed, eye=True, crouch=0.0):
    """relief rat facing -X image (head at hu, hv); L, H body size in px. Half-sunk into the slide at |y|=13."""
    random.seed(seed); y0 = sgn * 13.5; out = []; k = MMPX
    out.append(blob('rb', hu + L * 0.55, hv + H * 0.18, y0, L * 0.30 * k, 8.0, H * 0.36 * k, m, 18, 0.06, -0.12, seed))      # torso
    out.append(blob('rh', hu + L * 0.82, hv + H * 0.24 + crouch, y0, L * 0.19 * k, 8.4, H * 0.34 * k, m, 16, 0.06, 0.1, seed + 1))  # haunch
    out.append(blob('hd', hu + L * 0.13, hv, y0 + sgn * 0.8, L * 0.14 * k, 7.0, H * 0.2 * k, m, 16, 0.03, 0.25, seed + 2))     # head
    out.append(blob('sn', hu - L * 0.02, hv + H * 0.06, y0 + sgn * 0.6, L * 0.08 * k, 4.6, H * 0.09 * k, m, 12, 0.02, 0.35, seed + 3))  # snout
    for dy in (1.0, -1.0):
        out.append(blob('ear', hu + L * 0.2, hv - H * 0.2, y0 + sgn * (1.5 + 3.4 * dy), 3.6, 1.2, 4.2, m, 10, 0.0, 0.0, seed + 4))
    for (fu, fv) in ((0.18, 0.42), (0.36, 0.46), (0.74, 0.5)):
        out.append(blob('paw', hu + L * fu, hv + H * fv, y0 + sgn * 1.5, 3.2, 3.0, 2.0, m, 10, 0.05, 0.0, seed + 5))
    tail = [V3(hu + L * (0.95 + 0.06 * t), hv + H * (0.3 + 0.35 * t) + 14 * math.sin(t * 3.0), y0 + sgn * (2.0 - t)) for t in [i / 10 for i in range(11)]]
    out.append(mat(tube_path('tail', tail, 1.3, m, 8), m))
    # fur grooves: thin ridges along the torso
    if eye: GP.append(blob('eye', hu + L * 0.08, hv - H * 0.04, y0 + sgn * 6.4, 1.7, 1.3, 1.5, M['vg'], 10))
    return out

def spiral(cu, cv, r0, turns, sgn, y, m, rr=0.9, flip=1):
    pts = []
    for i in range(int(turns * 16) + 1):
        a = flip * i / 16 * 2 * math.pi; r = r0 * (1 - i / (turns * 16) * 0.85)
        pts.append(V3(cu + r * math.cos(a), cv + r * math.sin(a), y))
    return mat(tube_path('sp', pts, rr, m, 6), m)

def vein(pts_px, sgn, y, r=0.9):
    random.seed(len(pts_px) * 7 + int(pts_px[0][0]))
    P_ = [V3(u + random.uniform(-3, 3), v + random.uniform(-3, 3), y) for u, v in pts_px]
    GP.append(mat(tube_path('vn', P_, r, M['vg'], 6), M['vg']))


def ring(cu, cv, r, y, m, rr=0.5, a0=0.0, a1=2 * math.pi, n=48):
    return mat(tube_path('rg', [V3(cu + r * math.cos(a0 + (a1 - a0) * i / n), cv + r * math.sin(a0 + (a1 - a0) * i / n), y) for i in range(n + 1)], rr, m, 6), m)
def line(pts, y, m, rr=0.45): return mat(tube_path('ln', [V3(u, v, y) for u, v in pts], rr, m, 5), m)
def star(u, v, y, m, r=0.8): return blob('st', u, v, y, r, 0.5, r, m, 8)

def astrolabe(cu, cv, R, sgn, y, clip, seed):
    """gold engraved astrolabe: rings, ticks, spokes, constellations; clip(u,v)->bool keeps points on the panel"""
    random.seed(seed); p = []; yy_ = sgn * y; k = 1 / MMPX
    for f in (1.0, 0.82, 0.55, 0.3):
        pts = [(cu + R * f * math.cos(t * 2 * math.pi / 64), cv + R * f * math.sin(t * 2 * math.pi / 64)) for t in range(65)]
        seg = []
        for q in pts:
            if clip(*q): seg.append(q)
            else:
                if len(seg) > 2: p.append(line(seg, yy_, M['gld'], 0.5))
                seg = []
        if len(seg) > 2: p.append(line(seg, yy_, M['gld'], 0.5))
    for t in range(24):                                              # ticks between the outer rings
        a = t * 2 * math.pi / 24; q0 = (cu + R * 0.84 * math.cos(a), cv + R * 0.84 * math.sin(a)); q1 = (cu + R * 0.98 * math.cos(a), cv + R * 0.98 * math.sin(a))
        if clip(*q0) and clip(*q1): p.append(line([q0, q1], yy_, M['gld'], 0.35))
    for t in range(8):
        a = t * math.pi / 4; q0 = (cu + R * 0.32 * math.cos(a), cv + R * 0.32 * math.sin(a)); q1 = (cu + R * 0.54 * math.cos(a), cv + R * 0.54 * math.sin(a))
        if clip(*q0) and clip(*q1): p.append(line([q0, q1], yy_, M['gld'], 0.35))
    if clip(cu, cv): p.append(blob('ctr', cu, cv, yy_, 2.4, 0.6, 2.4, M['gld'], 10))
    for c in range(4):                                               # constellations in the ring band
        a = random.uniform(0, 2 * math.pi); rr = R * random.uniform(0.6, 0.78)
        pts = [(cu + rr * math.cos(a + i * 0.12) + random.uniform(-6, 6), cv + rr * math.sin(a + i * 0.12) + random.uniform(-6, 6)) for i in range(4)]
        if all(clip(*q) for q in pts):
            p.append(line(pts, yy_, M['gld'], 0.25)); p += [star(u, v, yy_, M['gld'], 0.7) for u, v in pts]
    return p


def Path_in(poly, u, v):
    c = False; n = len(poly)
    for i in range(n):
        x1, y1 = poly[i]; x2, y2 = poly[(i + 1) % n]
        if (y1 > v) != (y2 > v) and u < (x2 - x1) * (v - y1) / (y2 - y1 + 1e-9) + x1: c = not c
    return c


BV = 188
def bolt(u, v, sz, y, m):                                             # lightning-bolt glyph
    pts = [(u, v - sz), (u + sz * 0.55, v - sz), (u + sz * 0.1, v - sz * 0.05), (u + sz * 0.5, v - sz * 0.05), (u - sz * 0.35, v + sz), (u - sz * 0.05, v + sz * 0.1), (u - sz * 0.45, v + sz * 0.1)]
    return mat(bevel(cprism('bo', cp(pts, 0.3), 0.8, 0.2, y), 0.1, 1), m)
def zap(u0, u1, v, amp, y, seed, r=0.7, n=14):                         # cyan lightning arc
    random.seed(seed); pts = [V3(u0 + (u1 - u0) * i / n, v + (random.uniform(-amp, amp) if 0 < i < n else 0), y) for i in range(n + 1)]
    GP.append(mat(tube_path('zp', pts, r, M['vg'], 6), M['vg']))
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

def build_barrel():                                                   # square emitter barrel with cyan core
    p = []
    br = oloft('Barrel', ostep(10, 30, 160, 216, 16.0, 9, 9, 18.0, 158, 218) + ostep(30, 212, 158, 218, 18.0, 9, 9, 18.0, 158, 218), crown=0.7, sh=0.5)
    for k in range(4): through(br, rrect(12, 166 + k * 13, 24, 172 + k * 13, 1), ch=0.2, hw=30)   # crenellated muzzle slots
    p.append(mat(br, M['cf']))
    p.append(mat(plathe('bore', [(X(4), 0), (X(4), 8.0), (X(40), 8.0), (X(40), 0)], 20, Z(BV)), M['blk']))
    for sgn in (1, -1):
        p.append(PL(rrect(44, 170, 206, 206, 3), sgn, 17.0, M['blk'], 1.2, 0.4))
        GP.append(mat(bevel(cprism('rb', cp(rrect(36, 160, 42, 216, 1), 0.3), 1.0, 0.2, sgn * 18.6), 0.05, 1), M['vg']))
        GP.append(mat(bevel(cprism('rb', cp(rrect(182, 160, 188, 216, 1), 0.3), 1.0, 0.2, sgn * 18.6), 0.05, 1), M['vg']))
        for i in range(5):                                             # dot-matrix glow disc
            for j in range(5):
                if (i - 2) ** 2 + (j - 2) ** 2 <= 5: GP.append(blob('dm', 148 + i * 4, 180 + j * 4, sgn * 18.3, 1.2, 0.6, 1.2, M['vg'], 8))
        zap(48, 140, 188, 7, sgn * 18.3, 3 + (sgn > 0)); zap(168, 204, 186, 5, sgn * 18.3, 5 + (sgn > 0), 0.6, 6)
        p += dscrews([(48, 174), (200, 174)], sgn, 18.0, 1.2, M['gld'], 0.8)
    p.append(mat(bevel(cprism('cl', cp(rrect(208, 150, 228, 226, 3), 1.0), 22.0, 7.0), 0.3, 1), M['gun']))
    return J('Barrel', p)

def build_frame():                                                    # open lightning frame + top shroud + lower handguard
    p = []
    top = oloft('Frame', ostep(214, 240, 136, 162, 16.0, 4, 3, 20.0, 128, 162) + ostep(240, 560, 128, 162, 20.0, 5, 3, 22.0, 118, 162), crown=0.75, sh=0.5)
    dvents(top, 260, 22, 10, 132, 146, 6, hw=8.0) if False else None
    p.append(mat(top, M['cf']))
    for k in range(9): p.append(mat(bevel(gbox('rib', X(266 + k * 28), X(256 + k * 28), -9.0, 9.0, Z(126 - k * 0.6), Z(134 - k * 0.6)), 0.4, 1), M['blk']))
    p.append(mat(bevel(cprism('fs', cp([(216, 112), (240, 112), (244, 136), (214, 136)], 1.0), 8.0, 2.0), 0.3, 1), M['blk']))
    for (v0, v1, hw, m) in ((162, 172, 15.0, M['gun']), (210, 224, 15.0, M['gun'])):
        p.append(mat(bevel(gbox('rd', X(440), X(226), -hw, hw, Z(v1), Z(v0)), 1.2, 1), m))
    p.append(mat(bevel(plathe('ct', [(X(226), 0), (X(226), 6.0), (X(440), 6.0), (X(440), 0)], 20, Z(190)), 0.3, 1), M['blk']))
    GL.append(mat(plathe('ctg', [(X(232), 0), (X(232), 9.0), (X(432), 9.0), (X(432), 0)], 24, Z(190)), M['lens']))
    hg = oloft('hg', ostep(214, 260, 236, 270, 20.0, 6, 12, 24.0, 226, 284) + ostep(260, 610, 226, 284, 24.0, 10, 18, 24.0, 226, 286), crown=0.85, sh=0.5)
    p.append(mat(hg, M['cf']))
    p.append(mat(bevel(plathe('gas', [(X(420), 0), (X(420), 16.0), (X(452), 16.0), (X(452), 0)], 28, Z(200)), 0.8, 1), M['gun']))
    for sgn in (1, -1):
        zap(232, 432, 190, 9, sgn * 10.0, 11 + (sgn > 0), 0.9, 18)
        zap(240, 430, 218, 5, sgn * 15.6, 13 + (sgn > 0), 0.6, 16); zap(240, 430, 166, 5, sgn * 15.6, 15 + (sgn > 0), 0.6, 16)
        GP.append(mat(tube_path('ed', [V3(u, 232, sgn * 24.4) for u in (222, 420, 560)], 0.9, M['vg'], 6), M['vg']))
        p.append(mat(bevel(cprism('gb', cp(rrect(232, 164, 290, 214, 3), 0.8), 1.6, 0.4, sgn * 16.0), 0.1, 1), M['gld']))
        p += scrolls((236, 168, 286, 210), sgn, sgn * 17.9, 31 + (sgn > 0), 4, 8)
        p.append(PL(rrect(270, 242, 600, 270, 4), sgn, 24.0, M['blk'], 1.0, 0.3))
        p += drivets(280, 590, 22, 256, sgn, 25.0, 0.8, M['gld'], 0.6)
        p += dscrews([(236, 250), (596, 246)], sgn, 21.4, 1.4, M['gld'], 0.8)
    return J('Frame', p)

RCV = ostep(440, 540, 136, 252, 26.0, 20, 18, 28.0, 136, 252) + ostep(540, 560, 136, 252, 28.0, 20, 18, 28.0, 122, 252) + ostep(560, 790, 122, 252, 28.0, 22, 18, 28.0, 132, 252)
def build_receiver():                                                 # gold-engraved receiver
    p = []
    rc = oloft('Receiver', RCV, crown=0.62, sh=0.42)
    dside_slots(rc, 1, 28.0, [(620, 176, 664, 186), (770, 150, 782, 168)], 1.2, 2.0); dside_slots(rc, -1, 28.0, [(620, 176, 664, 186), (770, 150, 782, 168)], 1.2, 2.0)
    p.append(mat(rc, M['gun']))
    p.append(mat(bevel(cyl('kn', P(574, 140), 9.0, -30.0, 30.0, 'Y', 20), 0.8, 1), M['gun']))
    for sgn in (1, -1):
        y = sgn * 28.0
        p.append(PL(rrect(448, 150, 760, 246, 6), sgn, 27.6, M['gld'], 1.2, 0.5))
        p.append(PL(rrect(456, 156, 752, 240, 5), sgn, 28.8, M['cf'], 0.8, 0.3))
        p += scrolls((462, 160, 748, 236), sgn, sgn * 29.9, 41 + (sgn > 0), 16, 14)
        p.append(bolt(686, 172, 16, sgn * 29.6, M['gld'])); p.append(bolt(612, 214, 13, sgn * 29.6, M['gld']))
        p.append(mat(bevel(cyl('pt', P(750, 182), 15.0, *yy(sgn, 27.0, 30.6), 'Y', 28), 0.5, 1), M['gld']))
        GP.append(mat(bevel(cyl('pg', P(750, 182), 11.0, *yy(sgn, 29.0, 31.4), 'Y', 28), 0.3, 1), M['vg']))
        p += dlever([(600, 210), (640, 206), (642, 216), (600, 218)], sgn, 29.6, M['gld'])
        zap(640, 700, 212, 4, sgn * 29.8, 51 + (sgn > 0), 0.7, 8)
        p += dscrews([(470, 170)], sgn, 27.6, 1.6, M['gld'], 1.0)
        p += dstamp(['DF-1 THUNDER', 'CAL 6.8 ARC'], 435, 256, sgn, 25.2, 40.0, M['gld'])
    p.append(drail(600, 770, 122, 9.0, M['blk'], 8, 4.0))
    return J('Receiver', p)

def build_optic():
    p = []
    od = cprism('od', cp([(604, 120), (612, 90), (642, 74), (706, 74), (720, 96), (720, 120)], 4), 16.0, 3.0)
    through(od, [(618, 116), (626, 94), (646, 84), (700, 84), (710, 98), (710, 116)], ch=0.6, hw=60)
    p.append(mat(bevel(od, 0.4, 1), M['gun']))
    GL.append(mat(cprism('gl', cp([(616, 117), (624, 93), (645, 83), (701, 83), (711, 97), (711, 117)], 1), 1.0, 0.0, 0.0), M['lens']))
    for sgn in (1, -1):
        p.append(PL(rrect(700, 80, 720, 120, 3), sgn, 16.0, M['gld'], 1.4, 0.4))
        GP.append(mat(tube_path('ar', [V3(650, 112, sgn * 16.4), V3(662, 98, sgn * 16.4), V3(680, 104, sgn * 16.4), V3(694, 94, sgn * 16.4)], 0.8, M['vg'], 6) if False else (tube_path('ar', [V3(650, 112, sgn * 1.2), V3(662, 98, sgn * 1.2), V3(680, 104, sgn * 1.2), V3(694, 94, sgn * 1.2)], 0.8, M['vg'], 6)), M['vg']))
    p.append(mat(bevel(cprism('om', cp(rrect(600, 116, 724, 124, 2), 0.6), 12.0, 1.5), 0.2, 1), M['gld']))
    return J('Optic', p)

ST = ostep(790, 830, 132, 300, 26.0, 20, 20, 26.0, 136, 300) + ostep(830, 950, 136, 300, 26.0, 20, 20, 22.0, 142, 318)
def build_stock():
    p = []
    st = oloft('Stock', ST, crown=0.62, sh=0.42)
    p.append(mat(st, M['cf']))
    p.append(mat(bevel(cprism('bp', cp([(948, 136), (968, 134), (972, 330), (948, 330)], 3), 22.0, 8.0), 0.4, 1), M['gld']))
    p.append(mat(bevel(cprism('pad', cp([(966, 140), (986, 146), (986, 324), (968, 330)], 4), 24.0, 10.0), 0.4, 1), M['blk']))
    for sgn in (1, -1):
        p.append(PL(rrect(806, 180, 940, 218, 4), sgn, 25.8, M['gld'], 1.2, 0.4)); p.append(PL(rrect(812, 184, 934, 214, 3), sgn, 26.8, M['blk'], 0.6, 0.2))
        p += dstamp(['THUNDEROUS RAGE'], 880, 199, sgn, 27.3, 44.0, M['gld'])
        p.append(PL(rrect(806, 226, 940, 296, 6), sgn, 25.6, M['gld'], 1.2, 0.4)); p.append(PL(rrect(812, 232, 934, 290, 5), sgn, 26.6, M['cf'], 0.6, 0.2))
        p += scrolls((816, 236, 930, 286), sgn, sgn * 27.5, 61 + (sgn > 0), 7, 10)
        p.append(bolt(910, 262, 10, sgn * 27.4, M['gld']))
        p.append(dloop((900, 310), sgn, 22.0, 6.0, M['blk']))

    return J('Stock', p)

MAG = [(790, 300), (900, 300), (902, 392), (800, 392)]
def build_mag():
    p = [mat(bevel(cprism('Mag', cp(MAG, 4), 16.0, 8.0), 0.4, 1), M['blk'])]
    for sgn in (1, -1):
        p.append(line([(806, 312), (886, 312), (886, 380), (806, 380), (806, 312)], sgn * 16.1, M['gld'], 0.6))
        for k in range(4): p.append(mat(bevel(cprism('rib', cp(rrect(816, 322 + k * 14, 876, 328 + k * 14, 2), 0.3), 0.8, 0.2, sgn * 16.0), 0.1, 1), M['blk']))
    p.append(mat(bevel(cprism('bs', cp(rrect(786, 388, 906, 400, 3), 0.8), 18.0, 4.0), 0.3, 1), M['gun']))
    return J('Mag', p)

GRIP = [(668, 266), (726, 262), (760, 380), (752, 398), (720, 400), (690, 330)]
def build_grip():
    p = [mat(bevel(cprism('Grip', cp(GRIP, 8), 17.0, 8.0), 0.5, 1), M['grp'])]
    for sgn in (1, -1):
        p.append(dknurl(690, 740, 290, 380, sgn, 16.6, 9, M['blk'], vertical=False, t=0.8, rib=0.6) if False else None)
        for k in range(6): p.append(mat(tube_path('gr', [V3(684 + k * 6, 290 + k * 18, sgn * 17.0), V3(724 + k * 5, 286 + k * 18, sgn * 17.0)], 0.7, M['blk'], 5), M['blk']))
        zap(720, 752, 300, 6, sgn * 17.4, 71 + (sgn > 0), 0.5, 6); zap(712, 748, 340, 6, sgn * 17.4, 73 + (sgn > 0), 0.5, 6)
    return J('Grip', [q for q in p if q])

def build_guard():                                                    # carbon D-handle under the handguard
    g = cprism('Guard', cp([(580, 280), (624, 280), (654, 404), (742, 392), (748, 410), (740, 420), (650, 430), (632, 420)], 6), 11.0, 5.0)
    through(g, [(604, 296), (612, 296), (640, 392), (632, 398)], ch=0.4, hw=30)
    return J('Guard', [mat(bevel(g, 0.4, 1), M['cf'])] + [line([(598, 284), (640, 412), (740, 400)], s_ * 11.1, M['gun'], 0.5) for s_ in (1, -1)])

TRG = [(658, 266), (676, 266), (680, 290), (670, 304), (662, 300), (666, 286)]
def build_all():
    materials()
    O = {}
    O['Barrel'] = build_barrel(); O['Frame'] = build_frame(); O['Receiver'] = build_receiver(); O['Optic'] = build_optic(); O['Stock'] = build_stock()
    O['Mag'] = build_mag(); O['Grip'] = build_grip(); O['Guard'] = build_guard()
    O['Trigger'] = mat(bevel(cprism('Trigger', cp(TRG, 1.0), 4.0, 1.0), 0.2, 1), M['gun'])
    O['RecoilBolt'] = J('RecoilBolt', [mat(bevel(cprism('ch', cp([(860, 166), (900, 166), (900, 176), (866, 178)], 0.6), 30.0, 1.0), 0.2, 1), M['gld'])])
    O['SpinCore'] = J('SpinCore', [mat(plathe('sr', [(X(250 + k * 30), 9.4), (X(250 + k * 30), 11.0), (X(256 + k * 30), 11.0), (X(256 + k * 30), 9.4)], 16, Z(190)), M['gld']) for k in range(6)])
    O['GlowVents'] = join('GlowVents', [g for g in GP if g])
    if any(GL): O['GlowLens'] = join('GlowLens', [g for g in GL if g])
    for o in O.values():
        o.scale.y = 1.12; bpy.context.view_layer.update(); bpy.ops.object.select_all(action='DESELECT'); o.select_set(True)
        bpy.context.view_layer.objects.active = o; bpy.ops.object.transform_apply(location=False, rotation=False, scale=True)
    tri_report(O)
    par = {n: 'Frame' for n in O if n != 'Frame'}
    return finish(O, 'Rifle', par, {'Trigger': P3(664, 268), 'Mag': P3(846, 300), 'RecoilBolt': P3(880, 170), 'SpinCore': P3(330, 190)})

run(build_all, 'dmf')
