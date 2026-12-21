# BLACK DEATH - Mythic reaper shoulder launcher (showcase detail kit). Ref: Mythic Grade/Black Death.jpg (turnaround; left view
# flipped, grid refs/myth/bdx_grid.png, 1033 mm print -> 1.13 mm/px, bore V 250). Parts: dark launch tube (muzzle ring + 2 rings, bore,
# 3 collars, perforated grille, screwed access panel, stamps, filigree spirals + purple veins, rivet row, top rail); tattered black cloth
# wrap + hanging rags; arched matte-black hood (filigree edges, spirals, veins, top vents, screws); side body + trigger block (side slots,
# plate, stamp DEATH FROM ABOVE, rivets, sling loop, guard); hooded reaper skull relief each side (cowl frame, cranium, sockets with
# glowing eyes, cheeks, jaw, teeth, purple core); slanted front grip + pistol grip (ribs, knurl, veins); butt pad. Moving: Trigger,
# RecoilBolt, SpinCore.
import os, math, random
import bpy
from mathutils import Vector, Matrix
GID, ASSETS, GLB = 'bdx', 'assets_leg_bdx', 'bdx.glb'
_d = os.path.dirname(os.path.abspath(__file__))
exec(open(os.path.join(_d, 'leg_common.py'), encoding='utf8').read())
PX0, PY0, MMPX = 0, 250, 1.13
C0 = (-0.52, 0, 0.0)
def rel(dx, dy, dz): return (C0[0] + dx * 2.4, C0[1] + dy * 2.4, C0[2] + dz * 2.4)
SHOTS = {'side': (rel(0.0, 2.0, 0.0), C0), 'hero': (rel(1.1, 1.3, 0.45), C0),
         'q_front_hi': (rel(1.1, 0.9, 0.7), C0), 'q_rear_hi': (rel(-1.1, 0.9, 0.7), C0),
         'q_front_low': (rel(1.1, -1.0, -0.38), C0), 'q_rear_right': (rel(-1.1, -1.1, 0.38), C0),
         'front': (rel(2.0, 0.0, 0.0), C0), 'rear': (rel(-2.0, 0.0, 0.0), C0),
         'top': (rel(0.0, 0.001, 2.0), C0), 'under': (rel(0.0, 0.001, -2.0), C0)}
GROUPS = {'upper': ['Tube', 'Hood', 'Skull', 'GlowVents', 'GlowLens'], 'lower': ['Frame', 'Trigger', 'Grip', 'Fore', 'RecoilBolt', 'SpinCore'], 'attach': ['Cloth', 'Butt']}
exec(open(os.path.join(_d, 'fcb_helpers.txt'), encoding='utf8').read())
exec(open(os.path.join(_d, 'leg_detail.py'), encoding='utf8').read())
_src = open(os.path.join(_d, 'form3d.py'), encoding='utf8').read()
_i = _src.index('def pocket'); _j = _src.index('def gear_badge')
exec(_src[_i:_j].replace('for k in range(8):', 'for k in range(2):').replace('t = k / 8', 't = k / 2'))
random.seed(9908)

def materials():
    base_materials()
    M['chs'] = wornH('bdx_chs', '#232327', '#1a1a1d', metal=0.35, rough=0.6, wear='#55565c', edge=1.6, patch=0.8, scratch=0.9, dirt=0.7, seed=99961)
    M['tube'] = wornH('bdx_tube', '#2c2d31', '#202124', metal=0.75, rough=0.42, wear='#6a6c74', edge=1.8, scratch=1.0, dirt=0.6, pits=0.3, seed=99962)
    M['blk'] = wornH('bdx_blk', '#151517', '#0f0f11', metal=0.6, rough=0.4, wear='#4a4b50', edge=1.4, scratch=0.7, seed=99963)
    M['skl'] = wornH('bdx_skl', '#3e3b3e', '#2a2729', metal=0.2, rough=0.55, wear='#8a8488', edge=1.9, patch=0.9, scratch=0.5, dirt=0.95, seed=99964)
    M['fil'] = wornH('bdx_fil', '#3a2a52', '#2a1e3c', metal=0.6, rough=0.35, wear='#8a6ab4', edge=1.6, scratch=0.6, seed=99965)
    M['cloth'] = wornH('bdx_cloth', '#141416', '#1c1c20', metal=0.0, rough=0.92, wear='#3a3a40', edge=0.8, patch=0.9, scratch=0.2, dirt=0.8, seed=99966)
    M['grp'] = wornH('bdx_grp', '#1e1e22', '#28282c', metal=0.1, rough=0.7, wear='#4c4c52', edge=1.2, seed=99967)
    energy('lens', '#b060ff', 0.6); energy('vg', '#9a3cff', 7.0); energy('cy', '#7a2ad0', 2.2); energy('tp', '#d080ff', 3.0)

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
    return [scr(x, y, sgn, d, d + 0.8, r, m), mat(gbox('ss', X(x) - r * 2.4, X(x) + r * 2.4, *yy(sgn, d + 0.5, d + 1.0), Z(y) - 0.25, Z(y) + 0.25), M['blk'])]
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


