# "TENNA" player models (male / female) -- jointed action-figure rig: every body segment is its own rigid part,
# parented in a hierarchy with its origin on the joint, so the viewer can animate it with plain rotations + IK.
# Run: blender -b --python build_tenna.py -- [female] [render] [export] [quick] [shots a,b]
import os, re, random
from mathutils import Matrix, Euler
_dir = os.path.dirname(os.path.abspath(__file__))
_src = open(os.path.join(_dir, 'build_gun.py'), encoding='utf8').read()
def _seg(a, b): return _src[_src.index(a):_src.index(b)]
exec(compile(_src[:_src.index('# --- custom shader zones')], 'gun_head', 'exec'))
FEM = 'female' in ARGS
TAG = 'tennaF' if FEM else 'tennaM'
_tail = _seg('# ------------------------------------------------------------------ cycles', '# ------------------------------------------------------------------ bake')
for a, b in [("'renders'", "'renders', '%s'" % TAG), ("target=(0.13, 0, -0.03)", "target=(0, 0, 1.0)"),
             ("light('key', (0.45, 0.55, 0.55), 0.6, 14)", "light('key', (2.4, 2.4, 3.2), 2.6, 290)"),
             ("light('fill', (-0.4, 0.6, 0.05), 0.8, 4)", "light('fill', (2.0, -2.6, 1.4), 3.2, 60)"),
             ("light('rim', (0.1, -0.5, 0.4), 0.5, 8)", "light('rim', (-2.6, 1.0, 2.6), 2.2, 170)"),
             ("(960, 540) if quick else (1920, 1080)", "(540, 720) if quick else (1080, 1440)"), ("cam.lens = 70", "cam.lens = 62"),
             ("mxn.inputs[2].default_value = 0.22", "mxn.inputs[2].default_value = 0.26"),
             ("scene.view_settings.view_transform = 'Standard'", "scene.view_settings.view_transform = 'AgX'"),
             ("scene.render.image_settings.file_format = 'PNG'", "scene.view_settings.look = 'AgX - Punchy'; scene.render.image_settings.file_format = 'PNG'"),
             ("co.location = loc; co.rotation_euler", "co.location = loc; cam.dof.focus_distance = (Vector(tgt) - Vector(loc)).length; co.rotation_euler")]:
    assert a in _tail, a
    _tail = _tail.replace(a, b)
_tail = re.sub(r"shots = \{.*?\}\n", "shots = SHOTS\n", _tail, flags=re.S)
exec(compile(_tail, 'gun_tail', 'exec'))
C0 = (0, 0, 0.93)
SHOTS = {'ref': ((3.3, -1.55, 1.25), (0, 0, 0.9)), 'hero': ((3.25, 1.35, 1.2), C0), 'front': ((3.6, 0.0, 1.0), C0), 'side': ((0.0, 3.6, 1.0), C0), 'back': ((-3.2, -1.2, 1.3), C0),
         'detail': ((1.35, 0.5, 1.6), (0, 0, 1.47))}
random.seed(7)

# ------------------------------------------------------------------ proportions (mm). Character faces +X, left is +Y.
S = 0.955 if FEM else 1.0                       # height scale
def Z(v): return v * S
SH = 180 if FEM else 214                         # shoulder half-width
HIP = 100 if FEM else 102
ANK, KNEE, HIPZ, WAIST, SHZ, NECK = Z(95), Z(510), Z(940), Z(1085), Z(1445), Z(1515)
ELB, WRI = SHZ - Z(300), SHZ - Z(575)
ARM = (40, 34, 37, 30) if FEM else (49, 42, 43, 35)      # upper arm r0,r1  forearm r0,r1
LEG = (76, 52, 48, 38) if FEM else (82, 58, 54, 42)      # thigh r0,r1  shin r0,r1

M = {}
def build_materials():
    for k, c, r in (('suit', '#66727f', 0.78), ('khaki', '#8d866f', 0.85), ('hood', '#86857a', 0.9), ('armor', '#8c9099', 0.6), ('plate', '#6f7b89', 0.62),
                    ('joint', '#868a94', 0.55), ('boot', '#5f6b78', 0.7), ('mask', '#737c89', 0.55), ('dark', '#3a4049', 0.7)):
        M[k] = simple(k.upper(), c, rough=r)
    for k, (sw, ro) in {'khaki': (0.5, 0.88), 'hood': (0.6, 0.92), 'suit': (0.35, 0.8)}.items():
        b = M[k].node_tree.nodes['Principled BSDF']
        try:
            b.inputs['Sheen Weight'].default_value = sw; b.inputs['Roughness'].default_value = ro
        except Exception: pass
    M['eye'] = simple('GLOWEYE', '#40e0d0' if FEM else '#59c8ff', rough=0.4, emit='#40e0d0' if FEM else '#59c8ff')
    M['eye'].node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value = 6.0

# ------------------------------------------------------------------ shape helpers
def sgn(v): return 1.0 if v >= 0 else -1.0
class Tube:
    """Vertical superellipse tube: stations (z, cx, cy, rx, ry)."""
    def __init__(s, st, e=0.85): s.st = sorted(st); s.e = e
    def at(s, z):
        st = s.st
        if z <= st[0][0]: return st[0][1:]
        if z >= st[-1][0]: return st[-1][1:]
        for a, b in zip(st, st[1:]):
            if a[0] <= z <= b[0]:
                t = (z - a[0]) / (b[0] - a[0]); t = t * t * (3 - 2 * t)
                return tuple(a[i] + (b[i] - a[i]) * t for i in range(1, 5))
    def pt(s, z, a, off=0.0):
        cx, cy, rx, ry = s.at(z); c, sn = cos(a), sin(a)
        n = Vector((c / rx, sn / ry, 0)).normalized()
        return Vector((cx + rx * abs(c) ** s.e * sgn(c), cy + ry * abs(sn) ** s.e * sgn(sn), z)) + n * off, n
    def mesh(s, name, n=24, sub=3):
        zs = []
        for a, b in zip(s.st, s.st[1:]): zs += [a[0] + (b[0] - a[0]) * k / sub for k in range(sub)]
        zs.append(s.st[-1][0])
        bm = bmesh.new(); rings = [[bm.verts.new(s.pt(z, 2 * pi * (i + 0.5) / n)[0]) for i in range(n)] for z in zs]
        for a, b in zip(rings, rings[1:]):
            for i in range(n):
                j = (i + 1) % n; bm.faces.new((a[i], a[j], b[j], b[i]))
        bm.faces.new(rings[0]); bm.faces.new(rings[-1])
        return mk(name, bm)

