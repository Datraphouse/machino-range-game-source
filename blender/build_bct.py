# BEARCAT - Mythic rat-king pistol (showcase detail kit). Ref: Mythic Grade/Bearcat.jpg (3/4, grid refs/myth/bct_grid.png, 0.27 mm/px, bore V 168).
# Parts: bone slide (relief: 2 white rats + 1 grey rat, scroll curls, green glow veins, gold trim + brass upper trim, glow-fiber front sight,
# rail, rear serrations), bone animal skull at the rear with gold fangs + glowing sockets; red-dot optic (gunmetal, green window + scale);
# gunmetal frame with see-through green glow channel, vented glowing nose fins, gold inlay lines, black catch block + pin, crown LED,
# red jewel in a gold bezel, stamps, screws, rivet row; gold skeleton trigger guard with 3 slots; gold trigger; red cord-wrapped grip
# with 4 carbon diamonds; steel collar; bronze baseplate with a rat emblem + scrolls. Moving: Trigger, Mag, RecoilSlide.
import os, math, random
import bpy
from mathutils import Vector, Matrix
GID, ASSETS, GLB = 'bct', 'assets_leg_bct', 'bct.glb'
_d = os.path.dirname(os.path.abspath(__file__))
exec(open(os.path.join(_d, 'leg_common.py'), encoding='utf8').read())
PX0, PY0, MMPX = 0, 168, 0.27
C0 = (-0.13, 0, -0.04)
def rel(dx, dy, dz): return (C0[0] + dx * 0.62, C0[1] + dy * 0.62, C0[2] + dz * 0.62)
SHOTS = {'side': (rel(0.0, 2.0, 0.0), C0), 'hero': (rel(1.1, 1.3, 0.45), C0),
         'q_front_hi': (rel(1.1, 0.9, 0.7), C0), 'q_rear_hi': (rel(-1.1, 0.9, 0.7), C0),
         'q_front_low': (rel(1.1, -1.0, -0.38), C0), 'q_rear_right': (rel(-1.1, -1.1, 0.38), C0),
         'front': (rel(2.0, 0.0, 0.0), C0), 'rear': (rel(-2.0, 0.0, 0.0), C0),
         'top': (rel(0.0, 0.001, 2.0), C0), 'under': (rel(0.0, 0.001, -2.0), C0)}
GROUPS = {'upper': ['Slide', 'Rats', 'Skull', 'GlowVents', 'GlowLens', 'Optic'], 'lower': ['Frame', 'Trigger', 'Guard', 'Mag', 'RecoilSlide'], 'attach': ['Grip', 'Scroll']}
exec(open(os.path.join(_d, 'fcb_helpers.txt'), encoding='utf8').read())
exec(open(os.path.join(_d, 'leg_detail.py'), encoding='utf8').read())
_src = open(os.path.join(_d, 'form3d.py'), encoding='utf8').read()
_i = _src.index('def pocket'); _j = _src.index('def gear_badge')
exec(_src[_i:_j].replace('for k in range(8):', 'for k in range(2):').replace('t = k / 8', 't = k / 2'))
random.seed(9908)