BV = 250
def build_tube():                                                     # launch tube: muzzle ring, grille, access panel, collars
    p = []
    t = plathe('Tube', [(X(36), 0), (X(36), 38.0), (X(40), 40.0), (X(120), 40.0), (X(126), 46.0), (X(186), 46.0), (X(194), 53.0), (X(330), 53.0), (X(334), 50.0), (X(520), 50.0), (X(520), 0)], 40, Z(BV))
    p.append(mat(bevel(t, 0.6, 1), M['tube']))
    p.append(mat(bevel(plathe('mz', [(X(-2), 36.0), (X(-2), 52.0), (X(8), 54.0), (X(34), 54.0), (X(40), 50.0), (X(40), 36.0)], 40, Z(BV)), 0.6, 1), M['tube']))
    p.append(mat(plathe('bore', [(X(-3), 0), (X(-3), 36.5), (X(60), 36.5), (X(60), 0)], 32, Z(BV)), M['blk']))
    for u in (12, 24): p.append(mat(bevel(plathe('rg', [(X(u), 52.0), (X(u), 55.0), (X(u + 5), 55.0), (X(u + 5), 52.0)], 40, Z(BV)), 0.3, 1), M['blk']))
    for u in (180, 300, 470): p.append(mat(bevel(plathe('cl', [(X(u), 50.0), (X(u), 55.5), (X(u + 14), 55.5), (X(u + 14), 50.0)], 40, Z(BV)), 0.4, 1), M['chs']))
    for sgn in (1, -1):
        for r_ in range(4):                                             # perforated grille
            vv_ = 228 + r_ * 9; sy_ = math.sqrt(50.0 ** 2 - ((vv_ - BV) * MMPX) ** 2)
            for c in range(8): p.append(mat(cyl('gh', P(372 + c * 9 + (r_ % 2) * 4, vv_), 2.2, *yy(sgn, sy_ - 2.5, sy_ + 0.9), 'Y', 8), M['blk']))
        p.append(PL(rrect(210, 226, 290, 262, 4), sgn, 47.0, M['chs'], 6.5, 0.6))
        p += dscrews([(216, 232), (284, 232), (216, 256), (284, 256)], sgn, 53.4, 2.0, M['blk'], 1.0)
        p += dstamp(['BD-13  REAPER', 'DEATH FROM ABOVE'], 250, 238, sgn, 53.5, 56.0, M['fil'])
        def tr(u):
            return 40.0 if u < 123 else (46.0 if u < 190 else (53.0 if u < 332 else 50.0))
        def onT(u, v, lift=0.5):
            dz = (v - BV) * MMPX; r = tr(u); return V3(u, v, sgn * (math.sqrt(max(r * r - dz * dz, 1.0)) + lift))
        for (cu, cv, fl) in ((150, 268, 1), (330, 268, -1), (420, 270, 1)):
            pts = []
            for i in range(25):
                a_ = fl * i / 16 * 2 * math.pi; r_ = 12 * (1 - i / 24 * 0.85); pts.append(onT(cu + r_ * math.cos(a_), cv + r_ * math.sin(a_), 0.4))
            p.append(mat(tube_path('sp', pts, 1.1, M['fil'], 6), M['fil']))
        GP.append(mat(tube_path('vn', [onT(u, v, 0.3) for u, v in ((140, 262), (200, 266), (260, 262), (320, 266), (380, 260), (450, 264))], 1.0, M['vg'], 6), M['vg']))
    for sg_ in (1, -1): p += drivets(200, 320, 20, 250, sg_, 52.6, 1.4, M['chs'], 1.0)
    p.append(drail(340, 470, 203, 8.0, M['blk'], 8, 4.0))
    return J('Tube', p)