def shell(tube, name, z0, z1, a0, a1, off, th, nz=5, na=14, zlo=None, zhi=None, flare=None):
    """Curved plate hugging a tube between heights z0..z1 and angles a0..a1 (degrees, 0 = front, 90 = left)."""
    a0, a1 = radians(a0), radians(a1)
    bm = bmesh.new(); outer = []; inner = []
    for j in range(na + 1):
        a = a0 + (a1 - a0) * j / na; u = j / na
        lo = zlo(u) if zlo else z0; hi = zhi(u) if zhi else z1
        co, ci = [], []
        for i in range(nz + 1):
            t = i / nz; z = lo + (hi - lo) * t; f = flare(t) if flare else 0.0
            co.append(bm.verts.new(tube.pt(z, a, off + th + f)[0])); ci.append(bm.verts.new(tube.pt(z, a, off + f * 0.6)[0]))
        outer.append(co); inner.append(ci)
    for j in range(na):
        for i in range(nz):
            bm.faces.new((outer[j][i], outer[j + 1][i], outer[j + 1][i + 1], outer[j][i + 1]))
            bm.faces.new((inner[j][i], inner[j][i + 1], inner[j + 1][i + 1], inner[j + 1][i]))
        bm.faces.new((outer[j][0], inner[j][0], inner[j + 1][0], outer[j + 1][0]))
        bm.faces.new((outer[j][nz], outer[j + 1][nz], inner[j + 1][nz], inner[j][nz]))
    for i in range(nz):
        bm.faces.new((outer[0][i], outer[0][i + 1], inner[0][i + 1], inner[0][i]))
        bm.faces.new((outer[na][i], inner[na][i], inner[na][i + 1], outer[na][i + 1]))
    return mk(name, bm)

def ribbon(name, pts, w, th):
    """Strap following a path of (position, outward normal)."""
    bm = bmesh.new(); rows = []
    for i, (p, n) in enumerate(pts):
        t = (pts[min(i + 1, len(pts) - 1)][0] - pts[max(i - 1, 0)][0]).normalized()
        b = t.cross(n).normalized()
        rows.append([bm.verts.new(p - b * w / 2), bm.verts.new(p + b * w / 2), bm.verts.new(p + b * w / 2 + n * th), bm.verts.new(p - b * w / 2 + n * th)])
    for a, b in zip(rows, rows[1:]):
        for k in range(4):
            j = (k + 1) % 4; bm.faces.new((a[k], a[j], b[j], b[k]))
    bm.faces.new(rows[0]); bm.faces.new(rows[-1])
    return mk(name, bm)

def rod(name, p0, p1, r0, r1, n=10, caps=2):
    """Round-ended limb segment between two arbitrary points."""
    p0, p1 = Vector(p0), Vector(p1); d = (p1 - p0); L = d.length; d.normalize()
    u = d.orthogonal().normalized(); v = d.cross(u)
    bm = bmesh.new(); rings = []
    prof = [(-r0 * cos(pi / 2 * k / caps), r0 * sin(pi / 2 * k / caps)) for k in range(1, caps + 1)]
    prof += [(L + r1 * sin(pi / 2 * k / caps), r1 * cos(pi / 2 * k / caps)) for k in range(0, caps)]
    tip0 = bm.verts.new(p0 - d * r0)
    for (t, r) in prof:
        rings.append([bm.verts.new(p0 + d * t + (u * cos(2 * pi * i / n) + v * sin(2 * pi * i / n)) * r) for i in range(n)])
    tip1 = bm.verts.new(p1 + d * r1)
    for i in range(n):
        j = (i + 1) % n
        bm.faces.new((tip0, rings[0][j], rings[0][i])); bm.faces.new((tip1, rings[-1][i], rings[-1][j]))
        for a, b in zip(rings, rings[1:]): bm.faces.new((a[i], a[j], b[j], b[i]))
    return mk(name, bm)

def ball(name, c, r, n=16): return rod(name, c, (c[0], c[1], c[2] - 0.01), r, r, n, 4)

def xloft(name, stations, n=20, e=0.6):
    """Tube along X: stations (x, ztop, zbot, halfwidth, cy)."""
    bm = bmesh.new(); rings = []
    for (x, zt, zb, hw, cy) in stations:
        zc, hz = (zt + zb) / 2, (zt - zb) / 2
        rings.append([bm.verts.new((x, cy + hw * abs(cos(a)) ** e * sgn(cos(a)), zc + hz * abs(sin(a)) ** e * sgn(sin(a)))) for a in [2 * pi * (i + 0.5) / n for i in range(n)]])
    for a, b in zip(rings, rings[1:]):
        for i in range(n):
            j = (i + 1) % n; bm.faces.new((a[i], a[j], b[j], b[i]))
    bm.faces.new(rings[0]); bm.faces.new(rings[-1])
    return mk(name, bm)

def smoothed(ob, ang=50):
    me = ob.data; me.polygons.foreach_set('use_smooth', [True] * len(me.polygons)); me.set_sharp_from_angle(angle=radians(ang)); return ob
ORG_NAMES = {'pelvis', 'torso', 'neck', 'uarm', 'shoulder', 'farm', 'palm', 'thigh', 'hipball', 'kneeball', 'shin', 'muscle'}
ORG = {}           # part name -> organic (skinned) pieces, in mm world space; they are fused + resculpted later
def part(name, items):
    keep = []
    for o, m in items:
        if o.name.split('.')[0] in ORG_NAMES: ORG.setdefault(name, []).append(o)
        else: keep.append(mat(o, M[m]))
    return join(name, keep)

def ell(name, c, r, rot=(0, 0, 0)):
    """Ellipsoid muscle volume (only used inside the fused skin, never seen on its own)."""
    bm = bmesh.new(); bmesh.ops.create_uvsphere(bm, u_segments=18, v_segments=12, radius=1.0)
    m = Matrix.Translation(Vector(c)) @ Euler(rot).to_matrix().to_4x4() @ Matrix.Diagonal((r[0], r[1], r[2], 1.0))
    bmesh.ops.transform(bm, matrix=m, verts=bm.verts)
    return mk('muscle', bm)
def yy(sg, a, b): return (min(sg * a, sg * b), max(sg * a, sg * b))