def materials():
    base_materials()
    M['bone'] = wornH('bct_bone', '#d9cfb3', '#c4b894', metal=0.0, rough=0.55, wear='#f2ead4', edge=1.6, patch=0.8, scratch=0.6, dirt=0.9, seed=99951)
    M['ratw'] = wornH('bct_ratw', '#d8ceb8', '#b8ac94', metal=0.0, rough=0.62, wear='#f4eee0', edge=1.8, patch=0.8, scratch=0.4, dirt=0.95, seed=99952)
    M['ratg'] = wornH('bct_ratg', '#62666c', '#4a4e54', metal=0.75, rough=0.38, wear='#a8acb4', edge=1.8, scratch=0.8, dirt=0.8, seed=99953)
    M['gun'] = wornH('bct_gun', '#55585c', '#3e4044', metal=0.9, rough=0.34, wear='#a4a8ae', edge=1.8, scratch=1.0, dirt=0.7, pits=0.3, seed=99954)
    M['blk'] = wornH('bct_blk', '#202124', '#18191b', metal=0.7, rough=0.35, wear='#62666c', edge=1.5, scratch=0.8, seed=99955)
    M['gld'] = wornH('bct_gld', '#b08a44', '#8c6a30', metal=1.0, rough=0.26, wear='#f0d490', edge=1.6, scratch=0.8, dirt=0.6, seed=99956)
    M['brz'] = wornH('bct_brz', '#7a5e34', '#5e4626', metal=1.0, rough=0.4, wear='#c8a66a', edge=1.8, scratch=0.8, dirt=0.9, seed=99957)
    M['cord'] = wornH('bct_cord', '#7c1622', '#5a0e18', metal=0.0, rough=0.85, wear='#a83a44', edge=0.8, patch=0.6, scratch=0.2, dirt=0.6, seed=99958)
    M['cf'] = wornH('bct_cf', '#1c1d21', '#2a2c32', metal=0.25, rough=0.36, wear='#4a4c54', edge=1.0, seed=99959)
    energy('lens', '#60ff60', 0.6); energy('vg', '#38ff30', 7.0); energy('cy', '#a0ff90', 3.5); energy('tp', '#ff2030', 4.0)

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

# ---------------------------------------------------------------- slide (bone) with relief + skull
SL = ostep(10, 40, 84, 214, 11.0, 4, 3, 13.0, 82, 216) + ostep(40, 740, 82, 216, 13.0, 5, 3, 12.6, 84, 212)
def build_slide():
    p = []
    sl = oloft('Slide', SL, crown=0.78, sh=0.55)
    dvents(sl, 640, 14, 5, 84, 96, 6, hw=8.0)            # top serrations behind the optic
    p.append(mat(sl, M['bone']))
    p.append(xtube(0, 14, 168, 13.0, M['gld'], 28)); p.append(xtube(-4, 2, 168, 9.0, M['blk'], 24))
    p.append(drail(40, 520, 82, 4.0, M['gun'], 10, 2.4))
    p.append(blk(30, 110, 74, 84, 2.4, M['blk'], 0.4)); GP.append(mat(xtube(34, 106, 78, 1.6, M['vg'], 8), M['vg']))     # glow fiber front sight
    for sgn in (1, -1):
        p.append(PL(rrect(20, 204, 720, 214, 2), sgn, 13.0, M['gld'], 0.8, 0.3))                  # gold trim along the slide foot
        p.append(PL(rrect(20, 86, 720, 92, 2), sgn, 12.4, M['brz'], 0.8, 0.3))
        dseams(sl, [[(24, 100), (24, 200)], [(716, 96), (716, 204)]], sgn, 13.0, 1.0, 0.8)
        p += rat(60, 150, 250, 110, sgn, M['ratw'], 11)
        p += rat(285, 112, 270, 110, sgn, M['ratw'], 21)
        p += rat(552, 128, 170, 140, sgn, M['ratg'], 31, crouch=6)
        # scroll curls along the foot and between the rats
        for (cu, cv, r0, fl) in ((40, 190, 14, 1), (150, 196, 12, -1), (230, 192, 13, 1), (330, 196, 12, -1), (420, 192, 13, 1), (500, 196, 12, -1), (640, 196, 11, 1), (700, 186, 12, -1), (270, 110, 10, 1), (520, 104, 10, -1), (30, 110, 10, 1)):
            p.append(spiral(cu, cv, r0, 1.6, sgn, sgn * 13.4, M['brz'], 0.9, fl))
        y = sgn * 13.6
        vein([(30, 180), (70, 176), (110, 186), (160, 170), (210, 188), (260, 178)], sgn, y)
        vein([(230, 150), (250, 170), (272, 196), (300, 182), (330, 196), (380, 186), (440, 194), (520, 182), (560, 196)], sgn, y)
        vein([(100, 120), (140, 112), (180, 124), (210, 108)], sgn, sgn * 12.6, 0.8)
        vein([(470, 100), (500, 112), (530, 96), (560, 110)], sgn, sgn * 12.4, 0.8)
        vein([(600, 190), (650, 186), (700, 196)], sgn, y, 0.8)
        p += dscrews([(30, 96), (706, 96)], sgn, 13.0, 1.4, M['gld'], 0.8)
    return J('Slide', p)