def build_cloth():                                                    # tattered black wrap around the tube + hanging rags
    p = []
    p.append(mat(bevel(plathe('wr', [(X(44), 38.0), (X(44), 45.0), (X(124), 45.5), (X(124), 38.0)], 40, Z(BV)), 0.8, 1), M['cloth']))
    for k in range(6): p.append(mat(bevel(plathe('fd', [(X(50 + k * 11), 44.5), (X(50 + k * 11), 47.0), (X(55 + k * 11), 47.0), (X(55 + k * 11), 44.5)], 40, Z(BV)), 0.6, 1), M['cloth']))
    random.seed(77)
    for sgn in (1, -1):
        for k in range(7):                                              # hanging ragged strips with torn bottoms
            u0 = 50 + k * 11; ln = random.uniform(70, 130)
            pts = [(u0, 296), (u0 + 12, 296)]
            v = 296 + ln; pts += [(u0 + 12 + random.uniform(-3, 3), v - 8), (u0 + 8, v), (u0 + 5, v - 10), (u0 + 2, v + 4), (u0 - 2 + random.uniform(-3, 3), v - 6)]
            st = cprism('rag', cp(pts, 0.6), 1.2, 0.3, sgn * (44.0 - k * 1.0))
            for vt in st.data.vertices: vt.co.y += sgn * 0.02 * (vt.co.z - Z(296)) ** 2 / 60 * random.uniform(0.2, 1.0)
            p.append(mat(st, M['cloth']))
    return J('Cloth', p)

def _terr(pts, zb=212):
    """flat terraces: pts = [(u0, u1, v_top, hw)], short chamfered ramps between them"""
    out = []
    for i, (u0, u1, v, hw) in enumerate(pts):
        out += ostep(u0, u1, v, zb, hw, 10, 4, hw, v, zb)
        if i + 1 < len(pts):
            n = pts[i + 1]; out += ostep(u1, n[0], v, zb, hw, 10, 4, n[3], n[2], zb)
    return out
HOOD = ostep(310, 344, 186, 206, 26.0, 6, 3, 52.0, 172, 210) + _terr([(346, 380, 166, 54.0), (386, 420, 156, 60.0), (426, 470, 146, 62.0), (476, 520, 138, 60.0), (526, 580, 132, 60.0), (586, 640, 128, 60.0), (646, 700, 138, 72.0), (706, 750, 146, 76.0), (756, 800, 154, 70.0), (806, 850, 164, 58.0), (856, 900, 176, 46.0)]) + ostep(900, 915, 176, 212, 46.0, 8, 4, 34.0, 188, 206)
SPINE = ostep(372, 540, 158, 176, 14.0, 3, 3, 18.0, 124, 140) + ostep(540, 800, 124, 140, 18.0, 3, 3, 14.0, 144, 160) + ostep(800, 900, 144, 160, 14.0, 3, 3, 8.0, 180, 192)
SPINE2 = ostep(420, 540, 146, 156, 5.0, 1, 1, 6.0, 119, 128) + ostep(540, 780, 119, 128, 6.0, 1, 1, 5.0, 137, 146)
def build_hood():                                                     # arched top shell with filigree + vents
    p = []
    h = oloft('Hood', HOOD, crown=0.72, sh=0.4)
    dvents(h, 700, 22, 4, 140, 156, 8, hw=16.0)
    p.append(mat(h, M['chs']))
    p.append(mat(oloft('sp', SPINE, crown=0.7, sh=0.4), M['blk'])); p.append(mat(oloft('sp2', SPINE2, crown=0.6, sh=0.4), M['fil']))
    p += dscrews([(450, 150), (620, 130), (760, 142)], 1, 0.0, 2.0, M['fil'], 1.0) if False else []
    for sgn in (1, -1):
        for ln in ([(330, 196), (420, 176), (500, 166)], [(620, 158), (720, 160), (800, 172), (880, 196)], [(380, 200), (460, 190), (490, 196)], [(640, 196), (760, 190), (860, 200)]):
            p.append(mat(tube_path('ed', [V3(u, v, sgn * 68.0) for u, v in ln], 1.4, M['fil'], 6), M['fil']))
        for (cu, cv, fl) in ((410, 186, 1), (450, 172, -1), (650, 172, 1), (720, 184, -1), (780, 178, 1), (840, 194, -1)):
            p.append(spiral(cu, cv, 12, 1.6, sgn, sgn * 66.5, M['fil'], 1.2, fl))
        vein([(600, 150), (660, 164), (720, 158), (780, 166), (860, 186)], sgn, sgn * 66.8, 1.0)

    return J('Hood', p)