# ------------------------------------------------------------------ body tubes
if FEM:
    TORSO = Tube([(WAIST - 20, 0, 0, 82, 106), (Z(1150), 2, 0, 82, 104), (Z(1250), 6, 0, 90, 128), (Z(1350), 10, 0, 98, 150), (Z(1420), 6, 0, 96, 160),
                  (Z(1468), 0, 0, 72, 128), (Z(1505), 0, 0, 50, 62)])
    PELV = Tube([(Z(870), 0, 0, 62, 100), (Z(925), 0, 0, 106, 172), (Z(1000), 0, 0, 110, 174), (Z(1060), 0, 0, 96, 140), (WAIST + 10, 0, 0, 86, 118)])
else:
    TORSO = Tube([(WAIST - 20, 0, 0, 92, 120), (Z(1150), 2, 0, 94, 126), (Z(1250), 8, 0, 106, 154), (Z(1350), 12, 0, 120, 182), (Z(1420), 6, 0, 112, 192),
                  (Z(1468), 0, 0, 80, 150), (Z(1505), 0, 0, 55, 70)])
    PELV = Tube([(Z(870), 0, 0, 66, 100), (Z(925), 0, 0, 100, 152), (Z(1000), 0, 0, 100, 150), (Z(1060), 0, 0, 94, 128), (WAIST + 10, 0, 0, 92, 120)])
HEAD = Tube([(Z(1552), 12, 0, 56, 54), (Z(1590), 15, 0, 80, 70), (Z(1645), 12, 0, 92, 79), (Z(1700), 8, 0, 90, 79), (Z(1748), 2, 0, 70, 65), (Z(1776), 0, 0, 30, 30)], 0.78)

def build_pelvis():
    it = [(PELV.mesh('pelvis'), 'suit')]
    for sg in (1, -1):
        it.append((ell('muscle', (-62, sg * 62, Z(930)), (52, 68, 82), (0, 0.25, 0)), 'suit'))       # glute
        it.append((ell('muscle', (40, sg * 70, Z(960)), (44, 50, 70)), 'suit'))                       # hip flexor
    it.append((shell(PELV, 'belt', WAIST - 44, WAIST + 6, -180, 180, 3, 9, 2, 40), 'khaki'))
    it.append((shell(PELV, 'belt2', WAIST - 62, WAIST - 48, -180, 180, 4, 6, 1, 40), 'khaki'))
    for a in (-52, -28, 28, 52, 118, -118, 180):
        it.append((shell(PELV, 'loop', WAIST - 50, WAIST + 10, a - 4, a + 4, 11, 4, 1, 2), 'khaki'))
    if FEM:
        it.append((shell(PELV, 'buckle', WAIST - 40, WAIST + 2, -12, 12, 12, 6, 1, 4), 'armor'))
        it.append((shell(PELV, 'buckle2', WAIST - 30, WAIST - 8, -6, 6, 17, 3, 1, 2), 'khaki'))
    else:
        for k in range(3):
            it.append((shell(PELV, 'bstrap', WAIST - 38 + 13 * k, WAIST - 30 + 13 * k, -40, 62, 12, 4, 1, 16), 'khaki'))
    for sg in (1, -1):          # groin harness: V from belt centre down to the outside of each thigh
        pts = [PELV.pt(WAIST - 50 - (WAIST - 50 - Z(905)) * t, radians(sg * (10 + 62 * t)), 3) for t in [k / 10 for k in range(11)]]
        it.append((ribbon('vstrap', pts, 30, 6), 'khaki'))
    return part('Pelvis', it)

def build_torso():
    it = [(TORSO.mesh('torso', 28), 'suit')]
    k = 0.85 if FEM else 1.0
    for sg in (1, -1):
        if not FEM: it.append((ell('muscle', (72, sg * 64, Z(1338)), (40, 70, 52), (sg * 0.15, 0, 0)), 'suit'))   # pec
        it.append((ell('muscle', (-40, sg * 110 * k, Z(1290)), (62, 52, 120), (sg * -0.25, 0, 0)), 'suit'))       # lat
        it.append((ell('muscle', (-22, sg * 72 * k, Z(1468)), (46, 64, 34), (sg * 0.45, 0, 0)), 'suit'))          # trapezius
        it.append((ell('muscle', (-70, sg * 46 * k, Z(1380)), (34, 50, 70)), 'suit'))                              # shoulder blade
        it.append((ell('muscle', (52 if FEM else 66, sg * 40 * k, Z(1160)), (30, 50, 76)), 'suit'))                               # obliques / abs
    # corset vest: front panels + seams + side lacing
    it.append((shell(TORSO, 'vest', WAIST - 10, Z(1335), -64, 64, 3, 8, 6, 20, zhi=lambda u: Z(1335) + Z(34) * (1 - abs(2 * u - 1) ** 1.6) * (0.2 if FEM else 1)), 'khaki'))
    for a in (-34, -11, 11, 34):
        it.append((shell(TORSO, 'seam', WAIST, Z(1325), a - 1.6, a + 1.6, 10.5, 3.5, 6, 1), 'khaki'))
    for sg in (1, -1):
        it.append((shell(TORSO, 'vside', WAIST - 5, Z(1300), sg * 64 - 2, sg * 64 + 8 * sg if sg > 0 else sg * 64 + 2, 3, 6, 5, 2) if False else
                   shell(TORSO, 'vside', WAIST - 5, Z(1300), min(sg * 62, sg * 74), max(sg * 62, sg * 74), 4, 9, 5, 3), 'khaki'))
        for k in range(3):
            z = Z(1140 + 52 * k)
            it.append((shell(TORSO, 'lace', z, z + Z(13), min(sg * 58, sg * 80), max(sg * 58, sg * 80), 12.5, 4, 1, 4), 'khaki'))
    if FEM:
        for sg in (1, -1):
            it.append((ell('muscle', (58, sg * 56, Z(1330)), (50, 52, 50)), 'suit'))
            it.append((shell(TORSO, 'cupband', Z(1280), Z(1300), min(sg * 6, sg * 60), max(sg * 6, sg * 60), 10, 5, 1, 8), 'khaki'))
    # shoulder yoke / collar piece
    it.append((shell(TORSO, 'yoke', Z(1392), Z(1462), -180, 180, 4, 7, 3, 36, zlo=lambda u: Z(1392) + Z(40) * abs(sin(2 * pi * u))), 'khaki'))
    # diagonal bandolier: right shoulder -> left hip, with a buckle and a second thin strap
    def band(off, a_from, a_to, z_from, z_to, n=16):
        return [TORSO.pt(z_from + (z_to - z_from) * t, radians(a_from + (a_to - a_from) * t), off) for t in [k / n for k in range(n + 1)]]
    it.append((ribbon('bando', band(12, -52, 66, Z(1456), WAIST + 30), 42, 7), 'khaki'))
    it.append((ribbon('bando2', band(13, 12, 70, Z(1250), WAIST + 70, 8), 20, 6), 'khaki'))
    p, n = TORSO.pt(Z(1208), radians(40), 19)
    it.append((shell(TORSO, 'buckle', Z(1188), Z(1232), 33, 49, 19, 6, 1, 3), 'khaki'))
    it.append((shell(TORSO, 'buckle2', Z(1198), Z(1222), 37, 45, 25, 3, 1, 2), 'armor'))
    it.append((ribbon('bandoback', band(12, -52, -150, Z(1456), Z(1380), 8), 42, 7), 'khaki'))
    it.append((ribbon('bandoback2', band(11, -150, -250, Z(1380), WAIST + 30, 14), 42, 7), 'khaki'))
    # left backpack strap + chest patch
    it.append((ribbon('lstrap', band(11, 56, 62, Z(1458), Z(1300), 8), 30, 6), 'khaki'))
    it.append((shell(TORSO, 'patch', Z(1392), Z(1432), 30, 50, 17.5, 5, 1, 4), 'armor'))
    # cowl / scarf draped round the neck with a ragged front
    COWL = Tube([(Z(1380), 26, 0, 96, 132), (Z(1420), 18, 0, 116, 158), (Z(1462), 6, 0, 112, 150), (Z(1500), 0, 0, 90, 104), (Z(1532), -2, 0, 74, 84)], 0.9)
    def rag(u):
        f = max(0.0, 1 - abs(2 * u - 1) * 2.6)                         # only the front hangs low
        return Z(1432) - Z(74) * f - Z(16) * (0.5 + 0.5 * sin(u * 61)) * (f > 0)
    it.append((shell(COWL, 'cowl', Z(1380), Z(1538), -180, 180, 0, 7, 6, 44, zlo=rag), 'hood'))
    for k in range(3):
        pts = [COWL.pt(Z(1492 - 20 * k) - Z(26 + 20 * k) * (1 - (a / 78.0) ** 2), radians(a), 6.5 + k) for a in range(-78, 79, 12)]
        it.append((ribbon('swag', pts, 17, 6), 'hood'))
    it.append((rod('neck', (0, 0, Z(1440)), (6, 0, Z(1575)), 54 if not FEM else 46, 46 if not FEM else 40, 18), 'suit'))
    for sg in (1, -1): it.append((rod('muscle', (-6, sg * 22, Z(1560)), (30, sg * 46, Z(1452)), 16, 20, 12), 'suit'))   # sternocleidomastoid
    return part('Torso', it)

