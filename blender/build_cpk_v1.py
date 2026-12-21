# COMPACT KILLER - Mythic astral pistol (showcase detail kit). Ref: Mythic Grade/Compact Killer.jpg (3/4 side, grid refs/myth/cpk_grid.png,
# 0.24 mm/px, bore V 150, muzzle left). Parts: carbon slide with slanted nose, bore + under guide rod, gold trims, two engraved gold astrolabes
# (rings, ticks, spokes, constellations), seams, rear serrations, gold-rimmed data plate with stamps + emblem; carbon frame with gold inlay,
# purple glow vein, gold scrolls, purple ASTRO-TEMPORAL FOUNDRY plate, orange + blue gem buttons, rivets, screws, orange rear knob;
# purple star-crystal chamber (glass + sparkles + core) in gold caps on a cradle, feed tubes; purple ring rear sight; carbon trigger
# guard with gold inlay; carbon grip with astrolabe + scrolls; flared star-chart baseplate brace. Moving: Trigger, Mag, RecoilSlide, SpinCore.
import os, math, random
import bpy
from mathutils import Vector, Matrix
GID, ASSETS, GLB = 'cpk', 'assets_leg_cpk', 'cpk.glb'
_d = os.path.dirname(os.path.abspath(__file__))
exec(open(os.path.join(_d, 'leg_common.py'), encoding='utf8').read())
PX0, PY0, MMPX = 0, 150, 0.24
C0 = (-0.15, 0, -0.05)
def rel(dx, dy, dz): return (C0[0] + dx * 0.62, C0[1] + dy * 0.62, C0[2] + dz * 0.62)
SHOTS = {'side': (rel(0.0, 2.0, 0.0), C0), 'hero': (rel(1.1, 1.3, 0.45), C0),
         'q_front_hi': (rel(1.1, 0.9, 0.7), C0), 'q_rear_hi': (rel(-1.1, 0.9, 0.7), C0),
         'q_front_low': (rel(1.1, -1.0, -0.38), C0), 'q_rear_right': (rel(-1.1, -1.1, 0.38), C0),
         'front': (rel(2.0, 0.0, 0.0), C0), 'rear': (rel(-2.0, 0.0, 0.0), C0),
         'top': (rel(0.0, 0.001, 2.0), C0), 'under': (rel(0.0, 0.001, -2.0), C0)}
GROUPS = {'upper': ['Slide', 'Chamber', 'GlowVents', 'GlowLens', 'Sight'], 'lower': ['Frame', 'Trigger', 'Guard', 'RecoilSlide', 'SpinCore'], 'attach': ['Grip', 'Mag']}
exec(open(os.path.join(_d, 'fcb_helpers.txt'), encoding='utf8').read())
exec(open(os.path.join(_d, 'leg_detail.py'), encoding='utf8').read())
_src = open(os.path.join(_d, 'form3d.py'), encoding='utf8').read()
_i = _src.index('def pocket'); _j = _src.index('def gear_badge')
exec(_src[_i:_j].replace('for k in range(8):', 'for k in range(2):').replace('t = k / 8', 't = k / 2'))
random.seed(9908)

def materials():
    base_materials()
    M['cf'] = wornH('cpk_cf', '#141418', '#24242a', metal=0.3, rough=0.3, wear='#4a4a54', edge=1.2, scratch=0.5, dirt=0.4, seed=99971)
    M['blk'] = wornH('cpk_blk', '#18181c', '#101012', metal=0.8, rough=0.3, wear='#5a5a64', edge=1.5, scratch=0.7, seed=99972)
    M['gld'] = wornH('cpk_gld', '#c09a4c', '#9a7834', metal=1.0, rough=0.22, wear='#f4dc9a', edge=1.6, scratch=0.6, dirt=0.4, seed=99973)
    M['plt'] = wornH('cpk_plt', '#4a3478', '#3a2860', metal=0.6, rough=0.35, wear='#8a70c0', edge=1.4, seed=99974)
    energy('lens', '#4a1ca0', 1.2); energy('vg', '#8a40ff', 6.0); energy('cy', '#6a2ae0', 2.6); energy('tp', '#ff8a20', 3.0); energy('bl', '#3060ff', 3.0)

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
    return [scr(x, y, sgn, d, d + 0.8, r, m), mat(gbox('ss', X(x) - r * 0.62, X(x) + r * 0.62, *yy(sgn, d + 0.5, d + 1.0), Z(y) - 0.25, Z(y) + 0.25), M['blk'])]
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