def build_frame():                                                    # side body under the hood, trigger block, butt
    p = []
    fr = oloft('Frame', ostep(440, 500, 208, 300, 54.0, 8, 10, 60.0, 208, 300) + ostep(500, 830, 208, 300, 60.0, 8, 12, 58.0, 208, 302) + ostep(830, 915, 208, 302, 58.0, 8, 14, 46.0, 214, 300), crown=0.85, sh=0.5)
    p.append(mat(fr, M['chs']))
    lw = oloft('lw', ostep(470, 520, 300, 330, 30.0, 4, 8, 40.0, 300, 342) + ostep(520, 660, 300, 342, 40.0, 4, 10, 40.0, 300, 342) + ostep(660, 830, 300, 342, 40.0, 4, 10, 34.0, 300, 326), crown=0.9, sh=0.5)
    p.append(mat(lw, M['chs']))
    for sgn in (1, -1):
        p.append(PL(rrect(640, 222, 820, 286, 8), sgn, 58.6, M['blk'], 2.2, 0.8))
        for (cu, cv, fl) in ((672, 246, -1), (712, 262, 1), (752, 244, -1), (792, 262, 1)):
            p.append(spiral(cu, cv, 11, 1.6, sgn, sgn * 61.2, M['fil'], 1.0, fl))
        vein([(650, 236), (690, 252), (730, 240), (770, 256), (812, 238)], sgn, sgn * 61.3, 0.9)
        p += dside_slots(fr, sgn, 58.0, [(650, 234, 700, 246), (650, 254, 700, 266), (720, 234, 790, 246)], 1.6, 3.0) and []
        p += dstamp(['DEATH FROM ABOVE'], 590, 318, sgn, 40.0, 60.0, M['fil'])
        for (cu, cv, fl) in ((660, 274, 1), (760, 270, -1)):
            p.append(spiral(cu, cv, 11, 1.5, sgn, sgn * 59.4, M['fil'], 1.1, fl))
        vein([(630, 292), (700, 286), (780, 292), (860, 280)], sgn, sgn * 59.4, 1.0)
        p += dscrews([(470, 286), (640, 288), (800, 288)], sgn, 57.0, 2.2, M['blk'], 1.2)

        p += drivets(660, 790, 18, 290, sgn, 57.8, 1.3, M['fil'], 0.8)
        p.append(dloop((890, 316), sgn, 46.0, 6.0, M['blk']))
    gd = strip([(586, 340), (584, 372), (610, 382), (640, 372)], 8.0, 12.0, M['blk'], 1.2)
    return join('Frame', [J('Frame', p)] + gd)

def build_butt():
    p = [mat(bevel(cprism('Butt', cp([(906, 196), (926, 200), (926, 300), (906, 304)], 4), 44.0, 8.0), 0.5, 1), M['grp'])]
    for k in range(7): p.append(blk(918, 930, 208 + k * 13, 214 + k * 13, 42.0, M['blk'], 1.0))
    return J('Butt', p)