def build_head():
    it = [(HEAD.mesh('head', 26), 'mask')]
    it.append((shell(HEAD, 'brow', Z(1672), Z(1702), -62, 62, 3, 7, 2, 12, zlo=lambda u: Z(1672) + Z(16) * abs(2 * u - 1)), 'mask'))
    for sg in (1, -1):
        it.append((shell(HEAD, 'cheek', Z(1588), Z(1650), min(sg * 28, sg * 78), max(sg * 28, sg * 78), 3, 7, 3, 6,
                         zhi=lambda u, sg=sg: Z(1650) - Z(22) * (u if sg > 0 else 1 - u)), 'mask'))
        eye = prism('eye', [(sg * 17, Z(1651)), (sg * 46, Z(1661)), (sg * 45, Z(1670)), (sg * 19, Z(1663))], 'X', 80, 101.5)
        it.append((eye, 'eye'))
        it.append((prism('socket', [(sg * 12, Z(1645)), (sg * 52, Z(1658)), (sg * 50, Z(1676)), (sg * 14, Z(1668))], 'X', 78, 99), 'dark'))
        it.append((shell(HEAD, 'jawl', Z(1556), Z(1596), min(sg * 30, sg * 96), max(sg * 30, sg * 96), 2, 6, 2, 6), 'mask'))
    snout = prism('snout', smooth([(84, Z(1642), 1), (106, Z(1634)), (113, Z(1604)), (104, Z(1570)), (82, Z(1562), 1)], 1), 'Y', -27, 27)
    cut(snout, prism('c', [(28, Z(1650)), (28, Z(1590)), (14, Z(1650))], 'X', 60, 130), prism('c', [(-28, Z(1650)), (-14, Z(1650)), (-28, Z(1590))], 'X', 60, 130))
    it.append((bevel(snout, 2.5, 2), 'mask'))
    for k in range(3):
        it.append((box('vent', 105, 114.5, -16, 16, Z(1588 + 9 * k), Z(1592 + 9 * k)), 'dark'))
    it.append((bevel(prism('chin', [(70, Z(1575)), (100, Z(1566)), (92, Z(1546)), (60, Z(1550))], 'Y', -20, 20), 2, 2), 'mask'))
    it.append((bevel(prism('crest', [(84, Z(1694)), (100, Z(1712)), (95, Z(1748)), (78, Z(1722))], 'Y', -7, 7), 1.5, 2), 'mask'))
    # hood: thick shell with a face opening, peaked forward
    HO = Tube([(Z(1500), -10, 0, 94, 100), (Z(1560), -12, 0, 110, 108), (Z(1650), -6, 0, 118, 112), (Z(1740), -2, 0, 112, 106), (Z(1792), 6, 0, 86, 80), (Z(1822), 14, 0, 40, 34)], 0.95)
    HI = Tube([(Z(1480), -10, 0, 86, 92), (Z(1560), -12, 0, 101, 99), (Z(1650), -6, 0, 109, 103), (Z(1740), -2, 0, 103, 97), (Z(1786), 6, 0, 76, 70), (Z(1810), 14, 0, 30, 26)], 0.95)
    hood = HO.mesh('hood', 30)
    opening = prism('c', smooth([(-72, Z(1540), 1), (72, Z(1540), 1), (94, Z(1640)), (80, Z(1742)), (0, Z(1798)), (-80, Z(1742)), (-94, Z(1640))], 2), 'X', 10, 260)
    cut(hood, HI.mesh('c', 30), opening)
    it.append((hood, 'hood'))
    it.append((shell(HO, 'hem', Z(1560), Z(1790), -40, 40, 0.5, 5, 6, 10, zlo=lambda u: Z(1560), zhi=lambda u: Z(1790)) if False else
               shell(HO, 'drape', Z(1448), Z(1560), 95, 265, 2, 7, 3, 18), 'hood'))
    return part('Head', it)

