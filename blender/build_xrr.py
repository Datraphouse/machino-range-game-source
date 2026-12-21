# EXTREME RADROCKET - Mythic graffiti rocket launcher (showcase detail kit). Ref: Mythic Grade/EXTREME RADROCKET.jpg (3/4 side;
# grid refs/myth/xrr_grid.png, tube straightened onto bore V 140, 0.90 mm/px, muzzle left). Parts: front launch tube with ported bell,
# collars, swept grooves, rainbow hex glow window, BOOM badge + bolt, est. 1999 stamp; spinning muzzle ring (SpinCore); top housing with
# glow slits, front/rear sights, charging slide (RecoilBolt); receiver block (warning plate, counter, scroll belly); side scope with
# magenta lens; rear tube with tape wraps + vent rings + lug; braided green/magenta cables; bandolier of 4 rockets; flared butt disc;
# graffiti fore block + wrapped fore grip; graffiti-wrapped pistol grip; trigger housing (XTREME plate), guard, trigger.
import os, math, random
import bpy, bmesh
from mathutils import Vector, Matrix
GID, ASSETS, GLB = 'xrr', 'assets_leg_xrr', 'xrr.glb'
_d = os.path.dirname(os.path.abspath(__file__))
exec(open(os.path.join(_d, 'leg_common.py'), encoding='utf8').read())
PX0, PY0, MMPX = 0, 140, 0.90
C0 = (-0.60, 0, -0.06)
def rel(dx, dy, dz): return (C0[0] + dx * 1.25, C0[1] + dy * 1.25, C0[2] + dz * 1.25)
SHOTS = {'side': (rel(0.0, 2.0, 0.0), C0), 'hero': (rel(1.1, 1.3, 0.45), C0),
         'q_front_hi': (rel(1.1, 0.9, 0.7), C0), 'q_rear_hi': (rel(-1.1, 0.9, 0.7), C0),
         'q_front_low': (rel(1.1, -1.0, -0.38), C0), 'q_rear_right': (rel(-1.1, -1.1, 0.38), C0),
         'front': (rel(2.0, 0.0, 0.0), C0), 'rear': (rel(-2.0, 0.0, 0.0), C0),
         'top': (rel(0.0, 0.001, 2.0), C0), 'under': (rel(0.0, 0.001, -2.0), C0),
         'zmid': ((-0.62, 0.40, 0.12), (-0.66, 0, 0.0)), 'zfront': ((0.05, 0.45, 0.10), (-0.22, 0, 0.0)), 'zrear': ((-0.98, 0.45, 0.10), (-1.10, 0, 0.0))}
GROUPS = {'upper': ['Tube', 'Top', 'Optic', 'SpinCore', 'RecoilBolt', 'GlowVents', 'GlowLens'], 'lower': ['Rear', 'Cables', 'Rockets', 'Trigger', 'Guard'], 'attach': ['Grip', 'Fore', 'Butt']}
exec(open(os.path.join(_d, 'fcb_helpers.txt'), encoding='utf8').read())
exec(open(os.path.join(_d, 'leg_detail.py'), encoding='utf8').read())
_src = open(os.path.join(_d, 'form3d.py'), encoding='utf8').read()
_i = _src.index('def pocket'); _j = _src.index('def gear_badge')
exec(_src[_i:_j].replace('for k in range(8):', 'for k in range(2):').replace('t = k / 8', 't = k / 2'))
random.seed(8151)

