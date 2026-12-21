# FINED EXPLOSIVES - Mythic Celtic revolver grenade launcher (showcase kit). Ref: Mythic Grade/Fined Exposives.jpg (3/4 side,
# no shear, grid refs/myth/fex_grid.png, 0.68 mm/px, bore V 295, muzzle left). Parts: big ported barrel w/ cut window, gold collars,
# black engraved thistle plate + ejector rod; under-barrel tartan strap; drum frame posts + top bridge w/ gear window + green glow
# slug; 6-shot revolving drum (SpinCore) w/ tartan band, gold chambers + green rods; receiver w/ gold scroll panel, glow strips,
# selector; rail + red dot; angled black fore grip w/ glow rods; bottom rail w/ tartan plate, gold band, green strip, gems;
# pistol grip; sloped stock w/ celtic knot panel + emerald/amethyst gems, skeleton cut, butt pad w/ thistle + gem.
# ELECTRIC ACCELERATOR - Mythic engraved arc SMG (showcase detail kit). Ref: Mythic Grade/Electric Accelarator.jpg (3/4 side,
# de-sheared 0.09, grid refs/myth/eac_grid.png, 0.60 mm/px, bore V 270, muzzle left). Parts: bronze muzzle brake with ports + glowing
# runes; bronze honeycomb handguard with lit cells; steel receiver with gold engraved panels, blue lightning channel, LED display
# window; rail + charging block (RecoilBolt); holo optic with twin glyph screens; four glass energy tubes (glass + arc filament,
# runtime lightning) with bronze sockets into the leather rear block; capacitor ring (SpinCore); lower rail frame with leather inlay;
# slanted leather fore grip, loop tube + ring; leather pistol grip; leather/bronze butt pad + wrapped diagonal strut; steel mag.
import os, math, random
import bpy, bmesh
from mathutils import Vector, Matrix
GID, ASSETS, GLB = 'fex', 'assets_leg_fex', 'fex.glb'
_d = os.path.dirname(os.path.abspath(__file__))
exec(open(os.path.join(_d, 'leg_common.py'), encoding='utf8').read())
PX0, PY0, MMPX = 0, 295, 0.68
C0 = (-0.40, 0, -0.08)
def rel(dx, dy, dz): return (C0[0] + dx * 1.25, C0[1] + dy * 1.25, C0[2] + dz * 1.25)
SHOTS = {'side': (rel(0.0, 2.0, 0.0), C0), 'hero': (rel(1.1, 1.3, 0.45), C0),
         'q_front_hi': (rel(1.1, 0.9, 0.7), C0), 'q_rear_hi': (rel(-1.1, 0.9, 0.7), C0),
         'q_front_low': (rel(1.1, -1.0, -0.38), C0), 'q_rear_right': (rel(-1.1, -1.1, 0.38), C0),
         'front': (rel(2.0, 0.0, 0.0), C0), 'rear': (rel(-2.0, 0.0, 0.0), C0),
         'top': (rel(0.0, 0.001, 2.0), C0), 'under': (rel(0.0, 0.001, -2.0), C0),
         'zmid': ((-0.45, 0.30, 0.06), (-0.45, 0, 0.0)), 'zfront': ((0.05, 0.32, 0.06), (-0.12, 0, 0.0)), 'zrear': ((-0.62, 0.32, 0.06), (-0.62, 0, 0.0))}
GROUPS = {'upper': ['Barrel', 'Frame', 'Receiver', 'Optic', 'GlowVents', 'GlowLens', 'RecoilBolt'], 'lower': ['SpinCore', 'Rail', 'Trigger', 'Fore'], 'attach': ['Stock', 'Grip']}
exec(open(os.path.join(_d, 'fcb_helpers.txt'), encoding='utf8').read())
exec(open(os.path.join(_d, 'leg_detail.py'), encoding='utf8').read())
_src = open(os.path.join(_d, 'form3d.py'), encoding='utf8').read()
_i = _src.index('def pocket'); _j = _src.index('def gear_badge')
exec(_src[_i:_j].replace('for k in range(8):', 'for k in range(2):').replace('t = k / 8', 't = k / 2'))
random.seed(9181)