def build_arm():
    """Left arm (y = +SH); the right arm is mirrored."""
    UA = Tube([(ELB, 0, SH, ARM[1], ARM[1]), (SHZ - Z(60), 0, SH, ARM[0], ARM[0]), (SHZ + 10, 0, SH, ARM[0] * 0.9, ARM[0] * 0.9)], 1.0)
    up = [(UA.mesh('uarm', 20), 'suit'), (ball('shoulder', (0, SH, SHZ), ARM[0] + 4), 'suit'),
          (shell(UA, 'sleeve', ELB + Z(62), SHZ - Z(70), -180, 180, 2, 8, 6, 22, flare=lambda t: 4 * t), 'khaki'),
          (shell(UA, 'ering', ELB + Z(36), ELB + Z(58), -180, 180, 1, 7, 1, 22), 'joint'),
          (shell(UA, 'bicep2', SHZ - Z(118), SHZ - Z(104), -180, 180, 9, 3, 1, 20), 'khaki'),
          (ball('elbow', (0, SH, ELB), ARM[1] + 3), 'joint'),
          (cyl('pin', (0, ELB), ARM[1] * 0.55, SH - ARM[1] - 6, SH + ARM[1] + 6, 'Y', 14), 'joint'),
          (ell('muscle', (4, SH + 8, SHZ - Z(40)), (ARM[0] + 10, ARM[0] + 12, Z(92))), 'suit'),             # deltoid
          (ell('muscle', (ARM[0] * 0.45, SH, SHZ - Z(170)), (ARM[0] * 0.7, ARM[0] * 0.8, Z(80))), 'suit'),   # biceps
          (ell('muscle', (-ARM[0] * 0.45, SH, SHZ - Z(150)), (ARM[0] * 0.72, ARM[0] * 0.85, Z(100))), 'suit')]   # triceps
    FA = Tube([(WRI, 0, SH, ARM[3], ARM[3]), (ELB - Z(70), 0, SH, ARM[2] + 2, ARM[2] + 2), (ELB, 0, SH, ARM[2], ARM[2])], 1.0)
    fl = lambda t: 7 * t * t
    fo = [(FA.mesh('farm', 20), 'suit'), (ell('muscle', (8, SH - 6, ELB - Z(80)), (ARM[2] * 0.85, ARM[2] * 0.8, Z(80))), 'suit'),
          (shell(FA, 'bracerU', ELB - Z(112), ELB - Z(42), -180, 180, 3, 8, 3, 20, flare=fl), 'khaki'),
          (shell(FA, 'bracerL', WRI + Z(28), WRI + Z(140), -180, 180, 3, 9, 3, 20, flare=fl), 'khaki'),
          (shell(FA, 'trim', WRI + Z(132), WRI + Z(142), -180, 180, 13, 3, 1, 20), 'khaki'),
          (shell(FA, 'cuff', WRI + 2, WRI + Z(30), -180, 180, 2, 7, 1, 20), 'joint')]
    # hand: palm faces the body (-Y for the left hand), fingers pre-curled into a relaxed grip
    hd = [(Tube([(WRI - Z(86), 4, SH, 40, 14), (WRI - Z(40), 3, SH, 42, 16), (WRI + 4, 0, SH, 30, 19)], 0.7).mesh('palm', 16), 'suit'),
          (shell(Tube([(WRI - Z(80), 4, SH, 40, 14), (WRI, 0, SH, 34, 18)], 0.7), 'guard', WRI - Z(70), WRI - Z(14), 40, 140, 2, 5, 2, 6), 'plate')]
    # fingers: three phalanges each, built straight, every one its own node pivoting on its knuckle (k = 3 is the index finger)
    fing = []
    for k in range(4):
        x = -27 + 20.5 * k + 4; p = Vector((x, SH - 3, WRI - Z(84))); par = 'HandL'
        for j, (L, r) in enumerate(((36 - 3 * abs(k - 1.5), 9.6), (27, 8.8), (22, 8.0))):
            q = p + Vector((0, 0, -Z(L))); nm = 'Fing%d_%dL' % (k, j)
            its = [(rod('ph', p, q, r, r * 0.92, 12, 3), 'suit')]
            if j < 2: its.append((shell(Tube([(q.z + 4, p.x, p.y, r + 0.6, r + 0.6), (p.z - 4, p.x, p.y, r + 0.6, r + 0.6)], 1.0), 'knuckle', p.z - Z(L) * 0.55, p.z - 3, 35, 145, 0.5, 2.2, 2, 6), 'plate'))
            fing.append((nm, par, tuple(p), part(nm, its))); par = nm; p = q
    p = Vector((36, SH - 4, WRI - Z(28))); par = 'HandL'
    for j, (d, L, r) in enumerate((((0.75, -0.25, -0.62), 40, 12.5), ((0.45, -0.6, -0.66), 30, 10.5), ((0.1, -0.8, -0.6), 24, 9.5))):
        q = p + Vector(d).normalized() * Z(L); nm = 'Thumb_%dL' % j
        fing.append((nm, par, tuple(p), part(nm, [(rod('ph', p, q, r, r * 0.9, 12, 3), 'suit')]))); par = nm; p = q
    return part('UpperArmL', up), part('ForearmL', fo), part('HandL', hd), fing

