# I-CANNON ("I-FIREARMS Series 1: I-Volver Pro Translucent") - smart revolver (Legendary Grade). Ref: Legendary Grade/I-Cannon ref.jpg,
# left profile crop 60,40,680,370 x2 (refs/leg/icn_grid.png); widths from the top view (refs/leg/icntop_grid.png, x1.5, drawn 1.44x the
# side scale) and the front/back views (icnfr_grid/icnbk_grid, x3). Muzzle px 25, bore y 120, 1185 px -> ~368 mm (0.31 mm/px).
# Half-widths: brushed upper slide 20 (+4.5 LED module), frosted lower shroud 18.5, top rail 9, frame 16.5, top strap 10, cylinder r 26, grip 19.
# Identity: brushed-aluminium upper with a slotted top rail, black ramp front sight, LED module (two columns of 6 cyan LEDs + a 7-segment
# digit), long slot with a dark rod, frosted milky lower shroud with a notched bottom + I-FIREARMS lettering (left) / green PCB panel (right),
# frosted frame with a polished window bezel, green circuit board seen through the frame behind the cylinder, stainless fluted cylinder,
# stainless hammer / curved trigger / knurled latch, dark top strap with a PCB strip and an adjustable rear sight, frosted guard and grip
# with a checkered oval panel.
# FX: cyan LEDs (Glow, pulse + surge), 7-segment digit = live ammo counter (GlowSegA..G, anim.js), green PCB traces (Glow2),
# see-through frost panes over the boards (OpticFrost).
import os, random
from mathutils import Matrix, Vector
GID, ASSETS, GLB = 'icn', 'assets_leg_icn', 'icn.glb'
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'leg_common.py'), encoding='utf8').read())

PX0, PY0, MMPX = 25, 120, 0.31
C0 = (-0.185, 0, -0.066)
def rel(dx, dy, dz): return (C0[0] + dx, C0[1] + dy, C0[2] + dz)
SHOTS = {'side': (rel(0.0, 1.0, 0.0), C0), 'hero': (rel(0.5, 0.62, 0.18), C0),
         'q_front_hi': (rel(0.52, 0.44, 0.36), C0), 'q_rear_hi': (rel(-0.54, 0.42, 0.38), C0),
         'q_front_low': (rel(0.52, -0.52, -0.22), C0), 'q_rear_right': (rel(-0.52, -0.55, 0.17), C0),
         'front': (rel(1.0, 0.0, 0.0), C0), 'rear': (rel(-1.0, 0.0, 0.0), C0),
         'top': (rel(0.0, 0.001, 1.0), C0), 'under': (rel(0.0, 0.001, -1.0), C0)}
GROUPS = {'upper': ['Slide', 'Rail', 'Module', 'Shroud', 'Strap', 'Decals'], 'lower': ['Frame', 'Pcb', 'Guard', 'Grip', 'Trigger', 'Hammer', 'Latch'],
          'attach': ['Cylinder']}

def materials():
    base_materials()
    shiny('icn', body='#b4b8bd', dark='#24272b', trim='#b4b8bd', seed=9400, rough=0.22)
    M['alu'] = worn('icn_alu', '#b3b7bc', '#a8acb1', metal=1.0, rough=0.25, wear='#e2e4e6', wear_rough=0.12, edge=0.6, patch=0.2, scratch=0.55, dirt=0.2, seed=9410)
    M['ss'] = worn('icn_ss', '#b6babf', '#a9adb2', metal=1.0, rough=0.24, wear='#e6e8ea', wear_rough=0.08, edge=0.5, patch=0.15, scratch=0.4, dirt=0.2, seed=9411)
    M['frost'] = worn('icn_frost', '#c3c9cd', '#b6bdc2', metal=0.0, rough=0.38, wear='#eef1f3', wear_metal=0.0, wear_rough=0.25, edge=0.5, patch=0.3, scratch=0.25, dirt=0.25, grain=0.04, seed=9412)
    M['frostd'] = worn('icn_frostd', '#b9c0c5', '#aeb5bb', metal=0.0, rough=0.5, wear='#dde2e5', wear_metal=0.0, wear_rough=0.35, edge=0.4, patch=0.2, scratch=0.1, dirt=0.3, grain=0.02, seed=9413, custom=chk_custom)
    M['pcb'] = worn('icn_pcb', '#1f7d45', '#1a6a3a', metal=0.1, rough=0.42, wear='#3e9a5d', wear_metal=0.0, wear_rough=0.4, edge=0.3, patch=0.3, scratch=0.15, dirt=0.2, seed=9414)
    M['pcbd'] = worn('icn_pcbd', '#2b3a37', '#24312e', metal=0.4, rough=0.36, wear='#6f8a82', wear_rough=0.3, edge=0.6, patch=0.2, scratch=0.25, dirt=0.3, seed=9415)
    M['blk'] = worn('icn_blk', '#0b0d0f', None, metal=0.2, rough=0.18, wear='#2a2d30', wear_metal=0.0, edge=0.1, scratch=0.1, dirt=0.0, seed=9416)
    M['seg'] = worn('icn_seg', '#33403f', None, metal=0.1, rough=0.4, wear='#46524f', wear_metal=0.0, edge=0.1, scratch=0.05, dirt=0.0, seed=9417)
    M['chip'] = worn('icn_chip', '#141618', None, metal=0.0, rough=0.5, wear='#3a3d40', wear_metal=0.0, edge=0.3, scratch=0.1, dirt=0.1, seed=9418)
    M['gold'] = worn('icn_gold', '#c9a24a', None, metal=1.0, rough=0.25, wear='#f0d890', wear_rough=0.15, edge=0.3, scratch=0.1, dirt=0.1, seed=9419)
    M['txt'] = simple('icn_txt', '#575c62', metal=0.2, rough=0.45)
    M['wht'] = simple('icn_wht', '#e8eaec', metal=0.2, rough=0.4)
    M['pane'] = simple('icn_pane', '#f2f7f8', metal=0.0, rough=0.04, transmission=1.0)
    energy('cyan', '#30f0e0', 1.4)
    energy('green', '#46ff8c', 0.7)
    M['decal'] = M['txt']