def materials():
    base_materials()
    M['slv'] = wornH('fex_slv', '#5c6068', '#4a4e56', metal=1.0, rough=0.28, wear='#b0b4ba', edge=1.6, scratch=0.9, dirt=0.6, seed=91811)
    M['tar'] = wornH('fex_tar', '#1e2a3a', '#26323e', metal=0.1, rough=0.6, wear='#4a5a6a', edge=0.8, scratch=0.3, dirt=0.4, seed=91816)
    M['brz'] = wornH('eac_brz', '#8a6a3e', '#6a4e2a', metal=1.0, rough=0.32, wear='#e0b878', edge=1.6, scratch=0.8, dirt=0.8, seed=91612)
    M['gld'] = wornH('eac_gld', '#a08448', '#7a6430', metal=1.0, rough=0.26, wear='#f0d898', edge=1.5, scratch=0.6, dirt=0.6, seed=91613)
    M['lth'] = wornH('elk_lac', '#121416', '#1c1e22', metal=0.3, rough=0.30, wear='#6a5040', edge=1.2, scratch=0.6, dirt=0.8, seed=91614)
    M['blk'] = wornH('eac_blk', '#1c1e22', '#26282c', metal=0.6, rough=0.34, wear='#5a5c64', edge=1.2, scratch=0.6, seed=91615)
    M['stl'] = M['slv']; M['scl'] = M['blk']; M['gun'] = M['slv']
    energy('lens', '#06180e', 1.0); energy('vg', '#30ff70', 3.2); energy('cy', '#20c060', 1.6); energy('tp', '#d8ffe0', 3.0); energy('gem', '#20d060', 1.4); energy('amy', '#a040e0', 1.4)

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
        for i in range(4, 60, 12):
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
def tpts(tb, n=40):                                          # smooth Catmull-Rom through the control points
    P = [V3(u, v, y) for u, v, y in tb]; out = []
    for i in range(len(P) - 1):
        p0, p1, p2, p3 = P[max(i - 1, 0)], P[i], P[i + 1], P[min(i + 2, len(P) - 1)]
        for k in range(n // (len(P) - 1)):
            t = k / (n // (len(P) - 1))
            out.append(0.5 * (2 * p1 + (-p0 + p2) * t + (2 * p0 - 5 * p1 + 4 * p2 - p3) * t * t + (-p0 + 3 * p1 - 3 * p2 + p3) * t ** 3))
    out.append(P[-1]); return out


def rune(u, v, y, seed, s=6):
    random.seed(seed); pts = [(u, v + s), (u, v - s)]
    out = [line(pts, y, M['vg'], 0.5)]
    for _ in range(2):
        a = random.choice((-1, 1)); vv = v + random.uniform(-s, s * 0.4)
        out.append(line([(u, vv), (u + a * s * 0.7, vv - s * 0.6)], y, M['vg'], 0.5))
    return join('rn', out)


def tpts(tb, n=40):                                          # smooth Catmull-Rom through the control points
    P = [V3(u, v, y) for u, v, y in tb]; out = []
    for i in range(len(P) - 1):
        p0, p1, p2, p3 = P[max(i - 1, 0)], P[i], P[i + 1], P[min(i + 2, len(P) - 1)]
        for k in range(n // (len(P) - 1)):
            t = k / (n // (len(P) - 1))
            out.append(0.5 * (2 * p1 + (-p0 + p2) * t + (2 * p0 - 5 * p1 + 4 * p2 - p3) * t * t + (-p0 + 3 * p1 - 3 * p2 + p3) * t ** 3))
    out.append(P[-1]); return out


def rune(u, v, y, seed, s=6):
    random.seed(seed); pts = [(u, v + s), (u, v - s)]
    out = [line(pts, y, M['vg'], 0.5)]
    for _ in range(2):
        a = random.choice((-1, 1)); vv = v + random.uniform(-s, s * 0.4)
        out.append(line([(u, vv), (u + a * s * 0.7, vv - s * 0.6)], y, M['vg'], 0.5))
    return join('rn', out)


def tartan(u0, v0, u1, v1, sgn, d, seed=0, st=14):       # navy tartan plate with gold + green sett lines
    p = [PL(rrect(u0, v0, u1, v1, 3), sgn, d, M['tar'], 1.0, 0.3)]
    y = sgn * (d + 1.1)
    for k, u in enumerate(range(int(u0) + st // 2, int(u1), st)): p.append(line([(u, v0 + 2), (u, v1 - 2)], y, M['gld'] if k % 2 else M['cy'], 0.35 if k % 2 else 0.25))
    for k, v in enumerate(range(int(v0) + st // 2, int(v1), st)): p.append(line([(u0 + 2, v), (u1 - 2, v)], y, M['gld'] if k % 2 else M['cy'], 0.35 if k % 2 else 0.25))
    return p

def knot(u0, u1, v, sgn, y, seed, h=8):                  # celtic knot band: two interlaced sine cords
    n = max(8, int((u1 - u0) / 3))
    a = [(u0 + (u1 - u0) * i / n, v + h * math.sin(i / n * (u1 - u0) / 14 * 6.28)) for i in range(n + 1)]
    b = [(u0 + (u1 - u0) * i / n, v - h * math.sin(i / n * (u1 - u0) / 14 * 6.28)) for i in range(n + 1)]
    return [line(a, y, M['gld'], 0.6), line(b, y, M['gld'], 0.6), line([(u0, v - h - 3), (u1, v - h - 3)], y, M['gld'], 0.4), line([(u0, v + h + 3), (u1, v + h + 3)], y, M['gld'], 0.4)]

def thistle(u, v, y, s=1.0):                             # thistle emblem: head, crown spikes, leaves
    out = [blob('th', u, v, y, 12 * s, 1.0, 9 * s, M['gld'], 10)]
    for k in range(7):
        a = math.pi * (0.15 + 0.7 * k / 6)
        out.append(line([(u + 10 * s * math.cos(a), v - 8 * s * math.sin(a)), (u + 20 * s * math.cos(a), v - 22 * s * math.sin(a))], y, M['gld'], 0.6))
    for sd in (-1, 1): out.append(line([(u, v + 10 * s), (u + sd * 20 * s, v + 22 * s), (u + sd * 34 * s, v + 18 * s)], y, M['gld'], 0.7))
    out.append(line([(u, v + 8 * s), (u, v + 34 * s)], y, M['gld'], 0.7))
    return out

def gem(u, v, y, m, s=8):
    return mat(bevel(cprism('gm', [(X(u), Z(v - s)), (X(u + s * 0.7), Z(v)), (X(u), Z(v + s)), (X(u - s * 0.7), Z(v))], abs(y) + 1.5, 0.0, 0.0), 0.3, 1), m) if False else \
        mat(bevel(cprism('gm', cp([(u, v - s), (u + s * 0.7, v), (u, v + s), (u - s * 0.7, v)], 0.3), 2.0, 0.8, y), 0.2, 1), m)

R0 = 54.0                                                # barrel outer radius px
def build_barrel():
    p = []
    br = plathe('Barrel', [(X(22), 30.0), (X(22), R0 * MMPX * 0.92), (X(36), R0 * MMPX), (X(600), R0 * MMPX), (X(600), 30.0)], 28, 0.0, 0.0)
    through(br, rrect(64, 262, 156, 318, 14), ch=0.8, hw=60)
    p.append(mat(bevel(br, 0.6, 1), M['slv']))
    p.append(mat(plathe('bi', [(X(23), 0), (X(23), 30.5), (X(70), 30.5), (X(70), 0)], 24, 0.0, 0.0), M['blk']))
    for u in (120, 440, 590): p.append(mat(bevel(plathe('bc', [(X(u - 6), R0 * MMPX - 1), (X(u - 6), R0 * MMPX + 2.2), (X(u + 6), R0 * MMPX + 2.2), (X(u + 6), R0 * MMPX - 1)], 28, 0.0, 0.0), 0.4, 1), M['gld']))
    for sgn in (1, -1):
        d = R0 * MMPX * 0.86
        p.append(PL(rrect(170, 248, 430, 336, 12), sgn, d, M['blk'], 1.2, 0.3))
        p += [q for q in scrolls((180, 256, 420, 328), sgn, sgn * (d + 1.4), 71 + (sgn > 0), 2, 13)]
        p += thistle(270, 280, sgn * (d + 1.6), 1.0)
        p.append(mat(bevel(cprism('er', cp(rrect(390, 270, 488, 292, 10), 2), 6.0, 2.0, sgn * (d + 2.0)), 0.5, 1), M['blk']))
    return J('Barrel', [q for q in p if q])

UB = [(70, 336), (440, 336), (440, 384), (90, 384), (70, 370)]
DC, DR = 380.0, 116.0                                    # drum axis V, drum radius px
def build_frame():                                       # under-barrel strap, drum frame posts, top bridge, window w/ gears
    p = [mat(bevel(cprism('Frame', cp(UB, 5), 26.0, 7.0), 0.5, 1), M['slv'])]
    for sgn in (1, -1):
        p += tartan(150, 344, 340, 378, sgn, 26.0)
        p += dscrews([(110, 360), (370, 360)], sgn, 26.0, 1.6, M['slv'], 0.9)
    p.append(mat(bevel(cprism('fp', cp([(500, 230), (540, 230), (540, 560), (500, 560)], 6), 34.0, 8.0), 0.5, 1), M['slv']))
    p.append(mat(bevel(cprism('fb', cp([(540, 212), (820, 212), (820, 262), (540, 262)], 6), 30.0, 8.0), 0.5, 1), M['slv']))
    p.append(mat(bevel(cprism('fr', cp([(820, 212), (870, 212), (870, 520), (820, 520)], 6), 34.0, 8.0), 0.5, 1), M['slv']))
    through(p[-2], rrect(700, 222, 800, 256, 6), ch=0.6, hw=40)
    for sgn in (1, -1):
        p.append(PL(rrect(823, 316, 866, 352, 4), sgn, 34.0, M['gld'], 1.0, 0.3)); p += knot(827, 862, 334, sgn, sgn * 35.2, 3, 6)
        p.append(gem(845, 334, sgn * 35.6, M['gem']))
        p.append(PL(rrect(824, 420, 866, 500, 4), sgn, 34.0, M['gld'], 1.0, 0.3))
        p += dscrews([(520, 250), (520, 540), (846, 230)], sgn, 34.0, 1.6, M['gld'], 0.9)
    GP.append(mat(tube_path('gw', [V3(740, 270, 0), V3(790, 270, 0)], 9.0, M['vg'], 10), M['vg']))
    p.append(mat(bevel(cprism('gr', [(X(770) + 15 * math.cos(k * math.pi / 8), Z(240) + 15 * math.sin(k * math.pi / 8)) for k in range(16)], 30.0, 0.0), 0.6, 1), M['gld']))
    return J('Frame', [q for q in p if q])

def build_drum():                                        # revolving 6-shot drum with tartan band + glow chamber rods (spins)
    p = []
    zc = Z(DC); rr = DR * MMPX
    p.append(mat(bevel(plathe('SpinCore', [(X(544), 8.0), (X(544), rr - 6), (X(552), rr), (X(812), rr), (X(818), rr - 6), (X(818), 8.0)], 36, zc, 0.0), 0.6, 1), M['blk']))
    p.append(mat(bevel(plathe('tb', [(X(620), rr - 1), (X(620), rr + 2.5), (X(712), rr + 2.5), (X(712), rr - 1)], 36, zc, 0.0), 0.4, 1), M['tar']))
    for u in (616, 716): p.append(mat(bevel(plathe('tg', [(X(u - 4), rr), (X(u - 4), rr + 3.6), (X(u + 4), rr + 3.6), (X(u + 4), rr)], 36, zc, 0.0), 0.3, 1), M['gld']))
    for k in range(12):                                   # tartan sett on the band
        a = k * math.pi / 6
        GP.append(mat(tube_path('ts', [(X(622), (rr + 2.7) * math.sin(a), zc + (rr + 2.7) * math.cos(a)), (X(710), (rr + 2.7) * math.sin(a), zc + (rr + 2.7) * math.cos(a))], 0.5, M['cy'] if k % 2 else M['gld'], 4), M['cy'] if k % 2 else M['gld']))
    for k in range(6):
        a = k * math.pi / 3 + math.pi / 6; rc = rr * 0.62
        yy, zz = rc * math.sin(a), zc + rc * math.cos(a)
        p.append(mat(plathe('ch', [(X(538), 0), (X(538), 17.0), (X(548), 17.0), (X(548), 0)], 18, zz, yy), M['gld']))
        GP.append(mat(plathe('cg', [(X(536), 0), (X(536), 12.0), (X(540), 12.0), (X(540), 0)], 16, zz, yy), M['vg']))
        a2 = a + math.pi / 6; rg = rr - 2.2
        GP.append(mat(tube_path('rod', [(X(556), rg * math.sin(a2), zc + rg * math.cos(a2)), (X(612), rg * math.sin(a2), zc + rg * math.cos(a2))], 3.2, M['vg'], 8), M['vg']))
    return J('SpinCore', p)

RC = [(790, 196, 330, 30.0), (830, 190, 336, 33.0), (1040, 200, 330, 32.0), (1080, 214, 316, 28.0)]
def build_receiver():
    p = []
    rc = oloft('Receiver', [(X(u), Z(vt), Z(vb), hw, 11.0, 9.0) for u, vt, vb, hw in RC], crown=0.6, sh=0.42)
    p.append(mat(rc, M['slv']))
    for sgn in (1, -1):
        p.append(PL(rrect(940, 232, 1060, 322, 8), sgn, 32.0, M['blk'], 1.2, 0.3))
        p += scrolls((948, 240, 1052, 314), sgn, sgn * 33.4, 81 + (sgn > 0), 2, 13)
        GP.append(mat(bevel(cprism('gs', cp(rrect(856, 212, 970, 222, 4), 0.2), 0.6, 0.1, sgn * 33.2), 0.1, 1), M['vg']))
        GP.append(mat(bevel(cprism('gs2', cp(rrect(990, 254, 1060, 264, 4), 0.2), 0.6, 0.1, sgn * 33.6), 0.1, 1), M['vg']))
        p.append(mat(bevel(cprism('sl', cp(rrect(880, 262, 930, 276, 6), 1), 2.0, 0.6, sgn * 33.0), 0.3, 1), M['blk']))
    p.append(drail(800, 1000, 190, 12.0, M['slv'], 30, 4.0))
    return J('Receiver', [q for q in p if q])

def build_optic():
    p = [mat(bevel(cprism('Optic', cp([(880, 196), (1044, 196), (1044, 170), (1020, 146), (890, 160)], 4), 22.0, 6.0), 0.5, 1), M['slv'])]
    p.append(mat(bevel(cprism('oh', cp([(898, 168), (980, 168), (980, 128), (960, 104), (906, 104), (898, 118)], 5), 19.0, 5.0), 0.5, 1), M['blk']))
    through(p[-1], rrect(906, 112, 972, 160, 6), ch=0.6, hw=40)
    GL.append(mat(bevel(cprism('og', cp(rrect(906, 112, 972, 160, 6), 0.5), 0.8, 0.2, 0.0), 0.1, 1), M['lens']))
    for sgn in (1, -1): GP.append(ring(938, 136, 9, sgn * 1.0, M['vg'], 0.5, 16)); p += dscrews([(1000, 160), (1030, 184)], sgn, 22.0, 1.2, M['slv'], 0.7)
    return J('Optic', p)

def build_fore():
    p = [mat(bevel(cprism('Fore', cp([(326, 384), (440, 384), (540, 530), (520, 560), (456, 560), (370, 420)], 10), 22.0, 7.0), 0.5, 1), M['blk'])]
    for sgn in (1, -1):
        p.append(PL([(380, 400), (430, 400), (520, 540), (470, 548)], sgn, 22.0, M['gld'], 0.6, 0.2))
        p.append(PL([(388, 410), (426, 410), (506, 534), (474, 538)], sgn, 22.6, M['blk'], 0.8, 0.2))
        p += dscrews([(400, 360)], sgn, 26.0, 1.6, M['slv'], 0.9)
    for (v, r) in ((500, 4.0), (526, 4.0)): GP.append(mat(tube_path('fr', [V3(470, v, 0), V3(540, v, 0)], r, M['vg'], 8), M['vg']))
    return J('Fore', p)

def build_rail():                                        # bottom rail / bipod-style bar with celtic band + green strip
    p = [mat(bevel(cprism('Rail', cp([(360, 536), (1080, 496), (1080, 540), (720, 566), (560, 600), (560, 640), (380, 640), (360, 612)], 8), 26.0, 7.0), 0.5, 1), M['blk'])]
    for sgn in (1, -1):
        p += tartan(394, 576, 540, 628, sgn, 26.0, 0, 12)
        p.append(PL([(700, 548), (1074, 512), (1074, 530), (700, 568)], sgn, 26.0, M['gld'], 0.8, 0.2))
        p += knot(720, 1060, 534, sgn, sgn * 27.0, 5, 5) if False else []
        GP.append(line([(580, 588), (720, 554), (940, 540)], sgn * 26.4, M['vg'], 2.2))
        p.append(gem(1056, 524, sgn * 27.2, M['gem'], 6))
        p += dscrews([(410, 568), (1000, 520), (880, 528)], sgn, 26.0, 1.5, M['slv'], 0.8)
    return J('Rail', [q for q in p if q])

GRIP = [(930, 330), (1000, 330), (1078, 500), (1000, 512)]
def build_grip():
    p = [mat(bevel(cprism('Grip', cp(GRIP, 10), 24.0, 8.0), 0.5, 1), M['blk'])]
    p.append(mat(bevel(cprism('gt', cp([(900, 330), (940, 330), (960, 380), (930, 400)], 3), 14.0, 4.0), 0.4, 1), M['slv']))
    for sgn in (1, -1):
        p.append(PL([(944, 350), (990, 350), (1050, 484), (1006, 492)], sgn, 24.0, M['gld'], 0.6, 0.2))
        p.append(PL([(950, 360), (984, 360), (1038, 478), (1010, 484)], sgn, 24.6, M['blk'], 0.8, 0.2))
    return J('Grip', p)

def build_stock():                                       # sloped stock, gold celtic panel w/ gems, skeleton cut, butt pad w/ lion
    p = [mat(oloft('Stock', ostep(1060, 1262, 196, 300, 28.0, 10.0, 10.0, 26.0, 192, 304), crown=0.6, sh=0.42), M['blk'])]
    p.append(mat(bevel(cprism('sb', cp([(1080, 300), (1262, 300), (1262, 460), (1210, 440), (1130, 360), (1080, 330)], 8), 22.0, 7.0), 0.5, 1), M['blk']))
    through(p[-1], [(1180, 318), (1220, 318), (1220, 360), (1196, 360)], ch=0.6, hw=40)
    p.append(mat(bevel(cprism('bp', cp([(1256, 186), (1300, 176), (1336, 186), (1344, 470), (1300, 482), (1256, 466)], 12), 30.0, 8.0), 0.5, 1), M['blk']))
    for sgn in (1, -1):
        p.append(PL(rrect(1092, 208, 1284, 290, 10), sgn, 28.0, M['gld'], 1.0, 0.3))
        p.append(PL(rrect(1100, 216, 1276, 282, 8), sgn, 28.8, M['blk'], 0.8, 0.2))
        p += knot(1108, 1268, 249, sgn, sgn * 30.0, 9, 14)
        for (u, m) in ((1150, M['gem']), (1206, M['amy'])): p.append(gem(u, 249, sgn * 30.2, m, 10))
        p += thistle(1240, 380, sgn * 22.6, 0.8)
        p.append(PL(rrect(1300, 206, 1334, 450, 6), sgn, 30.0, M['gld'], 0.8, 0.2))
        p.append(gem(1320, 330, sgn * 31.4, M['amy'], 8))
    return J('Stock', [q for q in p if q])

TRG = [(900, 340), (914, 340), (918, 372), (906, 392), (898, 388), (906, 370)]
def build_all():
    materials()
    O = {}
    O['Barrel'] = build_barrel(); O['Frame'] = build_frame(); O['SpinCore'] = build_drum(); O['Receiver'] = build_receiver(); O['Optic'] = build_optic()
    O['Fore'] = build_fore(); O['Rail'] = build_rail(); O['Grip'] = build_grip(); O['Stock'] = build_stock()
    O['Trigger'] = mat(bevel(cprism('Trigger', cp(TRG, 1.0), 3.5, 1.0), 0.2, 1), M['gld'])
    O['RecoilBolt'] = mat(bevel(cprism('RecoilBolt', cp(rrect(880, 262, 930, 276, 6), 0.6), 36.0, 2.0), 0.2, 1), M['gld'])
    O['GlowVents'] = join('GlowVents', [g for g in GP if g])
    if any(GL): O['GlowLens'] = join('GlowLens', [g for g in GL if g])
    tri_report(O)
    par = {n: 'Receiver' for n in O if n != 'Receiver'}
    return finish(O, 'Rifle', par, {'Trigger': P3(906, 342), 'RecoilBolt': P3(905, 269), 'SpinCore': P3(680, DC)})

for _f in ('rdrum_kit.py', 'rd_fex.py'): exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), _f), encoding='utf8').read())
run(build_all, 'fex')