def build_leg():
    TH = Tube([(KNEE, 0, HIP, LEG[1], LEG[1]), (HIPZ - Z(120), 4, HIP, LEG[0], LEG[0] * 0.98), (HIPZ + 30, 0, HIP, LEG[0] * 0.92, LEG[0] * 0.9)], 0.95)
    th = [(TH.mesh('thigh', 20), 'suit'), (ball('hipball', (0, HIP, HIPZ), LEG[0] * 0.93), 'suit'),
          (ell('muscle', (LEG[0] * 0.35, HIP + 6, KNEE + Z(250)), (LEG[0] * 0.75, LEG[0] * 0.8, Z(170))), 'suit'),      # quadriceps
          (ell('muscle', (LEG[0] * 0.3, HIP - LEG[0] * 0.35, KNEE + Z(110)), (LEG[0] * 0.5, LEG[0] * 0.5, Z(80))), 'suit'),   # vastus medialis
          (ell('muscle', (-LEG[0] * 0.35, HIP, KNEE + Z(230)), (LEG[0] * 0.7, LEG[0] * 0.75, Z(170))), 'suit'),         # hamstrings
          (shell(TH, 'tband', KNEE + Z(118), KNEE + Z(168), -180, 180, 2, 7, 1, 24), 'khaki'),
          (ball('kneeball', (0, HIP, KNEE), LEG[1] + 2), 'suit')]
    if FEM:
        th.append((shell(TH, 'tplate', KNEE + Z(190), HIPZ - Z(40), 20, 150, 3, 7, 4, 10, zhi=lambda u: HIPZ - Z(40) - Z(60) * abs(2 * u - 1)), 'plate'))
    # knee guard: angular plate strapped to the thigh band
    kp = shell(TH, 'kneepad', KNEE - Z(40), KNEE + Z(100), -50, 50, 5, 8, 4, 8,
               zhi=lambda u: KNEE + Z(120) - Z(34) * abs(2 * u - 1), zlo=lambda u: KNEE - Z(48) + Z(40) * abs(2 * u - 1) ** 1.5, flare=lambda t: 5 * sin(pi * t))
    th.append((kp, 'armor'))
    th.append((shell(TH, 'kneerib', KNEE + Z(10), KNEE + Z(80), -9, 9, 26, 6, 3, 2), 'armor'))
    F = LEG[1]
    th.append((bevel(prism('kplate', [(F + 26, KNEE + Z(96)), (F + 40, KNEE + Z(56)), (F + 40, KNEE + Z(4)), (F + 30, KNEE - Z(28)), (F + 16, KNEE - Z(12)), (F + 16, KNEE + Z(74))], 'Y', HIP - 31, HIP + 31), 2.2, 2), 'armor'))
    SN = Tube([(ANK - 10, -4, HIP, LEG[3], LEG[3]), (ANK + Z(120), -8, HIP, LEG[3] + 6, LEG[3] + 4), (KNEE - Z(130), -10, HIP, LEG[2] + 6, LEG[2] + 2), (KNEE, 0, HIP, LEG[2], LEG[2])], 0.95)
    sn = [(SN.mesh('shin', 20), 'suit'), (ell('muscle', (-LEG[2] * 0.45, HIP, KNEE - Z(140)), (LEG[2] * 0.75, LEG[2] * 0.85, Z(105))), 'suit'),   # calf
          (shell(SN, 'greave', ANK + Z(70), KNEE - Z(30), -125, 125, 6, 12, 6, 16,
                 zhi=lambda u: KNEE - Z(30) - Z(150) * abs(2 * u - 1) ** 0.9, flare=lambda t: 16 * t ** 2 + 3), 'armor'),
          (shell(SN, 'ridge', ANK + Z(90), KNEE - Z(62), -10, 10, 20, 6, 5, 2), 'armor'),
          (bevel(prism('splate', [(LEG[2] + 26, KNEE - Z(150)), (LEG[2] + 34, KNEE - Z(185)), (LEG[2] + 32, KNEE - Z(255)), (LEG[2] + 20, KNEE - Z(275)), (LEG[2] + 18, KNEE - Z(170))], 'Y', HIP - 26, HIP + 26), 1.8, 2), 'armor'),
          (shell(SN, 'calf', ANK + Z(110), KNEE - Z(110), 118, 242, 4, 7, 3, 8), 'khaki'),
          (shell(SN, 'cuff', ANK + Z(28), ANK + Z(118), -180, 180, 7, 12, 3, 22, flare=lambda t: 9 * t * t,
                 zhi=lambda u: ANK + Z(118) - Z(26) * abs(sin(pi * u * 2)) ** 2), 'armor')]
    ft = [(xloft('boot', [(-80, ANK - 30, 0, 34, HIP), (-52, ANK + 6, 0, 44, HIP), (0, ANK + 14, 0, 47, HIP), (70, ANK - 22, 0, 50, HIP), (135, 50, 0, 49, HIP),
                          (185, 34, 0, 42, HIP), (206, 18, 0, 26, HIP)], 20, 0.62), 'boot'),
          (xloft('sole', [(-82, 12, -1, 37, HIP), (0, 12, -1, 50, HIP), (120, 12, -1, 52, HIP), (190, 12, -1, 44, HIP), (210, 10, -1, 26, HIP)], 20, 0.5), 'dark'),
          (ball('ankle', (-4, HIP, ANK), LEG[3] + 3), 'boot'),
          (xloft('toecap', [(128, 54, 8, 51, HIP), (170, 46, 8, 48, HIP), (200, 30, 8, 36, HIP), (212, 18, 8, 22, HIP)], 20, 0.62), 'armor')]
    return part('ThighL', th), part('ShinL', sn), part('FootL', ft)

def build_cape():
    """Tattered cape hanging from the shoulders; the viewer bends it procedurally."""
    NU, NV = 22, 20; bm = bmesh.new(); grid = []
    top, bot = Z(1466), Z(150)
    ragged = [random.uniform(0, 1) for _ in range(NU + 1)]
    for j in range(NU + 1):
        u = j / NU; a = radians(105 + 150 * u)                       # wraps from the left shoulder round the back to the right
        row = []
        low = bot + Z(150) * ragged[j] ** 2 + Z(260) * max(0, abs(2 * u - 1) - 0.72) / 0.28 + (Z(60) if j % 3 == 0 else 0)
        for i in range(NV + 1):
            v = i / NV; z = top + (low - top) * v
            p, n = TORSO.pt(min(max(z, WAIST - 20), Z(1466)), a, 0)
            spread = 26 + 150 * v ** 1.15 + 30 * sin(u * 13 + v * 4) * v
            q = Vector((p.x, p.y, z)) + n * spread
            q.x -= 70 * v ** 1.3                                    # drifts backwards as it falls
            q.y *= 1 + 0.25 * v
            row.append(bm.verts.new(q))
        grid.append(row)
    for j in range(NU):
        for i in range(NV): bm.faces.new((grid[j][i], grid[j + 1][i], grid[j + 1][i + 1], grid[j][i + 1]))
    cape = mk('Cape', bm)
    m = cape.modifiers.new('s', 'SOLIDIFY'); m.thickness = 5; m.offset = 0; bake_mods(cape)
    return part('Cape', [(cape, 'hood')])