def materials():
    base_materials()
    M['slv'] = wornH('xrr_slv', '#7c8086', '#5e6268', metal=1.0, rough=0.34, wear='#c8ccd2', edge=1.8, scratch=1.0, dirt=0.8, seed=81511)
    M['blk'] = wornH('xrr_blk', '#232428', '#2e3034', metal=0.6, rough=0.36, wear='#6a6c74', edge=1.5, scratch=0.8, dirt=0.6, seed=81512)
    M['wht'] = wornH('xrr_wht', '#e8eaee', '#c8ccd2', metal=0.1, rough=0.4, wear='#ffffff', edge=0.8, scratch=0.4, dirt=0.5, seed=81513)
    M['grn'] = wornH('xrr_grn', '#3ec020', '#2a9a18', metal=0.1, rough=0.45, wear='#9af070', edge=1.0, scratch=0.6, dirt=0.7, seed=81514)
    M['blu'] = wornH('xrr_blu', '#2058c0', '#183c90', metal=0.1, rough=0.45, wear='#70a0ff', edge=1.0, scratch=0.6, dirt=0.7, seed=81515)
    M['brn'] = wornH('xrr_brn', '#4a3426', '#3a281c', metal=0.0, rough=0.7, wear='#7a5c44', edge=1.0, scratch=0.4, dirt=0.8, seed=81516)
    M['brs'] = wornH('xrr_brs', '#b08a44', '#8a6a30', metal=1.0, rough=0.28, wear='#f0d08a', edge=1.4, scratch=0.6, dirt=0.5, seed=81517)
    M['cbg'] = wornH('xrr_cbg', '#5aff30', '#3ad020', metal=0.0, rough=0.6, wear='#b0ff90', edge=0.6, scratch=0.2, dirt=0.3, seed=81518)
    M['cbm'] = wornH('xrr_cbm', '#ff30c0', '#c0208a', metal=0.0, rough=0.6, wear='#ff9ae0', edge=0.6, scratch=0.2, dirt=0.3, seed=81519)
    M['stl'] = M['slv']; M['scl'] = M['blk']; M['gun'] = M['slv']
    M['gld'] = M['brs']
    energy('lens', '#102a10', 1.0); energy('vg', '#60ff30', 3.0); energy('cy', '#ff40d0', 3.0); energy('tp', '#f0ff90', 3.0)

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

R0 = 62.0 * MMPX * 1.0        # front tube radius mm (62 px)
def tube_r(u): return (62.0 if u < 610 else 54.0 if u < 900 else 48.0) * MMPX
def build_tube():                                            # front launch tube: ported bell, swept grooves, hex glow window, BOOM badge
    r = R0; p = []
    p.append(mat(plathe('Tube', [(X(28), 0), (X(28), r - 4), (X(22), r + 3), (X(48), r + 3), (X(52), r), (X(610), r), (X(612), 0)], 18, 0.0), M['slv']))
    p.append(mat(plathe('bore', [(X(20), 0), (X(20), r - 8), (X(30), r - 8), (X(30), 0)], 18, 0.0), M['blk']))
    for k in range(6):                                       # muzzle ports
        a = k * math.pi / 3 + 0.3
        q = mat(bevel(gbox('pt', X(44), X(32), -5.0, 5.0, r - 2, r + 4), 0.3, 1), M['blk']); q.data.transform(Matrix.Rotation(a, 4, 'X')); p.append(q)
    for k in range(8):                                       # collars (surface rhythm)
        u = 70 + k * 30 if k < 3 else 380 + (k - 3) * 52
        p.append(mat(plathe('cl', [(X(u), r - 1), (X(u), r + 1.6), (X(u + 6), r + 1.6), (X(u + 6), r - 1)], 18, 0.0), M['blk' if k % 2 else 'slv']))
    for sgn in (1, -1):
        for k in range(9):                                   # swept diagonal grooves
            u = 228 + k * 15
            p.append(line([(u, 100), (u + 26, 140), (u + 34, 176)], sgn * (r - 0.6), M['blk'], 1.2))
        # hex glow window: flat inset plate with rainbow cells
        p.append(PL(rrect(100, 136, 340, 166, 5), sgn, r - 6.0, M['blk'], 6.0, 0.6))
        for k in range(24):
            u = 106 + k * 9.6; c = M['vg'] if k < 9 else M['tp'] if k < 13 else M['cy']
            for j, v in enumerate((143, 151, 159)):
                GP.append(mat(cprism('hx', [(X(u + 4 * math.cos(a * math.pi / 3) + (2.4 if j % 2 else 0)), Z(v + 3.4 * math.sin(a * math.pi / 3))) for a in range(6)], 0.6, 0.0, sgn * (r - 0.4)), c))
        GP.append(mat(bevel(cprism('mz', cp(rrect(32, 146, 46, 154, 2), 0.2), 0.6, 0.1, sgn * (r + 2.6)), 0.1, 1), M['vg']))
        # BOOM badge: flat sticker plate on the flank + outlined lettering + lightning bolt
        p.append(PL([(352, 142), (400, 110), (596, 104), (612, 108), (600, 172), (370, 176)], sgn, r - 12.0, M['blk'], 12.6, 0.4))
        p.append(text_plate('BOOM', 480, 140, 70, sgn, r + 1.0, M['wht'], 1.0))
        p.append(zap(330, 380, 160, 8, sgn * (r - 0.2), 5 + (sgn > 0), 1.4))
        p += dstamp(['est. 1999'], 110, 122, sgn, r - 2.6, 30.0, M['blk'])
    return J('Tube', p)