def chk_custom(nt, c):
    """fine diamond checkering (2.4 mm pitch) as bump + darker grooves -> baked into the normal/colour maps, costs no triangles"""
    u = nt.mul(nt.add(c['x'], c['z']), 1 / 2.4); v = nt.mul(nt.sub(c['x'], c['z']), 1 / 2.4)
    h = nt.math('MINIMUM', nt.math('PINGPONG', u, 0.5), nt.math('PINGPONG', v, 0.5))
    return {'bump': nt.mul(h, 1.4), 'base': nt.mixc(nt.mr(h, 0.02, 0.22), lin('#8e979e'), lin('#c4cbd0'))}

def plathe(name, prof, seg, z, y=0.0):
    t = lathe(name, prof, seg, (0, 0)); t.rotation_euler = (pi / seg, 0, 0); t.location.z = z; t.location.y = y
    bpy.context.view_layer.update(); bpy.ops.object.select_all(action='DESELECT'); t.select_set(True)
    bpy.context.view_layer.objects.active = t; bpy.ops.object.transform_apply(location=True, rotation=True); return t
def chk(pts, it=2):
    for _ in range(it):
        out = []
        for i in range(len(pts)):
            a, b = pts[i], pts[(i + 1) % len(pts)]
            out += [(0.75 * a[0] + 0.25 * b[0], 0.75 * a[1] + 0.25 * b[1]), (0.25 * a[0] + 0.75 * b[0], 0.25 * a[1] + 0.75 * b[1])]
        pts = out
    return pts
def hatch(ob, sgn, ysurf, x0, x1, y0, y1, step, w=1.0, d=0.6):
    for dirn in (1, -1):
        cs = []
        for xa in range(int(x0 - (y1 - y0)), int(x1 + (y1 - y0)), step):
            (ax, az), (bx, bz) = P(xa, y0), P(xa + dirn * (y1 - y0), y1)
            dx, dz = bx - ax, bz - az; L = (dx * dx + dz * dz) ** 0.5; nx, nz = -dz / L * w / 2, dx / L * w / 2
            q = [(ax + nx, az + nz), (bx + nx, bz + nz), (bx - nx, bz - nz), (ax - nx, az - nz)]
            cs.append(_flat_prism('c', q, 'Y', *yy(sgn, ysurf - d, ysurf + 6)))
        cut(ob, join('c', cs))
    return ob
def rrect(x0, y0, x1, y1, r, n=4):
    c = [(x1 - r, y0 + r, -pi / 2), (x1 - r, y1 - r, 0.0), (x0 + r, y1 - r, pi / 2), (x0 + r, y0 + r, pi)]
    return [(cx + r * cos(a0 + pi / 2 * i / n), cy + r * sin(a0 + pi / 2 * i / n)) for cx, cy, a0 in c for i in range(n + 1)]
def circ_px(cx, cy, r, n=16): return [(cx + r * cos(2 * pi * i / n), cy + r * sin(2 * pi * i / n)) for i in range(n)]
def ell(cx, cy, rx, ry, ang, n=28):
    ca, sa = cos(ang), sin(ang)
    return [(cx + rx * cos(t) * ca - ry * sin(t) * sa, cy + rx * cos(t) * sa + ry * sin(t) * ca) for t in (2 * pi * i / n for i in range(n))]
def sqr(x, y, s): return [(x - s / 2, y - s / 2), (x + s / 2, y - s / 2), (x + s / 2, y + s / 2), (x - s / 2, y + s / 2)]
def flat(pts_px, sgn, y0, t, m): return mat(_flat_prism('fp', PP(pts_px), 'Y', *yy(sgn, y0, y0 + t)), m)