from math import atan2, exp, sqrt
from mathutils import noise
# ------------------------------------------------------------------ resculpt: fuse the organic volumes into one continuous skin
def tris(o): return sum(len(p.vertices) - 2 for p in o.data.polygons)
def fuse(name, objs, voxel, target, folds):
    o = join(name, objs)
    m = o.modifiers.new('r', 'REMESH'); m.mode = 'VOXEL'; m.voxel_size = voxel; m.adaptivity = 0.0; bake_mods(o)
    m = o.modifiers.new('s', 'SMOOTH'); m.factor = 0.7; m.iterations = 8; bake_mods(o)          # melt muscle volumes together
    bm = bmesh.new(); bm.from_mesh(o.data); bm.normal_update()
    disp = [folds(v.co) for v in bm.verts]
    for v, d in zip(bm.verts, disp): v.co += v.normal * d                                     # fabric folds, seams, cloth noise
    bm.to_mesh(o.data); bm.free()
    n = tris(o)
    if n > target:
        m = o.modifiers.new('d', 'DECIMATE'); m.ratio = target / n; bake_mods(o)
    o.name = name; o.data.name = name; mat(o, M['suit'])
    o.data.polygons.foreach_set('use_smooth', [True] * len(o.data.polygons))
    log('fused', name, n, '->', tris(o)); return o

def groove(x, c, w): return exp(-((x - c) / w) ** 2)
def cloth(c): return 0.8 * noise.noise(c * 0.017) + 0.3 * noise.noise(c * 0.055 + Vector((3, 1, 7)))
def folds_core(c):
    z = c.z; d = cloth(c)
    a = atan2(c.y, c.x)
    if z > WAIST - 60:                                                    # torso: waist folds, side + centre-back seams
        d -= 1.5 * groove(z, WAIST + 45, 40) * max(0.0, sin((z + 16 * sin(a * 3)) * 0.29))
        if z < Z(1450): d -= 1.0 * (groove(abs(a), pi / 2, 0.035) + groove(abs(a), pi, 0.03))
        d -= 0.7 * groove(abs(a), 0.62, 0.025) * (1 if z < Z(1380) else 0)      # princess seams
    for sg in (1, -1):
        dy = c.y - sg * HIP
        if abs(dy) > 120 or z > HIPZ + 40: continue
        b = atan2(dy * sg, c.x)                                           # angle round the leg, +pi/2 = outer side
        d -= 1.5 * groove(z, KNEE, 45) * max(0.0, -c.x / 55) * max(0.0, sin(z * 0.34 + dy * 0.12))     # back-of-knee bunching
        d -= 1.0 * groove(z, HIPZ - 70, 55) * max(0.0, sin((z + sg * dy * 0.9) * 0.21))                # groin pull folds
        d -= 0.9 * groove(b, pi / 2, 0.05)                                                                # outer leg seam
        d -= 0.8 * groove(z, ANK + Z(150), 30) * max(0.0, sin(b * 7 + z * 0.2))                          # boot-top bunching
    return d
def folds_arm(c):
    z = c.z; dy = c.y - SH; d = cloth(c)
    b = atan2(dy, c.x)
    d -= 1.6 * groove(z, ELB, 42) * max(0.0, c.x / 40) * max(0.0, sin(z * 0.38 + dy * 0.15))    # inner-elbow folds
    d -= 0.9 * groove(z, SHZ - Z(95), 40) * max(0.0, sin(z * 0.25 + b * 2))                       # armpit drape
    if z > WRI + 20: d -= 0.8 * groove(abs(b), pi, 0.06)                                          # back-of-arm seam
    return d

BONES = ['Pelvis', 'Torso', 'Head', 'ThighL', 'ShinL', 'FootL', 'ThighR', 'ShinR', 'FootR', 'UpperArmL', 'ForearmL', 'HandL', 'UpperArmR', 'ForearmR', 'HandR']
def segs(sg):
    s = 'L' if sg > 0 else 'R'
    return {'Thigh' + s: [((0, sg * HIP, HIPZ - 35), (0, sg * HIP, KNEE + 25))], 'Shin' + s: [((0, sg * HIP, KNEE - 25), (-6, sg * HIP, ANK + 25))],
            'Foot' + s: [((10, sg * HIP, ANK - 30), (150, sg * HIP, 40))],
            'UpperArm' + s: [((0, sg * SH, SHZ - 25), (0, sg * SH, ELB + 22))], 'Forearm' + s: [((0, sg * SH, ELB - 22), (0, sg * SH, WRI + 20))],
            'Hand' + s: [((2, sg * SH, WRI - 15), (4, sg * SH, WRI - 80))]}
SEG = {'Pelvis': [((0, 0, Z(860)), (0, 0, WAIST - 45))], 'Torso': [((0, 0, WAIST - 5), (0, 0, Z(1440)))], 'Head': [((6, 0, NECK + 15), (10, 0, Z(1700)))]}
SEG.update(segs(1)); SEG.update(segs(-1))
def segdist(p, a, b):
    a, b = Vector(a), Vector(b); ab = b - a; t = max(0.0, min(1.0, (p - a).dot(ab) / ab.length_squared)); return (p - (a + ab * t)).length
def skin_weights(o, cand, extra=None):
    """Smooth distance-falloff skin weights (<= 4 influences, normalised, micro-weights purged), stored as _J0.._J3 / _W0.._W3."""
    me = o.data; nv = len(me.vertices)
    sg = dict((b, SEG[b]) for b in cand)
    if extra: sg.update(extra)
    W = []
    for v in me.vertices:
        row = {}
        for b, ss in sg.items():
            d = min(segdist(v.co, a, c) for a, c in ss); row[b] = 1.0 / max(d, 1.0) ** 4
        W.append(row)
    nb = [[] for _ in range(nv)]
    for e in me.edges: i, j = e.vertices; nb[i].append(j); nb[j].append(i)
    for _ in range(4):                                                       # blur pass
        W = [{b: 0.5 * W[i][b] / sum(W[i].values()) + 0.5 * sum(W[j][b] / sum(W[j].values()) for j in nb[i]) / max(len(nb[i]), 1) for b in W[i]} for i in range(nv)]
    J = [[0.0] * nv for _ in range(4)]; Wt = [[0.0] * nv for _ in range(4)]
    for i, row in enumerate(W):
        top = sorted(row.items(), key=lambda kv: -kv[1])[:4]; s = sum(w for _, w in top)
        top = [(b, w / s) for b, w in top]; top = [(b, w) for b, w in top if w >= 0.01]; s = sum(w for _, w in top)
        for k, (b, w) in enumerate(top): J[k][i] = float(BONES.index(b)); Wt[k][i] = w / s
    for k in range(4):
        a = me.attributes.new('_J%d' % k, 'FLOAT', 'POINT'); a.data.foreach_set('value', J[k])
        a = me.attributes.new('_W%d' % k, 'FLOAT', 'POINT'); a.data.foreach_set('value', Wt[k])