def build_top():                                             # top housing with glow slit, sights, side plates
    p = [mat(oloft('Top', ostep(470, 820, 26, 78, 20.0, 9.0, 4.0, 18.0, 30, 78), crown=0.6, sh=0.42), M['slv'])]
    p.append(mat(plathe('tc', [(X(470), 0), (X(470), 14.0), (X(500), 14.0), (X(500), 0)], 14, Z(52)), M['blk']))
    p.append(mat(bevel(cprism('fs', cp([(582, 30), (606, 30), (602, 12), (588, 12)], 1), 6.0, 1.5), 0.3, 1), M['blk']))
    p.append(mat(bevel(cprism('rs', cp([(770, 30), (816, 30), (812, 14), (774, 14)], 1), 9.0, 2.0), 0.3, 1), M['blk']))
    for sgn in (1, -1):
        GP.append(mat(bevel(cprism('ts', cp(rrect(570, 62, 720, 68, 2), 0.2), 0.8, 0.1, sgn * 18.6), 0.1, 1), M['vg']))
        GP.append(mat(bevel(cprism('ts2', cp(rrect(650, 70, 720, 74, 2), 0.2), 0.8, 0.1, sgn * 18.6), 0.1, 1), M['cy']))
        p += dscrews([(490, 66), (800, 66)], sgn, 18.5, 1.4, M['blk'], 0.8)
    p.append(mat(bevel(gbox('tl', X(820), X(470), -12.0, 12.0, Z(80), Z(74)), 0.4, 1), M['blk']))
    return J('Top', p)

def build_mid():                                             # receiver block around the tube + mid tube + engraved belly
    p = [mat(plathe('mt', [(X(606), 0), (X(606), tube_r(700)), (X(905), tube_r(700)), (X(905), 0)], 18, 0.0), M['slv'])]
    p.append(mat(oloft('Rcv', ostep(600, 900, 90, 196, 58.0, 16.0, 14.0, 54.0, 92, 190), crown=0.55, sh=0.42), M['slv']))
    for sgn in (1, -1):
        p.append(PL(rrect(640, 172, 880, 192, 4), sgn, 58.0, M['blk'], 1.0, 0.3))
        p += scrolls((646, 176, 874, 190), sgn, sgn * 59.2, 51 + (sgn > 0), 4, 5)
        p.append(PL(rrect(666, 140, 736, 156, 3), sgn, 57.0, M['wht'], 0.8, 0.2))
        p += dstamp(['WARNING', 'EXPLOSIVE'], 700, 146, sgn, 57.8, 24.0, M['blk'])
        p.append(PL(rrect(840, 106, 892, 136, 4), sgn, 56.0, M['blk'], 0.8, 0.2))
        GP.append(mat(bevel(cprism('cnt', cp(rrect(846, 112, 864, 122, 2), 0.2), 0.6, 0.1, sgn * 56.9), 0.1, 1), M['vg']))
        p.append(blob('kn', 772, 156, sgn * 58.0, 6.0, 3.0, 6.0, M['blk'], 12))
    return J('Receiver', p)