SL = ostep(40, 130, 112, 262, 16.0, 5, 3, 22.0, 104, 262) + ostep(130, 700, 104, 262, 22.0, 10, 6, 22.0, 104, 262) + ostep(700, 730, 104, 262, 22.0, 6, 3, 20.0, 112, 226) + ostep(730, 930, 112, 226, 20.0, 9, 6, 19.0, 112, 226)
def build_slide():
    p = []
    sl = oloft('Slide', SL, crown=0.7, sh=0.5)
    dvents(sl, 760, 12, 4, 116, 128, 5, hw=10.0)
    p.append(mat(sl, M['cf']))
    p.append(xtube(10, 60, 150, 11.0, M['blk'], 28)); p.append(xtube(4, 12, 150, 8.0, M['blk'], 24))
    p.append(xtube(20, 130, 282, 6.0, M['blk'], 20))                    # under-tube / guide rod
    for sgn in (1, -1):
        p.append(PL(rrect(60, 250, 700, 258, 2), sgn, 22.0, M['gld'], 0.7, 0.2))
        p.append(PL(rrect(740, 146, 906, 218, 4), sgn, 19.6, M['gld'], 1.2, 0.4)); p.append(PL(rrect(746, 152, 900, 212, 3), sgn, 20.6, M['blk'], 0.6, 0.2))
        p += dstamp(['ASTRO-TEMPORAL', 'CK-9 . 0.21 VOID'], 840, 174, sgn, 21.0, 26.0, M['gld'])
        p.append(mat(bevel(cprism('emb', cp([(760, 182), (774, 160), (788, 182), (774, 204)], 0.4), 0.6, 0.2, sgn * 21.0), 0.1, 1), M['plt']))
        p += astrolabe(300, 170, 150, sgn, 22.2, lambda u, v: 134 < u < 700 and 152 < v < 244, 11 + (sgn > 0))
        p += astrolabe(620, 200, 92, sgn, 22.2, lambda u, v: 520 < u < 700 and 152 < v < 244, 21 + (sgn > 0))
        dseams(sl, [[(130, 108), (130, 258)], [(720, 112), (720, 258)]], sgn, 22.0, 1.0, 0.8)
        p += dscrews([(140, 236), (690, 166)], sgn, 21.4, 1.2, M['gld'], 0.8)
    return J('Slide', p)

FR = ostep(50, 320, 262, 318, 18.0, 4, 4, 20.0, 262, 318) + ostep(320, 1000, 262, 318, 20.0, 4, 8, 20.0, 262, 318) + ostep(1000, 1230, 230, 300, 20.0, 4, 4, 18.0, 236, 290)
def build_frame():
    p = []
    fr = oloft('Frame', FR, crown=0.75, sh=0.5)
    p.append(mat(fr, M['cf']))
    for sgn in (1, -1):
        p.append(line([(60, 300), (190, 300), (200, 286), (320, 286), (330, 270), (1000, 270)], sgn * 20.3, M['gld'], 0.6))
        p.append(line([(60, 314), (1000, 314)], sgn * 20.3, M['gld'], 0.5))
        vein([(330, 290), (400, 280), (470, 294), (540, 280), (610, 294), (680, 280), (750, 292), (820, 282)], sgn, sgn * 20.6, 1.3)
        for (cu, cv, fl) in ((420, 300, 1), (560, 300, -1), (640, 300, 1)): p.append(spiral(cu, cv, 7, 1.5, sgn, sgn * 20.4, M['gld'], 0.4, fl))
        p.append(PL(rrect(832, 248, 1000, 292, 4), sgn, 20.0, M['gld'], 1.0, 0.3)); p.append(PL(rrect(838, 252, 994, 288, 3), sgn, 21.0, M['plt'], 0.6, 0.2))
        p += dstamp(['ASTRO-TEMPORAL', 'FOUNDRY'], 930, 262, sgn, 21.6, 22.0, M['gld'])
        GP.append(blob('gem', 700, 276, sgn * 21.0, 2.4, 1.4, 1.4, M['tp'], 10)); GP.append(blob('gem', 740, 276, sgn * 21.0, 2.4, 1.4, 1.4, M['bl'], 10))
        p.append(PL(rrect(684, 266, 760, 286, 6), sgn, 20.0, M['blk'], 0.8, 0.3)); p.append(blob('bt', 782, 276, sgn * 21.0, 1.6, 1.0, 1.6, M['gld'], 10))
        p += dscrews([(90, 292), (300, 292), (1010, 256), (1196, 262)], sgn, 18.6, 1.1, M['gld'], 0.7)
        p += drivets(340, 820, 24, 300, sgn, 19.4, 0.5, M['gld'], 0.4)
    GP.append(blob('knob', 1226, 248, 0, 3.0, 3.0, 3.0, M['tp'], 12))
    p.append(mat(bevel(cyl('kb', P(1226, 248), 2.0, -8.0, 8.0, 'Y', 12), 0.2, 1), M['gld']))
    return J('Frame', p)