def build_skull():                                                    # bone animal skull cap at the rear of the slide
    p = []
    p.append(blob('cr', 790, 124, 0, 20.0, 14.5, 12.0, M['bone'], 20, 0.03, 0.12, 5))
    p.append(mat(bevel(cprism('sb', cp([(736, 90), (790, 92), (800, 206), (736, 212)], 3), 13.0, 3.0), 0.3, 1), M['bone']))
    p.append(blob('sn', 845, 130, 0, 14.0, 9.0, 7.0, M['bone'], 16, 0.03, 0.3, 6))
    for sgn in (1, -1):
        p.append(blob('soc', 806, 126, sgn * 11.8, 6.0, 3.0, 5.0, M['blk'], 12))
        GP.append(blob('se', 806, 126, sgn * 13.2, 1.8, 1.4, 1.6, M['vg'], 10))
        p.append(blob('zy', 790, 146, sgn * 12.5, 10.0, 2.4, 3.0, M['bone'], 10, 0.03))
        fang = [V3(864, 146, sgn * 6), V3(866, 166, sgn * 6.5), V3(858, 186, sgn * 6.0)]
        p.append(mat(tube_path('fg', fang, 2.2, M['gld'], 8), M['gld']))
        for k in range(4): p.append(blob('tt', 838 + k * 7, 156, sgn * 6.5, 2.0, 1.5, 3.0, M['bone'], 8))
    p.append(blob('jaw', 826, 170, 0, 16.0, 8.0, 5.0, M['bone'], 14, 0.02, 0.2, 7))
    return J('Skull', p)

def build_optic():                                                    # red-dot with green reticle window
    p = []
    od = cprism('od', cp([(530, 12), (612, 10), (622, 60), (622, 78), (530, 78)], 3), 10.0, 2.4)
    through(od, rrect(540, 20, 604, 64, 6), ch=0.4, hw=20)
    p.append(mat(bevel(od, 0.3, 1), M['gun']))
    p.append(mat(bevel(cprism('ob', cp([(600, 54), (712, 54), (722, 80), (600, 80)], 3), 9.0, 2.0), 0.3, 1), M['gun']))
    GL.append(mat(cprism('gl', cp(rrect(540, 20, 604, 64, 6), 1), 1.0, 0.0, 0.0), M['lens']))
    for sgn in (1, -1):
        GP.append(mat(bevel(cprism('sc', cp(rrect(596, 62, 660, 74, 2), 0.5), 0.3, 0.1, sgn * 9.2), 0.05, 1), M['vg']))
        for k in range(6): p.append(mat(cyl('tk', P(600 + k * 10, 68), 0.6, *yy(sgn, 9.0, 9.9), 'Y', 6), M['blk']))
        p += dscrews([(540, 72), (700, 72)], sgn, 9.0, 1.0, M['blk'], 0.6)
        p.append(textw('BCT-RD', 10.0, 690, Z(66), sgn, lambda x, z: 9.05) if True else None)
    p.append(mat(plathe('dot', [(X(572), 0), (X(572), 1.4), (X(575), 1.4), (X(575), 0)], 10, Z(42)), M['vg']))
    return J('Optic', [q for q in p if q])