def build_optic():                                           # side scope with glow lens + window
    p = [mat(plathe('Optic', [(X(612), 0), (X(612), 22.0), (X(640), 22.0), (X(646), 18.0), (X(740), 18.0), (X(746), 22.0), (X(772), 22.0), (X(772), 0)], 20, Z(118), -66.0), M['slv'])]
    GL.append(mat(plathe('ol', [(X(610), 0), (X(610), 19.0), (X(613), 19.0), (X(613), 0)], 20, Z(118), -66.0), M['lens']))
    GP.append(mat(plathe('og', [(X(608.5), 12.0), (X(608.5), 19.5), (X(611), 19.5), (X(611), 12.0)], 20, Z(118), -66.0), M['cy']))
    GP.append(mat(plathe('ow', [(X(670), 17.0), (X(670), 18.8), (X(720), 18.8), (X(720), 17.0)], 20, Z(118), -66.0), M['vg']))
    for u in (650, 742): p.append(mat(bevel(gbox('om', X(u + 10), X(u), -66.0, -40.0, Z(122), Z(112)), 0.4, 1), M['blk']))
    return J('Optic', p)

def build_spin():                                            # rotating muzzle ring (spins on each shot)
    r = R0
    p = [mat(plathe('SpinCore', [(X(56), r), (X(56), r + 4.5), (X(66), r + 4.5), (X(66), r)], 18, 0.0), M['blk'])]
    for k in range(6):
        q = mat(bevel(gbox('sb', X(64), X(58), -2.5, 2.5, r + 3.5, r + 6.5), 0.2, 1), M['vg' if k % 2 else 'cy']); q.data.transform(Matrix.Rotation(k * math.pi / 3, 4, 'X')); (GP if True else p).append(q)
    return J('SpinCore', p)

def build_rear():                                            # rear tube with tape wraps + vent ring + strap clamps
    rr = tube_r(1000); p = []
    p.append(mat(plathe('Rear', [(X(900), 0), (X(900), rr + 6), (X(912), rr + 6), (X(912), rr), (X(1300), rr), (X(1300), 0)], 18, 0.0), M['slv']))
    for k in range(5): p.append(mat(bevel(gbox('vt', X(930 + k * 12 + 6), X(930 + k * 12), *yy(1, rr - 2, rr + 2), Z(-10 + 140) + 0.0 + 10, Z(150) - 10), 0.2, 1), M['blk']) if False else None)
    for k in range(9):                                       # tape wraps
        u = 990 + k * 24
        p.append(mat(plathe('tw', [(X(u), rr - 0.5), (X(u), rr + 2.2), (X(u + 16), rr + 2.2), (X(u + 16), rr - 0.5)], 18, 0.0), M['blk'] if k % 3 else M['brn']))
    for k in range(4): p.append(mat(plathe('vr', [(X(920 + k * 14), rr - 0.5), (X(920 + k * 14), rr + 4.0), (X(926 + k * 14), rr + 4.0), (X(926 + k * 14), rr - 0.5)], 18, 0.0), M['blk']))
    p.append(mat(bevel(gbox('hn', X(950), X(928), -5.0, 5.0, Z(140) - rr + 2, Z(214)), 0.6, 1), M['blk']))   # sling lug / support leg
    return J('Rear', [q for q in p if q])

def build_rockets():                                         # 4 spare rockets in a bandolier on the right of the rear tube
    p = []; rr = tube_r(1200)
    p.append(mat(bevel(gbox('bnd', X(1296), X(1196), rr - 4, rr + 6, Z(156), Z(120)), 0.8, 1), M['blk']))
    for k in range(4):
        u = 1212 + k * 24
        p.append(mat(cyl('rk', 'Z', 8.0, 70.0, X(u), Z(118)) if False else plathe('rk', [(0.0, 0), (0.0, 8.5), (60.0, 8.5), (60.0, 0)], 14, 0.0), M['brs']))
        o = p[-1]; o.data.transform(Matrix.Translation((X(u), rr + 14, Z(158))) @ Matrix.Rotation(-math.pi / 2, 4, 'Y'))
        tip = mat(plathe('tp', [(0.0, 0), (0.0, 8.5), (8.0, 8.5), (26.0, 1.0), (26.0, 0)], 14, 0.0), M['slv']); tip.data.transform(Matrix.Translation((X(u), rr + 14, Z(158) + 60.0)) @ Matrix.Rotation(-math.pi / 2, 4, 'Y')); p.append(tip)
        bd = mat(plathe('rb', [(0.0, 8.0), (0.0, 9.2), (6.0, 9.2), (6.0, 8.0)], 14, 0.0), M['blk']); bd.data.transform(Matrix.Translation((X(u), rr + 14, Z(158) + 20.0)) @ Matrix.Rotation(-math.pi / 2, 4, 'Y')); p.append(bd)
    return J('Rockets', p)