def build_skull():                                                    # hooded reaper skull relief on both sides
    p = []
    for sgn in (1, -1):
        y = sgn * 62.0
        cowl = cprism('cw', cp([(492, 168), (548, 140), (604, 168), (614, 230), (600, 296), (494, 296), (482, 230)], 6), 14.0, 4.0, y + sgn * 6.0)
        through(cowl, [(504, 176), (548, 156), (592, 176), (600, 232), (588, 286), (508, 286), (496, 232)], ch=1.0, hw=300)
        p.append(mat(bevel(cowl, 0.6, 1), M['chs']))
        p.append(blob('cr', 548, 214, y + sgn * 8.0, 50.0, 12.0, 58.0, M['skl'], 20, 0.03, 0.0, 3))
        for ex in (520, 576):
            p.append(blob('so', ex, 206, y + sgn * 17.0, 15.0, 3.6, 14.0, M['blk'], 14))
            GP.append(blob('ey', ex, 206, y + sgn * 19.6, 11.0, 2.4, 10.0, M['vg'], 14))
        p.append(blob('ns', 548, 236, y + sgn * 18.6, 5.0, 2.0, 6.0, M['blk'], 10))
        p.append(blob('ck', 518, 240, y + sgn * 16.0, 12.0, 4.0, 9.0, M['skl'], 12, 0.03))
        p.append(blob('ck', 578, 240, y + sgn * 16.0, 10.0, 4.0, 8.0, M['skl'], 12, 0.03))
        p.append(mat(bevel(cprism('jw', cp([(520, 250), (576, 250), (570, 290), (526, 290)], 3), 4.0, 1.2, y + sgn * 15.0), 0.3, 1), M['skl']))
        for k in range(6): p.append(mat(bevel(cprism('th', cp(rrect(524 + k * 9, 252, 530 + k * 9, 262, 1), 0.3), 1.6, 0.4, y + sgn * 19.0), 0.1, 1), M['skl']))
        GP.append(mat(bevel(cprism('co', cp(rrect(540, 264, 556, 300, 3), 0.6), 2.0, 0.6, y + sgn * 18.6), 0.1, 1), M['vg']))
        GP.append(mat(bevel(cprism('co2', cp(rrect(560, 270, 574, 300, 3), 0.6), 2.0, 0.6, y + sgn * 18.6), 0.1, 1), M['tp']))
        for k in range(0): p.append(blob('rb', 528 - k * 6, 292 + k * 7, y - sgn * 1.0, 8.0, 3.0, 4.0, M['skl'], 10))
    return J('Skull', p)

FORE = [(456, 318), (504, 326), (452, 412), (436, 420), (418, 410)]
GRIP = [(636, 330), (690, 330), (770, 452), (760, 468), (738, 470)]
def build_fore():
    p = [mat(bevel(cprism('Fore', cp(FORE, 6), 22.0, 6.0), 0.5, 1), M['grp'])]
    for sgn in (1, -1):
        for k in range(6): p.append(mat(tube_path('fr', [V3(486 - k * 9, 334 + k * 13, sgn * 22.4), V3(468 - k * 9, 330 + k * 13, sgn * 22.4)], 1.2, M['blk'], 5), M['blk']))
        vein([(470, 340), (452, 372), (436, 404)], sgn, sgn * 22.4, 0.9)
    return J('Fore', p)
def build_grip():
    p = [mat(bevel(cprism('Grip', cp(GRIP, 6), 22.0, 6.0), 0.5, 1), M['grp'])]
    for sgn in (1, -1):
        p.append(dknurl(680, 740, 352, 440, sgn, 21.6, 10, M['blk'], vertical=False, t=1.0, rib=0.8))
        vein([(670, 344), (706, 392), (744, 446)], sgn, sgn * 23.0, 0.9)
    return J('Grip', p)

def build_core():                                                     # spinning purple core visible through the skull jaw
    GP.append(mat(plathe('cr', [(X(540), 0), (X(540), 12.0), (X(560), 12.0), (X(560), 0)], 16, Z(280)), M['vg']))
    return J('SpinCore', [mat(bevel(plathe('ax', [(X(536), 0), (X(536), 6.0), (X(564), 6.0), (X(564), 0)], 12, Z(280)), 0.3, 1), M['blk'])])
def build_bolt():
    return J('RecoilBolt', [mat(bevel(cyl('kn', P(820, 236), 7.0, 60.0, 70.0, 'Y', 16), 0.6, 1), M['blk']), blk(800, 840, 230, 242, 60.5, M['blk'], 1.0)])

TRG = [(598, 342), (614, 342), (620, 368), (610, 376), (604, 370), (606, 356)]
def build_all():
    materials()
    O = {}
    O['Tube'] = build_tube(); O['Cloth'] = build_cloth(); O['Hood'] = build_hood(); O['Frame'] = build_frame(); O['Butt'] = build_butt(); O['Skull'] = build_skull()
    O['Fore'] = build_fore(); O['Grip'] = build_grip(); O['SpinCore'] = build_core(); O['RecoilBolt'] = build_bolt()
    O['Trigger'] = mat(bevel(cprism('Trigger', cp(TRG, 1.0), 4.0, 1.0), 0.2, 1), M['blk'])
    O['GlowVents'] = join('GlowVents', [g for g in GP if g])
    if any(GL): O['GlowLens'] = join('GlowLens', [g for g in GL if g])
    tri_report(O)
    par = {n: 'Frame' for n in O if n != 'Frame'}
    return finish(O, 'Rifle', par, {'Trigger': P3(600, 344), 'RecoilBolt': P3(820, 236), 'SpinCore': P3(550, 280)})

run(build_all, 'bdx')