# ---------------- PCB traces (orthogonal + 45 deg runs), generated inside a px polygon, away from 'avoid' boxes
def _inpoly(x, y, poly):
    c = False
    for i in range(len(poly)):
        (x1, y1), (x2, y2) = poly[i], poly[(i + 1) % len(poly)]
        if (y1 > y) != (y2 > y) and x < (x2 - x1) * (y - y1) / (y2 - y1) + x1: c = not c
    return c
def _inside(x, y, poly, m, avoid):
    if not all(_inpoly(x + dx, y + dy, poly) for dx, dy in ((m, 0), (-m, 0), (0, m), (0, -m))): return False
    return not any(a - m <= x <= b + m and c - m <= y <= d + m for a, c, b, d in avoid)
DIRS = [(1, 0), (1, 1), (0, 1), (-1, 1), (-1, 0), (-1, -1), (0, -1), (1, -1)]
def traces(poly, n, seed, avoid=(), step=(8, 34)):
    R = random.Random(seed); xs = [p[0] for p in poly]; ys = [p[1] for p in poly]; out = []
    for i in range(n):
        for _ in range(60):
            x, y = R.uniform(min(xs), max(xs)), R.uniform(min(ys), max(ys))
            if _inside(x, y, poly, 6, avoid): break
        else: continue
        d = R.choice((0, 2, 4, 6)); pts = [(x, y)]
        for s in range(R.randint(2, 5)):
            L = R.uniform(*step); dx, dy = DIRS[d]; k = 0.7071 if dx and dy else 1.0
            nx, ny = x + dx * L * k, y + dy * L * k
            if not _inside(nx, ny, poly, 5, avoid): break
            pts.append((nx, ny)); x, y = nx, ny
            d = (d + R.choice((1, -1, 2, -2))) % 8
        if len(pts) >= 2: out.append(pts)
    return out
def trace_side(lines, sgn, y0, t=0.4, w=3.0, pad=2.4):
    g = []
    for pts in lines:
        for a, b in zip(pts, pts[1:]): g.append(_flat_prism('t', PP(bar(a, b, w)), 'Y', *yy(sgn, y0, y0 + t)))
        for (x, y) in pts[1:-1]: g.append(_flat_prism('t', PP(sqr(x, y, w)), 'Y', *yy(sgn, y0, y0 + t)))
        for (x, y) in (pts[0], pts[-1]): g.append(_flat_prism('t', PP(circ_px(x, y, pad, 8)), 'Y', *yy(sgn, y0, y0 + t + 0.1)))
    return g
def trace_top(lines, z0, t=0.4, w=3.0, pad=2.4):
    """top-facing board: lines in (x px, y in px-units of MMPX) -> (X(u), v*MMPX)"""
    T = lambda q: [(X(u), v * MMPX) for u, v in q]; g = []
    for pts in lines:
        for a, b in zip(pts, pts[1:]): g.append(_flat_prism('t', T(bar(a, b, w)), 'Z', z0, z0 + t))
        for (x, y) in pts[1:-1]: g.append(_flat_prism('t', T(sqr(x, y, w)), 'Z', z0, z0 + t))
        for (x, y) in (pts[0], pts[-1]): g.append(_flat_prism('t', T(circ_px(x, y, pad, 8)), 'Z', z0, z0 + t + 0.1))
    return g