def build_chamber():                                                  # star-crystal chamber, gold caps, feed tubes
    p = []
    p.append(xtube(1000, 1018, 150, 13.0, M['gld'], 28)); p.append(xtube(1176, 1200, 150, 13.0, M['gld'], 28)); p.append(xtube(1200, 1240, 150, 9.0, M['blk'], 24))
    p.append(xtube(1240, 1252, 150, 6.0, M['gld'], 20))
    GL.append(xtube(1018, 1176, 150, 11.4, M['lens'], 32))
    GP.append(xtube(1020, 1174, 150, 6.0, M['cy'], 16))
    random.seed(9)
    for k in range(7): GP.append(mat(plathe('sb', [(X(1032 + k * 20), 5.6), (X(1032 + k * 20), 7.4), (X(1036 + k * 20), 7.4), (X(1036 + k * 20), 5.6)], 16, Z(150)), M['vg']))
    p.append(blk(990, 1215, 200, 214, 13.0, M['gld'], 0.5))            # cradle
    p.append(blk(1000, 1206, 206, 236, 11.0, M['cf'], 0.6))
    for sgn in (1, -1):
        for (a_, b_) in (((1030, 190), (1050, 250)), ((1150, 190), (1180, 260)), ((1190, 170), (1230, 268))):
            GP.append(mat(tube_path('ft', [V3(a_[0], a_[1], sgn * 12.0), V3(a_[0] + 10, (a_[1] + b_[1]) / 2, sgn * 15.0), V3(b_[0], b_[1], sgn * 18.0)], 1.4, M['vg'], 8), M['vg']))
        for k in range(3): p.append(mat(bevel(cyl('cl', P(1060 + k * 40, 204), 1.4, *yy(sgn, 13.0, 14.0), 'Y', 10), 0.1, 1), M['gld']))
    return J('Chamber', p)

def build_sight():
    p = [blk(950, 980, 90, 112, 3.0, M['gld'], 0.4)]
    sd = cprism('sd', cp(rrect(930, 26, 1000, 92, 8), 1.0), 1.0, 0.4)
    through(sd, [(950 + 15 * math.cos(t), 58 + 15 * math.sin(t)) for t in [i * 2 * math.pi / 20 for i in range(20)]], ch=0.2, hw=20)
    GL.append(mat(bevel(sd, 0.2, 1), M['lens']))
    p.append(ring(965, 58, 18, 1.1, M['plt'], 0.6)); p.append(ring(965, 58, 18, -1.1, M['plt'], 0.6))
    return J('Sight', p)

def build_guard():
    g = cprism('Guard', cp([(660, 318), (870, 318), (860, 420), (820, 470), (700, 470), (660, 430)], 6), 8.0, 2.0)
    through(g, [(690, 330), (800, 330), (800, 420), (760, 448), (700, 448), (690, 424)], ch=0.6, hw=20)
    return J('Guard', [mat(bevel(g, 0.3, 1), M['cf'])] + [line([(668, 330), (668, 426), (704, 462), (818, 462), (852, 418)], s_ * 8.2, M['gld'], 0.5) for s_ in (1, -1)])