def build_character():
    build_materials()
    O = {}
    O['Pelvis'] = build_pelvis(); O['Torso'] = build_torso(); O['Head'] = build_head(); log('core')
    O['UpperArmL'], O['ForearmL'], O['HandL'], fing = build_arm()
    O['ThighL'], O['ShinL'], O['FootL'] = build_leg(); log('limbs')
    for n in ('UpperArm', 'Forearm', 'Hand', 'Thigh', 'Shin', 'Foot'):
        r = mirror_y(O[n + 'L']); r.name = n + 'R'; O[n + 'R'] = r
    piv = dict(Pelvis=(0, 0, Z(1010)), Torso=(0, 0, WAIST), Head=(0, 0, NECK), Cape=(0, 0, WAIST))
    par = dict(Torso='Pelvis', Head='Torso', Cape='Torso')
    for nm, pa, pv, ob in fing:
        O[nm] = ob; piv[nm] = pv; par[nm] = pa
        r = mirror_y(ob); rn = nm[:-1] + 'R'; r.name = rn; O[rn] = r; piv[rn] = (pv[0], -pv[1], pv[2]); par[rn] = pa[:-1] + 'R'
    # left pauldron: layered shoulder armour (asymmetric, like the reference)
    PA = Tube([(SHZ - Z(104), 0, SH + 26, 78, 68), (SHZ - Z(30), 0, SH + 30, 94, 82), (SHZ + Z(26), 0, SH + 18, 92, 84), (SHZ + Z(58), 0, SH + 2, 64, 62), (SHZ + Z(72), 0, SH - 6, 20, 20)], 0.75)
    pa = [(PA.mesh('pauldron', 20), 'plate'), (shell(PA, 'rim', SHZ - Z(108), SHZ - Z(74), -180, 180, 2, 6, 1, 24, flare=lambda t: 8 * (1 - t)), 'plate'),
          (shell(PA, 'upper', SHZ - Z(20), SHZ + Z(50), -180, 180, 3, 7, 3, 24, zlo=lambda u: SHZ - Z(20) + Z(24) * abs(sin(2 * pi * u))), 'plate'),
          (shell(PA, 'ridge', SHZ - Z(60), SHZ + Z(40), 60, 120, 3, 7, 3, 6), 'plate')]
    O['UpperArmL'] = join('UpperArmL', [O['UpperArmL']] + [mat(o, M[m]) for o, m in pa])
    O['Cape'] = build_cape(); log('cape')
    for n, o in O.items():
        o.name = n; o.data.name = n; smoothed(o)
    # ---- the resculpted skin: one fused body + two fused arms, all skinned to the joint nodes
    legR = [mirror_y(o) for o in ORG['ThighL'] + ORG['ShinL']]
    core = fuse('SkinCore', ORG['Pelvis'] + ORG['Torso'] + ORG['ThighL'] + ORG['ShinL'] + legR, 3.6, 36000, folds_core)
    armL = fuse('SkinArmL', ORG['UpperArmL'] + ORG['ForearmL'] + ORG['HandL'], 3.0, 10000, folds_arm)
    armR = mirror_y(armL); armR.name = armR.data.name = 'SkinArmR'
    skin_weights(core, ['Pelvis', 'Torso', 'Head', 'ThighL', 'ShinL', 'FootL', 'ThighR', 'ShinR', 'FootR'])
    for sk, s, sg in ((armL, 'L', 1), (armR, 'R', -1)):
        skin_weights(sk, ['UpperArm' + s, 'Forearm' + s, 'Hand' + s], {'Torso': [((0, sg * SH * 0.45, SHZ + 10), (0, sg * SH * 0.45, SHZ - 120))]})
    log('weights')
    for n in ('UpperArm', 'Forearm', 'Hand', 'Thigh', 'Shin', 'Foot'):
        for sd in 'LR': piv.setdefault(n + sd, None)
    for sg, sd in ((1, 'L'), (-1, 'R')):
        piv.update({'UpperArm' + sd: (0, sg * SH, SHZ), 'Forearm' + sd: (0, sg * SH, ELB), 'Hand' + sd: (0, sg * SH, WRI),
                    'Thigh' + sd: (0, sg * HIP, HIPZ), 'Shin' + sd: (0, sg * HIP, KNEE), 'Foot' + sd: (-4, sg * HIP, ANK)})
        par.update({'UpperArm' + sd: 'Torso', 'Forearm' + sd: 'UpperArm' + sd, 'Hand' + sd: 'Forearm' + sd,
                    'Thigh' + sd: 'Pelvis', 'Shin' + sd: 'Thigh' + sd, 'Foot' + sd: 'Shin' + sd})
    root = bpy.data.objects.new('Tenna', None); COL.objects.link(root)
    for n, o in O.items():
        p = Vector(piv[n])
        for v in o.data.vertices: v.co = (v.co - p) * 0.001
        pp = Vector(piv[par[n]]) if n in par else Vector((0, 0, 0))
        o.location = (p - pp) * 0.001; o.parent = O[par[n]] if n in par else root
    for sk in (core, armL, armR):
        for v in sk.data.vertices: v.co = v.co * 0.001
        sk.parent = root; O[sk.name] = sk
    bpy.context.view_layer.update()
    tr = {n: tris(o) for n, o in O.items()}
    log('TRIANGLES', sum(tr.values()), {k: v for k, v in tr.items() if not k.startswith(('Fing', 'Thumb'))})
    return O

O = build_character()
bpy.ops.wm.save_as_mainfile(filepath=os.path.join(HERE, TAG + '.blend'))
if 'render' in ARGS:
    render_shots('quick' in ARGS)
if 'export' in ARGS:
    out = os.path.join(ROOT, 'game', 'assets_ch'); os.makedirs(out, exist_ok=True)
    bpy.ops.object.select_all(action='DESELECT')
    bpy.ops.export_scene.gltf(filepath=os.path.join(out, TAG + '.glb'), export_format='GLB', export_apply=True, export_yup=True, export_attributes=True,
                              export_image_format='NONE', export_animations=False, export_tangents=False)
    log('exported', TAG)
log('DONE')