def chip(cx, cy, w, h, sgn, y0, pins=True):
    """black IC with gold pin rows along its long sides"""
    out = [mat(bevel(_flat_prism('ic', PP([(cx - w / 2, cy - h / 2), (cx + w / 2, cy - h / 2), (cx + w / 2, cy + h / 2), (cx - w / 2, cy + h / 2)]), 'Y', *yy(sgn, y0, y0 + 0.9)), 0.15, 1), M['chip'])]
    if pins:
        for k in range(int(w // 5)):
            x = cx - w / 2 + 3 + 5 * k
            for yp in (cy - h / 2 - 2.2, cy + h / 2 + 2.2): out.append(flat(sqr(x, yp, 2.4), sgn, y0, 0.3, M['gold']))
    return out

GLOW, GLOW2, PCB, PANE = [], [], [], []

# ---------------- brushed aluminium upper slide (barrel housing) + muzzle
SL_ST = [(X(42), Z(50), Z(198), 18.5, 7, 5.0), (X(47), Z(45), Z(200), 20.0, 10, 6.0), (X(590), Z(45), Z(200), 20.0, 10, 6.0)]
SLW = mkwall(SL_ST, 0.92, 0.55)
def build_slide():
    s = oloft('Slide', SL_ST, crown=0.92, sh=0.55)
    cut(s, cyl('bore', (0, 0), 7.4, X(140), X(0) + 1, 'X', 16))
    for sgn in (1, -1):
        pocket(s, rrect(410, 140, 612, 186, 14), 20.0, depth=1.7, sides=(sgn,), ch=1)        # stepped slot surround
    through(s, rrect(436, 149, 612, 178, 11), ch=0.8)                                       # long see-through slot
    parts = [mat(bevel(s, 0.4, 1), M['alu'])]
    parts.append(mat(bevel(plathe('boss', [(X(25), 7.4), (X(25), 12.4), (X(27), 14.0), (X(43), 14.0), (X(43), 7.4)], 24, 0.0), 0.3, 1), M['alu']))
    parts.append(mat(plathe('crown', [(X(25.5), 7.2), (X(25.5), 8.6), (X(27), 8.6), (X(27), 7.2)], 20, 0.0), M['an']))
    parts.append(mat(cyl('rifl', (0, 0), 7.5, X(140), X(60), 'X', 16), M['an']))
    # dark rod in the slot (rides along x, centred) + its front cap
    parts.append(mat(cyl('rod', (0, Z(163.5)), 2.4, X(606), X(452), 'X', 12), M['an']))
    parts.append(mat(bevel(plathe('cap', [(X(470), 0), (X(470), 3.4), (X(468), 3.9), (X(447), 3.9), (X(444), 2.8), (X(444), 0)], 14, Z(163.5)), 0.2, 1), M['gm']))
    # front ramp sight + its pin
    fs = tprism('fs', cp([(58, 46), (66, 29), (76, 25), (106, 25), (118, 46)], 1.5), 2.6, top=0.8, bot=0, ends=0.8)
    parts.append(mat(bevel(fs, 0.2, 1), M['an']))
    for sgn in (1, -1):
        parts.append(kpinw((88, 58), sgn, SLW, 1.4, M['an'], h=1.0))
        parts.append(kpinw((560, 72), sgn, SLW, 1.6, M['bare'], h=1.0))
        parts.append(kpinw((390, 112), sgn, SLW, 1.6, M['bare'], h=1.0))
    return join('Slide', parts)

def build_rail():
    r = tprism('Rail', cp([(150, 46), (157, 37), (575, 37), (582, 46)], 1), 9.0, top=1.2, bot=0, ends=0.8)
    cs = [gbox('c', X(165 + 22 * k + 8), X(165 + 22 * k), -12, 12, Z(44), Z(30)) for k in range(19)]
    cut(r, join('c', cs))
    return mat(bevel(r, 0.25, 1), M['alu'])

# ---------------- LED module: dark housing, two columns of 6 cyan LEDs, 7-segment digit (ammo counter), LEDs on its front + top
MOD = rrect(203, 80, 338, 200, 9)
SEGS = {'A': ((257, 110), (285, 110)), 'B': ((289, 114), (289, 136)), 'C': ((289, 144), (289, 166)), 'D': ((257, 170), (285, 170)),
        'E': ((253, 144), (253, 166)), 'F': ((253, 114), (253, 136)), 'G': ((257, 140), (285, 140))}
def _slant(p): return (p[0] + 0.16 * (140 - p[1]), p[1])
DCX = 271.0                                  # digit centre px: the right side mirrors the layout so it reads correctly from there
def mirr(pts, sgn): return pts if sgn > 0 else [(2 * DCX - x, y) for x, y in reversed(pts)]
def segpoly(a, b, w=6.0):
    (ax, ay), (bx, by) = a, b; dx, dy = bx - ax, by - ay; L = (dx * dx + dy * dy) ** 0.5; ux, uy = dx / L, dy / L; nx, ny = -uy * w / 2, ux * w / 2
    pts = [(ax - ux * w / 2, ay - uy * w / 2), (ax + nx, ay + ny), (bx + nx, by + ny), (bx + ux * w / 2, by + uy * w / 2), (bx - nx, by - ny), (ax - nx, ay - ny)]
    return [_slant(p) for p in pts]
SEGGLOW = {k: [] for k in SEGS}
def build_module():
    parts = []
    for sgn in (1, -1):
        m = tprism('mod', PP(MOD), 3.35, top=1.4, bot=0.6, ends=1.4, yc=sgn * 21.15)          # y 17.8 .. 24.5
        pocket(m, rrect(240, 89, 300, 194, 4), 24.5, depth=1.8, sides=(sgn,), ch=0.5)          # digit window
        parts.append(mat(bevel(m, 0.3, 1), M['pcbd']))
        parts.append(flat(rrect(240, 89, 300, 194, 4), sgn, 22.7, 0.15, M['blk']))
        for x0 in (207, 305):                                                                  # LED strips + 6 LEDs each
            parts.append(kplate(rrect(x0, 89, x0 + 28, 194, 5), sgn, 24.3, 0.6, M['pcb'], ch=0, bev=0.15))
            for k in range(6): GLOW.append(kpin((x0 + 14, 100 + 17.2 * k), sgn, 24.8, 1.6, M['cyan'], h=1.0))
        for k, (a, b) in SEGS.items():
            parts.append(flat(mirr(segpoly(a, b), sgn), sgn, 22.85, 0.2, M['seg']))           # unlit segment
            SEGGLOW[k].append(flat(mirr(segpoly(a, b, 5.6), sgn), sgn, 23.05, 0.2, M['cyan']))   # lit overlay (game toggles it)
        GLOW.append(flat(mirr(circ_px(*_slant((296, 171)), 3.2, 10), sgn), sgn, 22.85, 0.4, M['cyan']))  # decimal point
        for k in range(6):                                                                     # LEDs on the module's front face
            GLOW.append(mat(cyl('fl', (sgn * 21.75, Z(100 + 17.2 * k)), 0.85, X(203) - 0.5, X(203) + 0.4, 'X', 8), M['cyan']))
        for k in range(8):                                                                     # LED row along its top
            GLOW.append(mat(cyl('tl', (X(216 + 15 * k), sgn * 21.75), 0.85, Z(80) - 0.5, Z(80) + 0.4, 'Z', 8), M['cyan']))
    return join('Module', parts)

# ---------------- frosted lower shroud: notched bottom, small vent slot, lettering (left) / PCB panel (right)
SHR = [(44, 199), (598, 199), (598, 322), (100, 322), (88, 300), (52, 222)]
SPCB = rrect(118, 210, 575, 296, 6)
SHW = 17.5
# chamfered sections along x (a side-traced prism's 10 mm bottom chamfer got clamped to nothing); front slope (44,199)->(100,322)
SH_ST = [(X(44), Z(199), Z(207), SHW - 1.5, 1.5, 2.0), (X(52), Z(199), Z(217), SHW, 2.0, 4.0), (X(72), Z(199), Z(260), SHW, 2.0, 9.0),
         (X(100), Z(199), Z(322), SHW, 2.0, 10.0), (X(598), Z(199), Z(322), SHW, 2.0, 10.0)]
def build_shroud():
    s = oloft('Shroud', SH_ST, crown=1.0, sh=0.9)
    cut(s, join('c', [gbox('c', X(b), X(a), -30, 30, Z(334), Z(310)) for a, b in ((135, 150), (165, 180), (205, 220), (245, 260), (505, 520))]))
    pocket(s, rrect(65, 203, 118, 218, 5), SHW, depth=2.2, ch=0.5)
    pocket(s, SPCB, SHW, depth=2.2, sides=(-1,), ch=1)
    parts = [mat(bevel(s, 0.4, 1), M['frost'])]
    for sgn in (1, -1): parts.append(flat(rrect(68, 206, 115, 215, 3), sgn, SHW - 2.2, 0.5, M['an']))
    # right side: green board with glowing traces round the lettering, 3 chips
    PCB.append(kplate(_offset_px(SPCB, 3), -1, SHW - 2.2, 0.5, M['pcb'], ch=0, bev=0.15))
    av = [(170, 236, 466, 290), (488, 236, 548, 276), (128, 244, 160, 272)]
    GLOW2.extend(trace_side(traces(_offset_px(SPCB, 5), 30, 7701, av), -1, SHW - 1.7))
    PCB.extend(chip(518, 256, 54, 34, -1, SHW - 1.7)); PCB.extend(chip(144, 258, 26, 22, -1, SHW - 1.7, pins=False))
    return join('Shroud', parts)
def _offset_px(pts, d):
    """shrink a px polygon by d px (rrect-friendly: scale about the centroid per axis)"""
    xs = [p[0] for p in pts]; ys = [p[1] for p in pts]; cx, cy = (min(xs) + max(xs)) / 2, (min(ys) + max(ys)) / 2
    sx = ((max(xs) - min(xs)) / 2 - d) / ((max(xs) - min(xs)) / 2); sy = ((max(ys) - min(ys)) / 2 - d) / ((max(ys) - min(ys)) / 2)
    return [(cx + (x - cx) * sx, cy + (y - cy) * sy) for x, y in pts]

# ---------------- dark top strap with a PCB strip + adjustable rear sight
def build_strap():
    st = tprism('Strap', cp([(576, 41), (842, 41), (858, 32), (905, 32), (905, 57), (576, 57)], 2.5), 10.0, top=2.5, bot=0.5, ends=1.5)
    cut(st, gbox('c', X(832), X(598), -6.6, 6.6, Z(48), Z(20)))                               # board channel (from the top)
    parts = [mat(bevel(st, 0.3, 1), M['an'])]
    PCB.append(mat(_flat_prism('tb', [(X(830), -6.0), (X(600), -6.0), (X(600), 6.0), (X(830), 6.0)], 'Z', Z(48), Z(47)), M['pcb']))
    GLOW2.extend(trace_top(traces([(604, -15), (826, -15), (826, 15), (604, 15)], 9, 7702, step=(10, 40)), Z(47)))
    # rear sight: elevation drum + notched blade
    parts.append(mat(cyl('drum', (X(916), Z(49)), 4.6, -5.6, 5.6, 'Y', 16), M['an']))
    for sgn in (1, -1): parts.append(mat(cyl('drs', (X(916), Z(49)), 2.2, *yy(sgn, 5.6, 6.3), 'Y', 12), M['gm']))
    bl = tprism('blade', cp([(900, 42), (905, 22), (931, 20), (934, 42)], 1.5), 4.2, top=0.8, bot=0, ends=0.6)
    cut(bl, gbox('n', X(921), X(911), -1.4, 1.4, Z(28.5), Z(10)))
    parts.append(mat(bevel(bl, 0.2, 1), M['an']))
    return join('Strap', parts)

# ---------------- frosted frame: window + bezel, PCB window behind the cylinder, crane, recoil shield, hammer slot
FRAME = [(586, 50), (905, 50), (932, 64), (945, 92), (958, 126), (985, 146), (1035, 168), (1042, 250), (1018, 322), (978, 378),
         (932, 398), (905, 402), (905, 308), (586, 302)]
PCBW = [(882, 110), (938, 106), (956, 132), (982, 152), (1020, 170), (1027, 262), (1007, 300), (882, 300)]
def cprism(name, pts, hw, ch):
    """side-traced prism with a true 45 deg chamfer band all round (tprism's bevel gets clamped by short outline edges)"""
    inner = _offset(pts, ch); bm = bmesh.new(); n = len(pts)
    A1 = [bm.verts.new((x, hw - ch, z)) for x, z in pts]; A2 = [bm.verts.new((x, -(hw - ch), z)) for x, z in pts]
    B1 = [bm.verts.new((x, hw, z)) for x, z in inner]; B2 = [bm.verts.new((x, -hw, z)) for x, z in inner]
    for i in range(n):
        j = (i + 1) % n
        bm.faces.new((A1[i], A1[j], A2[j], A2[i])); bm.faces.new((A1[i], B1[i], B1[j], A1[j])); bm.faces.new((A2[i], A2[j], B2[j], B2[i]))
    bm.faces.new(B1); bm.faces.new(B2)
    return mk(name, bm)
def build_frame():
    f = cprism('Frame', cp(FRAME, 5), 16.5, 4.0)
    through(f, rrect(650, 84, 853, 253, 12), ch=1.0)
    cut(f, gbox('hs', X(1003), X(918), -5.4, 5.4, Z(160), Z(30)))
    pocket(f, PCBW, 16.5, depth=4.4, ch=1.5)
    parts = [mat(bevel(f, 0.4, 1), M['frost'])]
    for sgn in (1, -1):
        bz = kplate(rrect(644, 78, 859, 259, 15), sgn, 16.0, 2.3, M['ss'], ch=0, bev=0.3)     # polished window bezel
        cut(bz, _flat_prism('c', PP(rrect(651, 85, 852, 252, 11)), 'Y', -40, 40)); parts.append(bz)
        parts.append(kplate([(854, 88), (872, 94), (874, 248), (854, 251)], sgn, 16.0, 2.2, M['an'], ch=1, bev=0.2))   # recoil shield
        for y in (110, 150, 190, 230): parts.append(kpin((864, y), sgn, 18.2, 1.1, M['bare'], h=0.8))
        cr = kplate([(602, 258), (647, 258), (647, 289), (604, 289)], sgn, 16.0, 2.4, M['frost'], ch=2, bev=0.3)    # crane
        kgroove(cr, [(613, 261), (613, 286)], sgn, 18.4, w=1.2, d=0.8); kgroove(cr, [(636, 261), (636, 286)], sgn, 18.4, w=1.2, d=0.8)
        parts.append(cr); parts.append(kpin((624, 273), sgn, 18.4, 2.2, M['ss'], h=1.2))
        for c in ((620, 96), (620, 236), (960, 360)): parts.append(kpin(c, sgn, 16.2, 1.6, M['ss'], h=1.0))
        # board seen through the frame: green PCB, glowing traces, chips, frosted pane on top
        PCB.append(kplate(_shrink(PCBW, 2), sgn, 12.1, 0.8, M['pcb'], ch=1, bev=0.15))
        GLOW2.extend(trace_side(traces(_shrink(PCBW, 4), 16, 7710 + sgn, [(900, 165, 1000, 225), (910, 250, 950, 274), (986, 229, 1004, 247)]), sgn, 12.9))
        PCB.extend(chip(930, 262, 40, 24, sgn, 12.9)); PCB.extend(chip(995, 238, 18, 18, sgn, 12.9, pins=False))
        PANE.append(mat(_flat_prism('pn', chamfer_poly(PP(PCBW), 1.5), 'Y', *yy(sgn, 13.9, 14.9)), M['pane']))
    return join('Frame', parts)
def _shrink(pts, d): return _offset_px(pts, d)

# ---------------- stainless cylinder: 6 flutes (a flute faces the viewer), chambers with bullet noses, stop notches, seam band
CZ = 167
def build_cylinder():
    zc = Z(CZ)
    c = plathe('Cylinder', [(X(656), 0), (X(656), 22.0), (X(659.5), 26.0), (X(846), 26.0), (X(850), 23.0), (X(850), 0)], 36, zc)
    fl = []
    for k in range(6):
        a = 2 * pi * k / 6
        fl.append(plathe('fl', [(X(645), 0), (X(645), 7.5), (X(775), 7.5), (X(781), 6.0), (X(785), 3.0), (X(786), 0)], 12, zc + 30 * sin(a), 30 * cos(a)))
    cut(c, join('c', fl))
    ch = []
    for k in range(6):
        a = pi / 2 + 2 * pi * k / 6
        ch.append(cyl('ch', (14.6 * cos(a), zc + 14.6 * sin(a)), 5.0, X(700), X(650), 'X', 14))
    cut(c, join('c', ch))
    parts = [mat(bevel(c, 0.3, 1), M['ss'])]
    for k in range(6):                                                                         # bullet noses inside the chambers
        a = pi / 2 + 2 * pi * k / 6; yc_, zz = 14.6 * cos(a), zc + 14.6 * sin(a)
        parts.append(mat(plathe('bn', [(X(700), 0), (X(700), 4.9), (X(676), 4.9), (X(670), 3.4), (X(667), 0)], 12, zz, yc_), M['copper']))
    parts.append(mat(plathe('band', [(X(808), 0), (X(808), 26.25), (X(811), 26.25), (X(811), 0)], 36, zc), M['an']))
    for k in range(6):                                                                         # stop notches on the lands
        a = pi / 6 + 2 * pi * k / 6
        n = mat(bevel(gbox('stop', X(800), X(788), -2.2, 2.2, -1.6, 1.0), 0.2, 1), M['an'])
        n.rotation_euler = (a - pi / 2, 0, 0); n.location = (0, 26.0 * cos(a), zc + 26.0 * sin(a)); parts.append(n)
    parts.append(mat(cyl('axle', (0, zc), 4.0, X(870), X(640), 'X', 12), M['an']))
    parts.append(mat(bevel(plathe('ej', [(X(650), 0), (X(650), 9.0), (X(656.5), 9.0), (X(656.5), 0)], 18, zc), 0.2, 1), M['gm']))
    return join('Cylinder', parts)

# ---------------- hammer, trigger, latch
HAM = [(925, 82), (936, 74), (950, 86), (966, 100), (985, 95), (1003, 88), (1028, 83), (1045, 85), (1047, 94), (1026, 100), (1004, 108),
       (992, 122), (990, 142), (978, 154), (952, 152), (938, 132), (928, 106)]
def build_hammer():
    h = tprism('Hammer', cp(HAM, 1.5), 4.6, top=1.4, bot=0.8, ends=1.2)
    cut(h, join('c', [gbox('c', X(x + 2.4), X(x), -8, 8, Z(87) - 1.3, Z(70)) for x in range(1008, 1044, 6)]))   # spur serrations
    parts = [mat(bevel(h, 0.25, 1), M['ss'])]
    for sgn in (1, -1): parts.append(kpin((958, 142), sgn, 4.6, 2.6, M['an'], h=0.8))
    return join('Hammer', parts)
TRG = [(792, 305), (853, 305), (849, 326), (838, 354), (823, 382), (806, 402), (786, 415), (768, 421), (772, 412), (788, 398), (799, 375), (804, 345), (799, 322)]
LATCH = [(905, 175), (935, 168), (965, 170), (990, 180), (998, 198), (990, 215), (965, 222), (935, 220), (908, 212), (900, 195)]
def build_latch():
    parts = []
    for sgn in (1, -1):
        l = kplate(LATCH, sgn, 14.9, 3.8, M['ss'], ch=2, bev=0.5)
        for x in range(952, 996, 5): kgroove(l, [(x, 172), (x, 222)], sgn, 18.7, w=1.1, d=0.6)
        parts.append(l)
        parts.append(kpin((927, 194), sgn, 18.7, 3.0, M['ss'], h=1.4))
        parts.append(flat(bar((921, 194), (933, 194), 1.6), sgn, 19.9, 0.3, M['an']))
    return join('Latch', parts)

# ---------------- frosted guard + grip with a checkered oval panel
GO = chk([(690, 300), (688, 385), (702, 422), (738, 447), (795, 452), (852, 447), (887, 425), (903, 390), (905, 330), (905, 300)], 1)
GI = chk([(708, 312), (706, 382), (720, 414), (752, 434), (795, 440), (845, 435), (874, 413), (886, 383), (888, 330), (884, 312)], 1)
def build_guard():
    g = tprism('Guard', PP(GO), 5.0, top=2.0, bot=2.0, ends=2.0)
    through(g, GI, ch=0.3)
    return mat(bevel(g, 0.4, 1), M['frost'])
GFRONT = [(1040, 176), (1040, 186), (1041, 200), (1042, 250), (1018, 322), (978, 378), (930, 400), (948, 412), (972, 428), (986, 445), (990, 465),
          (997, 490), (1002, 505), (1008, 530), (1004, 555), (1010, 575), (1024, 598), (1038, 622), (1046, 640), (1058, 649)]
GREAR = [(1044, 176), (1066, 186), (1100, 200), (1118, 290), (1145, 350), (1175, 415), (1200, 475), (1212, 540), (1212, 600), (1206, 632), (1196, 644), (1186, 649)]
GHW = [(176, 7.0), (186, 12.0), (200, 15.5), (260, 16.5), (320, 17.5), (400, 18.5), (470, 19.5), (540, 19.5), (600, 19.0), (636, 18.8), (645, 16.5), (649, 13.5)]
GROWS = [176, 182, 188, 200, 225, 250, 285, 322, 350, 378, 400, 412, 428, 445, 465, 478, 490, 505, 518, 530, 543, 555, 565, 575, 587, 598, 610, 622, 632, 640, 645, 649]
def _fx(poly, y):
    q = sorted(poly, key=lambda p: p[1])
    return _interp([(b, a) for a, b in q], y)
def gstation(y):
    xf, xr = X(_fx(GFRONT, y)), X(_fx(GREAR, y)); hw = _interp(GHW, y); w = xf - xr
    c = min(10.0, 0.3 * w, 0.75 * hw)
    return (Z(y), xf, xr, hw, c, c)
def zloft(name, st):
    """horizontal-section loft (grips): st = [(z, xf, xr, hw, cf, cr)] top -> bottom, octagon sections (45 deg chamfers front/rear), flat caps"""
    bm = bmesh.new(); rings = []
    for (z, xf, xr, hw, cf, cr) in st:
        sec = [(xf, -(hw - cf)), (xf, hw - cf), (xf - cf, hw), (xr + cr, hw), (xr, hw - cr), (xr, -(hw - cr)), (xr + cr, -hw), (xf - cf, -hw)]
        rings.append([bm.verts.new((x, y, z)) for x, y in sec])
    for a, b in zip(rings, rings[1:]):
        for i in range(8):
            j = (i + 1) % 8; bm.faces.new((a[i], a[j], b[j], b[i]))
    bm.faces.new(rings[0]); bm.faces.new(list(reversed(rings[-1])))
    return mk(name, bm)
def GW(x, z):
    """grip side surface |y| at (x, z) mm, incl. the front/rear chamfers"""
    y = PY0 - z / MMPX; zz, xf, xr, hw, cf, cr = gstation(min(max(y, 176), 649))
    if x > xf - cf: return hw - (x - (xf - cf))
    if x < xr + cr: return hw - ((xr + cr) - x)
    return hw
OVAL = ell(1102, 492, 72, 132, -0.24, 28)
def build_grip():
    g = zloft('Grip', [gstation(y) for y in GROWS])
    parts = [mat(g, M['frost'])]
    for sgn in (1, -1):
        parts.append(kpw(OVAL, sgn, GW, 2.4, M['frostd'], sink=0.6, ch=0, bev=0.6))
    return join('Grip', parts)

def build_all():
    materials()
    O = {}
    O['Slide'] = build_slide(); O['Rail'] = build_rail(); O['Module'] = build_module(); O['Shroud'] = build_shroud(); O['Strap'] = build_strap(); log('front')
    O['Frame'] = build_frame(); O['Cylinder'] = build_cylinder(); O['Hammer'] = build_hammer(); O['Latch'] = build_latch()
    O['Guard'] = build_guard(); O['Grip'] = build_grip()
    O['Trigger'] = mat(bevel(tprism('Trigger', cp(TRG, 1.5), 3.2, top=0.8, bot=0.8, ends=1.2), 0.3, 1), M['ss'])
    O['Pcb'] = join('Pcb', PCB)
    O['GlowLed'] = join('GlowLed', GLOW)
    O['Glow2Pcb'] = join('Glow2Pcb', GLOW2)
    for k, objs in SEGGLOW.items(): O['GlowSeg' + k] = join('GlowSeg' + k, objs)
    O['OpticFrost'] = join('OpticFrost', PANE)
    d = [textw('I-FIREARMS Series 1:', 77.5, 280, Z(251), 1, lambda x, z: SHW), textw('I-Volver Pro Translucent', 88.0, 297, Z(277), 1, lambda x, z: SHW),
         textw('I-FIREARMS Series 1:', 72.0, 318, Z(250), -1, lambda x, z: SHW - 1.7), textw('I-Volver Pro Translucent', 84.0, 318, Z(276), -1, lambda x, z: SHW - 1.7)]
    for o in d[:2]: mat(o, M['txt'])
    for o in d[2:]: mat(o, M['wht'])
    O['Decals'] = join('Decals', d)
    for k in 'DEFG': O['GlowSeg' + k].hide_render = True                                     # renders show "7." like the ref; game drives the digit
    for n, o in O.items():
        if not n.startswith('Glow'): log('TRIANGLES_' + n, sum(len(p.vertices) - 2 for p in o.data.polygons))
    par = dict(Rail='Slide', Module='Slide', Decals='Shroud', Slide='Frame', Shroud='Frame', Strap='Frame', Guard='Frame', Grip='Frame', Pcb='Frame',
               Latch='Frame', GlowLed='Frame', Glow2Pcb='Frame', OpticFrost='Frame')
    for k in SEGS: par['GlowSeg' + k] = 'Frame'
    return finish(O, 'ICannon', par, {'Trigger': P3(820, 308), 'Hammer': P3(958, 142), 'Cylinder': Vector((X(753), 0.0, Z(CZ)))})

run(build_all, 'icn')