def build_cables():                                          # braided green + magenta cables (top run and lower loop)
    p = []
    for k, (m, dy) in enumerate(((M['cbg'], -3.0), (M['cbm'], 3.0))):
        top = [V3(900, 96 + k * 8, 40 + dy), V3(960, 92 + k * 8, 42 + dy), V3(1040, 100 + k * 8, 40 + dy), V3(1130, 96 + k * 8, 34 + dy), V3(1180, 100, 20 + dy)]
        p.append(mat(tube_path('cbt', top, 3.0, m, 8), m))
        low = [V3(796, 168 + k * 6, 54.0), V3(820, 190, 52.0 + dy), V3(900, 214 + k * 10, 44 + dy), V3(980, 232 + k * 6, 30 + dy), V3(1080, 218, 30 + dy), V3(1150, 186 + k * 4, 30 + dy), V3(1170, 172, 20.0)]
        p.append(mat(tube_path('cbl', low, 3.0, m, 8), m))
        for (u, v) in ((900, 96 + k * 8), (1180, 100)): p.append(mat(plathe('ce', [(X(u - 8), 0), (X(u - 8), 4.2), (X(u + 8), 4.2), (X(u + 8), 0)], 10, Z(v if u < 1000 else 100), 40 + dy if u < 1000 else 20 + dy), M['blk']))
    return J('Cables', p)

def graffiti(box, sgn, y, seed, n=10):
    random.seed(seed); u0, v0, u1, v1 = box; out = []
    for _ in range(n):
        cu, cv = random.uniform(u0, u1), random.uniform(v0, v1); w, hh = random.uniform(10, 34), random.uniform(6, 20)
        m = random.choice((M['grn'], M['blu'], M['grn'], M['wht']))
        pts = [(cu + w * math.cos(a) * random.uniform(0.6, 1.0), cv + hh * math.sin(a) * random.uniform(0.6, 1.0)) for a in [i * 2 * math.pi / 7 for i in range(7)]]
        pts = [(min(max(x, u0), u1), min(max(v, v0), v1)) for x, v in pts]
        out.append(mat(cprism('gf', cp(pts, 0.5), 0.3, 0.0, sgn * y), m))
    return out

def build_fore():                                            # graffiti fore block + vertical fore grip
    p = [mat(bevel(cprism('Fore', cp([(338, 192), (610, 192), (606, 246), (360, 244), (334, 226)], 6), 30.0, 9.0), 0.6, 1), M['blk'])]
    for sgn in (1, -1):
        p += graffiti((344, 198, 600, 240), sgn, 30.1, 61 + (sgn > 0), 12)
        GP.append(mat(bevel(cprism('fs', cp(rrect(450, 210, 560, 216, 2), 0.2), 0.8, 0.1, sgn * 30.6), 0.1, 1), M['cy']))
        GP.append(mat(bevel(cprism('fs2', cp(rrect(440, 220, 480, 225, 2), 0.2), 0.8, 0.1, sgn * 30.6), 0.1, 1), M['vg']))
        p.append(blob('fk', 498, 214, sgn * 31.0, 9.0, 3.0, 9.0, M['slv'], 14))
    p.append(mat(bevel(cprism('fg', cp([(470, 244), (530, 244), (528, 400), (532, 412), (470, 412), (474, 400)], 6), 18.0, 6.0), 0.5, 1), M['brn']))
    for k in range(7):
        v = 258 + k * 20
        p.append(mat(bevel(gbox('fw', X(532), X(468), -18.8, 18.8, Z(v + 15), Z(v)), 0.8, 1), M['grn'] if k % 3 == 0 else M['blu'] if k % 3 == 1 else M['brn']))
    return J('Fore', p)