# ---------------------------------------------------------------- frame (gunmetal) with glow channel + vented nose
FR = ostep(14, 60, 226, 396, 11.0, 3, 4, 12.0, 222, 400) + ostep(60, 220, 222, 400, 12.0, 4, 4, 12.0, 222, 390) + ostep(220, 560, 222, 300, 12.0, 4, 3, 12.0, 222, 300) + ostep(560, 720, 216, 306, 12.0, 4, 4, 13.0, 216, 316)
def build_frame():
    p = []
    fr = oloft('Frame', FR, crown=0.85, sh=0.5)
    dvents(fr, 22, 10, 9, 300, 392, 5, hw=6.0)                         # front fins (open between)
    through(fr, rrect(64, 266, 480, 298, 4), ch=0.4, hw=8.0)           # glow channel window
    dside_slots(fr, 1, 12.0, [(250, 236, 360, 250), (380, 236, 520, 250)], 1.2, 2.0); dside_slots(fr, -1, 12.0, [(250, 236, 360, 250), (380, 236, 520, 250)], 1.2, 2.0)
    p.append(mat(fr, M['gun']))
    p.append(mat(bevel(cprism('dust', cp([(220, 300), (560, 300), (560, 330), (520, 360), (240, 360), (180, 392), (170, 300)], 3), 11.0, 3.0), 0.3, 1), M['gun']))
    GP.append(mat(bevel(cprism('ch', cp(rrect(66, 270, 478, 294, 3), 0.6), 5.0, 0.6), 0.1, 1), M['vg']))
    for k in range(9): GP.append(mat(bevel(cprism('fv', cp(rrect(24 + k * 10, 304, 30 + k * 10, 388, 1), 0.4), 4.0, 0.4), 0.1, 1), M['vg']))
    for sgn in (1, -1):
        for ln in ([(60, 258), (480, 258), (500, 248), (556, 248)], [(220, 304), (330, 304), (345, 290), (520, 290), (556, 304), (556, 340)], [(240, 356), (520, 356), (556, 330)], [(60, 300), (60, 392)]):
            p.append(mat(tube_path('inl', [V3(u, v, sgn * 12.2) for u, v in ln], 0.7, M['gld'], 6), M['gld']))
        p.append(PL(rrect(556, 226, 618, 262, 3), sgn, 12.2, M['blk'], 1.4, 0.4))
        p.append(mat(bevel(cyl('pin', P(588, 244), 4.0, *yy(sgn, 13.0, 15.0), 'Y', 16), 0.3, 1), M['blk']))
        p.append(PL(rrect(626, 246, 668, 282, 3), sgn, 12.4, M['blk'], 1.2, 0.4))
        GP.append(mat(bevel(cprism('crn', cp([(632, 272), (634, 256), (641, 264), (647, 252), (653, 264), (660, 256), (662, 272)], 0.3), 0.4, 0.1, sgn * 13.8), 0.05, 1), M['vg']))
        GP.append(blob('jw', 746, 240, sgn * 13.0, 3.0, 1.6, 3.0, M['tp'], 12))
        p.append(mat(bevel(cyl('jb', P(746, 240), 4.2, *yy(sgn, 12.0, 13.4), 'Y', 16), 0.3, 1), M['gld']))
        p += dscrews([(540, 290), (700, 236), (690, 300)], sgn, 11.6, 1.2, M['blk'], 0.8)
        p += drivets(240, 520, 16, 344, sgn, 11.0, 0.8, M['gld'], 0.6)
        p += dstamp(['BEARCAT  MK-VII', 'RAT KING ARMS  .45 VERMIN'], 400, 318, sgn, 11.2, 34.0, M['blk'])
        p += dlever([(640, 226), (676, 230), (676, 236), (640, 234)], sgn, 12.8, M['blk'])
    # rear tang / beavertail
    p.append(mat(bevel(cprism('tang', cp([(700, 216), (850, 214), (880, 236), (820, 300), (700, 310)], 4), 13.0, 3.0), 0.3, 1), M['gun']))
    return J('Frame', p)

def build_guard():                                                    # gold skeleton trigger guard
    p = []
    g = cprism('Guard', cp([(556, 300), (664, 300), (664, 316), (640, 382), (600, 398), (560, 392), (540, 360), (546, 316)], 4), 9.0, 2.0)
    through(g, [(566, 312), (618, 312), (630, 350), (604, 378), (572, 370), (556, 344)], ch=0.6, hw=20)
    for k in range(3): through(g, rrect(626, 318 + k * 18, 650, 330 + k * 18, 3), ch=0.3, hw=20)
    p.append(mat(bevel(g, 0.3, 1), M['gld']))
    return J('Guard', p)