GRIP = [(790, 300), (1010, 300), (1050, 340), (1120, 540), (1040, 560), (930, 600), (900, 430), (830, 330)]
FOOT = [(900, 560), (1100, 540), (1300, 476), (1336, 500), (1290, 560), (1120, 690), (1060, 720), (960, 720), (930, 650)]
def build_grip():
    p = [mat(bevel(cprism('Grip', cp(GRIP, 8), 20.0, 8.0), 0.4, 1), M['cf'])]
    for sgn in (1, -1):
        p.append(line([(846, 340), (912, 440), (946, 586)], sgn * 19.8, M['gld'], 0.6)); p.append(line([(1000, 316), (1034, 352), (1096, 530)], sgn * 19.8, M['gld'], 0.6))
        p += astrolabe(985, 470, 64, sgn, 20.2, lambda u, v: Path_in(GRIP, u, v), 31 + (sgn > 0))
        for (cu, cv, fl) in ((880, 330, 1), (930, 360, -1), (980, 330, 1), (1020, 370, -1)): p.append(spiral(cu, cv, 9, 1.6, sgn, sgn * 20.3, M['gld'], 0.4, fl))
        p.append(ring(980, 352, 12, sgn * 20.4, M['gld'], 0.4)); p.append(ring(980, 352, 18, sgn * 20.4, M['gld'], 0.3, 0.2, 1.4))
        p.append(dknurl(860, 940, 380, 420, sgn, 20.0, 6, M['blk'], vertical=False, t=0.6, rib=0.5) if False else None)
    return J('Grip', [q for q in p if q])

def Path_in(poly, u, v):
    c = False; n = len(poly)
    for i in range(n):
        x1, y1 = poly[i]; x2, y2 = poly[(i + 1) % n]
        if (y1 > v) != (y2 > v) and u < (x2 - x1) * (v - y1) / (y2 - y1 + 1e-9) + x1: c = not c
    return c

def build_mag():                                                      # flared star-chart baseplate / brace
    p = [mat(bevel(cprism('Mag', cp(FOOT, 8), 18.0, 7.5), 0.5, 1), M['cf'])]
    p.append(mat(bevel(cprism('fr', cp([(910, 572), (1300, 488), (1320, 500), (1120, 660), (1060, 700), (960, 700)], 6), 19.0, 2.0), 0.3, 1), M['gld']) if False else None)
    for sgn in (1, -1):
        p.append(line([(930, 580), (1100, 560), (1290, 498), (1310, 508), (1274, 552), (1110, 672), (1056, 700), (968, 700), (944, 642), (930, 580)], sgn * 18.2, M['gld'], 0.7))
        random.seed(5 + (sgn > 0))
        for c in range(6):
            u0, v0 = random.uniform(980, 1260), random.uniform(560, 640)
            pts = [(u0 + random.uniform(-25, 25), v0 + random.uniform(-15, 15)) for _ in range(4)]
            if all(Path_in(FOOT, *q) for q in pts): p.append(line(pts, sgn * 18.2, M['gld'], 0.25)); p += [star(u, v, sgn * 18.2, M['gld'], 0.6) for u, v in pts]
    p.append(mat(bevel(cprism('pad', cp([(1180, 540), (1330, 494), (1300, 560), (1180, 620)], 4), 10.0, 2.0, -0.0), 0.3, 1), M['blk']) if False else None)
    return J('Mag', [q for q in p if q])

TRG = [(772, 332), (796, 332), (806, 380), (800, 440), (786, 446), (790, 390)]
def build_all():
    materials()
    O = {}
    O['Slide'] = build_slide(); O['Frame'] = build_frame(); O['Chamber'] = build_chamber(); O['Sight'] = build_sight(); O['Guard'] = build_guard(); O['Grip'] = build_grip(); O['Mag'] = build_mag()
    O['Trigger'] = mat(bevel(cprism('Trigger', cp(TRG, 1.0), 3.5, 0.8), 0.2, 1), M['blk'])
    O['RecoilSlide'] = J('RecoilSlide', [blk(930, 990, 104, 116, 6.0, M['gld'], 0.4)])
    O['SpinCore'] = J('SpinCore', [mat(plathe('sr', [(X(1024 + k * 22), 5.8), (X(1024 + k * 22), 7.8), (X(1030 + k * 22), 7.8), (X(1030 + k * 22), 5.8)], 16, Z(150)), M['gld']) for k in range(7)])
    O['GlowVents'] = join('GlowVents', [g for g in GP if g])
    if any(GL): O['GlowLens'] = join('GlowLens', [g for g in GL if g])
    for o in O.values():
        o.scale.y = 1.16; bpy.context.view_layer.update(); bpy.ops.object.select_all(action='DESELECT'); o.select_set(True)
        bpy.context.view_layer.objects.active = o; bpy.ops.object.transform_apply(location=False, rotation=False, scale=True)
    tri_report(O)
    par = {n: 'Frame' for n in O if n != 'Frame'}
    return finish(O, 'Pistol', par, {'Trigger': P3(780, 334), 'Mag': P3(1000, 600), 'RecoilSlide': P3(960, 110), 'SpinCore': P3(1100, 150)})

run(build_all, 'cpk')