GRIP = [(756, 236), (830, 232), (862, 380), (856, 400), (796, 404), (786, 330)]
def build_grip():
    p = [mat(bevel(cprism('Grip', cp(GRIP, 8), 19.0, 6.0), 0.5, 1), M['brn'])]
    for k in range(6):
        v = 250 + k * 24; a = 0.24
        o = mat(bevel(gbox('gw', X(800 + (v - 240) * a + 38), X(780 + (v - 240) * a - 6), -19.8, 19.8, Z(v + 18), Z(v)), 0.8, 1), M['grn'] if k % 2 else M['blu']); p.append(o)
    for sgn in (1, -1): p += graffiti((770, 250, 850, 390), sgn, 20.6, 71 + (sgn > 0), 8)
    return J('Grip', p)

def build_lower():                                           # trigger housing + guard + XTREME plate
    p = [mat(bevel(cprism('Guard', cp([(660, 190), (840, 190), (836, 236), (690, 240), (664, 226)], 4), 24.0, 7.0), 0.5, 1), M['slv'])]
    gd = [(680, 236), (684, 290), (700, 302), (780, 300), (790, 240)]
    for k in range(len(gd) - 1):
        (u0, v0), (u1, v1) = gd[k], gd[k + 1]; L = math.hypot(u1 - u0, v1 - v0); nu, nv = -(v1 - v0) / L * 3, (u1 - u0) / L * 3; tu, tv = (u1 - u0) / L * 1.5, (v1 - v0) / L * 1.5
        p.append(mat(bevel(cprism('gl', cp([(u0 - tu - nu, v0 - tv - nv), (u1 + tu - nu, v1 + tv - nv), (u1 + tu + nu, v1 + tv + nv), (u0 - tu + nu, v0 - tv + nv)], 0.2), 9.0, 2.0), 0.25, 1), M['slv']))
    for sgn in (1, -1):
        p.append(PL(rrect(676, 200, 760, 222, 3), sgn, 24.0, M['blk'], 0.8, 0.2))
        p.append(text_plate('XTREME', 718, 211, 14, sgn, 24.6, M['wht'], 0.5))
        p += scrolls((770, 198, 830, 228), sgn, sgn * 24.4, 81 + (sgn > 0), 2, 5)
    return J('Guard', p)
TRG = [(736, 236), (748, 236), (752, 256), (744, 276), (736, 272), (740, 254)]

def build_butt():                                            # flared butt disc + shoulder pad
    p = [mat(plathe('Butt', [(X(1296), 0), (X(1296), 50.0), (X(1316), 78.0), (X(1334), 84.0), (X(1344), 80.0), (X(1346), 0)], 24, 0.0), M['slv'])]
    p.append(mat(plathe('bp', [(X(1344), 0), (X(1344), 72.0), (X(1352), 70.0), (X(1352), 0)], 24, 0.0), M['blk']))
    for k in range(3): p.append(mat(plathe('br', [(X(1318 + k * 8), 79.0 + k * 2), (X(1318 + k * 8), 81.5 + k * 2), (X(1322 + k * 8), 81.5 + k * 2), (X(1322 + k * 8), 79.0 + k * 2)], 24, 0.0), M['blk']))
    return J('Butt', p)

def build_all():
    materials()
    O = {}
    O['Tube'] = build_tube(); O['Top'] = build_top(); O['Receiver'] = build_mid(); O['Optic'] = build_optic(); O['SpinCore'] = build_spin()
    O['Rear'] = build_rear(); O['Rockets'] = build_rockets(); O['Cables'] = build_cables(); O['Fore'] = build_fore(); O['Grip'] = build_grip()
    O['Guard'] = build_lower(); O['Butt'] = build_butt()
    O['Trigger'] = mat(bevel(cprism('Trigger', cp(TRG, 1.0), 3.5, 1.0), 0.2, 1), M['slv'])
    O['RecoilBolt'] = mat(bevel(cprism('RecoilBolt', cp(rrect(700, 40, 760, 52, 4), 1.0), 20.6, 1.0), 0.2, 1), M['blk'])
    O['GlowVents'] = join('GlowVents', [g for g in GP if g])
    if any(GL): O['GlowLens'] = join('GlowLens', [g for g in GL if g])
    tri_report(O)
    par = {n: 'Receiver' for n in O if n != 'Receiver'}
    return finish(O, 'Rifle', par, {'Trigger': P3(742, 238), 'RecoilBolt': P3(730, 46), 'SpinCore': P3(61, 140)})

run(build_all, 'xrr')