TRG = [(606, 312), (622, 312), (626, 340), (616, 362), (608, 358), (612, 336)]
GRIP = [(688, 300), (782, 300), (906, 500), (906, 520), (746, 532), (736, 500)]
def build_grip():                                                     # red cord wrap with carbon diamond inlays
    p = [mat(bevel(cprism('Grip', cp(GRIP, 4), 15.0, 4.0), 0.4, 1), M['cord'])]
    for sgn in (1, -1):
        for k in range(30):                                              # wrap cords (raised diagonal ribs)
            t = k / 29.0
            a = (688 + (736 - 688) * t, 300 + (500 - 300) * t); b = (782 + (906 - 782) * t, 300 + (500 - 300) * t)
            p.append(mat(tube_path('cd', [V3(a[0], a[1] - 4, sgn * 14.6), V3(b[0], b[1] + 6, sgn * 14.6)], 1.0, M['cord'], 5), M['cord']))
        for (u, v) in ((774, 334), (790, 392), (812, 446), (836, 490)):
            p.append(mat(bevel(cprism('dm', cp([(u, v - 22), (u + 18, v), (u, v + 22), (u - 18, v)], 1.0), 0.9, 0.3, sgn * 15.6), 0.1, 1), M['cf']))
    p.append(mat(bevel(cprism('col', cp([(736, 496), (906, 492), (912, 520), (744, 534)], 3), 16.0, 3.0), 0.3, 1), M['gun']))
    return J('Grip', p)

def build_mag():                                                      # bronze baseplate with rat emblem
    p = [mat(bevel(cprism('Mag', cp([(744, 534), (912, 520), (916, 610), (770, 636), (748, 610)], 5), 15.5, 4.0), 0.4, 1), M['brz'])]
    for sgn in (1, -1):
        p.append(PL(rrect(770, 548, 896, 616, 6), sgn, 15.5, M['brz'], 1.4, 0.6))
        p += rat(800, 568, 70, 36, sgn, M['brz'], 41, eye=False)
        for k in range(5): p.append(spiral(776 + k * 28, 604, 6, 1.2, sgn, sgn * 17.2, M['brz'], 0.6, 1 if k % 2 else -1))
    return J('Mag', p)

def build_slidecatch():
    return J('RecoilSlide', [mat(bevel(cprism('rs', cp([(700, 100), (740, 100), (740, 112), (700, 112)], 0.6), 14.0, 1.0), 0.2, 1), M['gld'])])

def build_all():
    materials()
    O = {}
    O['Slide'] = build_slide(); O['Skull'] = build_skull(); O['Optic'] = build_optic(); O['Frame'] = build_frame(); O['Guard'] = build_guard(); O['Grip'] = build_grip(); O['Mag'] = build_mag(); O['RecoilSlide'] = build_slidecatch()
    O['Trigger'] = mat(bevel(cprism('Trigger', cp(TRG, 1.0), 3.0, 0.8), 0.2, 1), M['gld'])
    O['GlowVents'] = join('GlowVents', [g for g in GP if g])
    if any(GL): O['GlowLens'] = join('GlowLens', [g for g in GL if g])
    for o in O.values():
        o.scale.y = 1.38; bpy.context.view_layer.update(); bpy.ops.object.select_all(action='DESELECT'); o.select_set(True)
        bpy.context.view_layer.objects.active = o; bpy.ops.object.transform_apply(location=False, rotation=False, scale=True)
    tri_report(O)
    par = {n: 'Frame' for n in O if n != 'Frame'}
    return finish(O, 'Pistol', par, {'Trigger': P3(610, 314), 'Mag': P3(830, 570), 'RecoilSlide': P3(720, 106)})

run(build_all, 'bct')
