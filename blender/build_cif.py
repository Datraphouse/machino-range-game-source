# COMES IN THE FAMILY ("Dark Lineage") - Mythic gothic hand cannon.
# Refs: "Comes In The Family ref.jpg" (sheet: left/right profile, top, rear) + "Comes In The Family.jpg" (3/4).
# Traced on refs/myth/cif_grid.png (sheet crop 70,55-900,460 at 1.6x). Grid px -> 0.3 mm; 392 mm long.
# Signature features: dark engraved steel barrel block with slanted filigree panel + 2 vent-hole rows + rune line,
# bone/thorn under-barrel shroud with skull, bat-web emblem and red glow pockets, fluted cylinder with red glow windows,
# crown-spiked front + rear sights, long hammer spur, round trigger guard, bone-carved blood-wood grip, red glowing cracks.
# WIDTH (user rule): barrel block 48-50 mm, frame 54 mm, cylinder 52 mm, under-shroud 42 mm, grip 44 mm.
# Moving parts: SpinCyl (cylinder indexes/spins on fire), RecoilHammer, Trigger, Mag (ejector star, reload).
import os, math, random
import bpy
from mathutils import Vector, Matrix
GID, ASSETS, GLB = 'cif', 'assets_leg_cif', 'cif.glb'
_d = os.path.dirname(os.path.abspath(__file__))
exec(open(os.path.join(_d, 'leg_common.py'), encoding='utf8').read())
PX0, PY0, MMPX = 5, 140, 0.3
C0 = (-0.19, 0, -0.06)
def rel(dx, dy, dz): return (C0[0] + dx * 0.9, C0[1] + dy * 0.9, C0[2] + dz * 0.9)
SHOTS = {'side': (rel(0.0, 2.0, 0.0), C0), 'hero': (rel(1.1, 1.3, 0.45), C0),
         'q_front_hi': (rel(1.1, 0.9, 0.7), C0), 'q_rear_hi': (rel(-1.1, 0.9, 0.7), C0),
         'q_front_low': (rel(1.1, -1.0, -0.38), C0), 'q_rear_right': (rel(-1.1, -1.1, 0.38), C0),
         'front': (rel(2.0, 0.0, 0.0), C0), 'rear': (rel(-2.0, 0.0, 0.0), C0),
         'top': (rel(0.0, 0.001, 2.0), C0), 'under': (rel(0.0, 0.001, -2.0), C0)}
GROUPS = {'upper': ['Barrels', 'Frame', 'RecoilHammer', 'Optic', 'GlowVeins'], 'lower': ['SpinCyl', 'Mag', 'Trigger', 'Crane'], 'attach': ['Grip']}
exec(open(os.path.join(_d, 'fcb_helpers.txt'), encoding='utf8').read())
_src = open(os.path.join(_d, 'form3d.py'), encoding='utf8').read()
_i = _src.index('def tube_path'); _j = _src.index('def gear_badge')
exec(_src[_i:_j].replace('for k in range(8):', 'for k in range(2):').replace('t = k / 8', 't = k / 2'))
CYV, CYR = 208, 26.0            # cylinder axis (grid V) and radius (mm)
random.seed(4401)

def materials():
    base_materials()
    M['gm'] = wornH('cif_gm', '#34343a', '#26262b', metal=1.0, rough=0.34, wear='#9a9aa2', edge=0.55, scratch=0.45, dirt=0.3, seed=44101)
    M['gm2'] = wornH('cif_gm2', '#45454c', '#303036', metal=1.0, rough=0.28, wear='#b4b4bc', edge=0.5, scratch=0.4, dirt=0.25, seed=44102)
    M['st'] = wornH('cif_st', '#8e9096', '#6e7076', metal=1.0, rough=0.26, wear='#d8dae0', edge=0.4, scratch=0.35, dirt=0.2, seed=44103)
    M['dk'] = wornH('cif_dk', '#141416', '#0e0e10', metal=0.8, rough=0.45, wear='#3a3a40', edge=0.2, dirt=0.2, seed=44104)
    M['bone'] = wornH('cif_bone', '#d8c9a2', '#bca882', metal=0.0, rough=0.5, wear='#f2e8cc', edge=0.2, dirt=0.45, seed=44105)
    M['blood'] = wornH('cif_blood', '#4a1c1a', '#361210', metal=0.0, rough=0.45, wear='#7a3430', edge=0.35, dirt=0.3, seed=44106)
    M['crim'] = wornH('cif_crim', '#5a0c10', '#40080c', metal=0.6, rough=0.3, wear='#a02028', edge=0.3, seed=44107)
    energy('gred', '#ff1a1a', 3.6); energy('gred2', '#ff3a22', 2.2)

def J(name, parts):
    if os.environ.get("CIF_TRI"):
        L = sorted(((sum(len(f.vertices) - 2 for f in o.data.polygons), o.name) for o in parts if o is not None), reverse=True); print("TRI", name, sum(a for a, _ in L), L[:8], "wires>", sum(a for a, n in L if n.startswith("w")))
    return join(name, [o for o in parts if o is not None])
def PL(pts, sgn, d, m, t=1.2, ch=0.5): return mat(bevel(cprism('pl', cp(pts, 2), t, ch, sgn * d), 0.15, 1), m)
def wire(pts, y, m, r=0.5, n=5): return mat(tube_path('w', [Vector((X(x), y, Z(py))) for x, py in pts], r, m, n), m)
def scr(x, y, sgn, a, b, r=1.8, m=None, n=10): return mat(bevel(cyl('sc', P(x, y), r, *yy(sgn, a, b), 'Y', n), 0.25, 1), m or M['st'])
def ngon(cx, cy, r, n=10): return [(cx + r * math.cos(2 * math.pi * k / n), cy + r * math.sin(2 * math.pi * k / n)) for k in range(n)]
def arc(cx, cy, r, a0, a1, n=14): return [(cx + r * math.cos(math.radians(a0 + (a1 - a0) * i / n)), cy - r * math.sin(math.radians(a0 + (a1 - a0) * i / n))) for i in range(n + 1)]
def lancet(cx, by, w, h, n=8):
    """gothic pointed arch outline (two arcs meeting at the apex)"""
    L = [(cx - w / 2 + w * (1 - math.cos(t * math.pi / 2)) * 0.5, by - h * math.sin(t * math.pi / 2)) for t in [k / n for k in range(n + 1)]]
    Rr = [(cx + w / 2 - w * (1 - math.cos(t * math.pi / 2)) * 0.5, by - h * math.sin(t * math.pi / 2)) for t in [k / n for k in range(n + 1)]]
    return L + Rr[::-1]
def rosette(cx, cy, r, sgn, d, m, rr=0.45):
    o = [wire(arc(cx, cy, r, 0, 360, 18), sgn * d, m, rr), wire(arc(cx, cy, r * 0.35, 0, 360, 10), sgn * d, m, rr)]
    for k in range(8):
        a = k * math.pi / 4; o.append(wire([(cx + r * 0.35 * math.cos(a), cy + r * 0.35 * math.sin(a)), (cx + r * math.cos(a), cy + r * math.sin(a))], sgn * d, m, rr * 0.8))
    return o
def spl(pts, n=6, closed=True):
    """Catmull-Rom through the traced points -> smooth curved outline"""
    P_ = pts + pts[:3] if closed else [pts[0]] + pts + [pts[-1]]
    out = []
    for i in range(len(pts) if closed else len(pts) - 1):
        p0, p1, p2, p3 = P_[i], P_[i + 1], P_[i + 2], P_[i + 3]
        for k in range(n):
            t = k / n; t2, t3 = t * t, t * t * t
            out.append(tuple(0.5 * (2 * p1[j] + (-p0[j] + p2[j]) * t + (2 * p0[j] - 5 * p1[j] + 4 * p2[j] - p3[j]) * t2 + (-p0[j] + 3 * p1[j] - 3 * p2[j] + p3[j]) * t3) for j in (0, 1)))
    return out
def cusps(a, b, n, dep, sgn, d, m, r=0.4):
    """gothic cusping: chain of n concave arcs from a to b, bulging by dep px (sign = side), points between"""
    pts = []
    for i in range(n):
        for k in range(5):
            t = (i + k / 4) / n; s_ = math.sin(math.pi * k / 4)
            dx, dy = b[0] - a[0], b[1] - a[1]; L = math.hypot(dx, dy)
            pts.append((a[0] + dx * t - dy / L * dep * s_, a[1] + dy * t + dx / L * dep * s_))
    return [wire(pts, sgn * d, m, r, 4)]
def quatrefoil(cx, cy, r, sgn, d, m, rr=0.4):
    o = [wire(arc(cx + r * math.cos(a), cy + r * math.sin(a), r, 0, 360, 8), sgn * d, m, rr, 4) for a in (0, math.pi / 2, math.pi, 1.5 * math.pi)]
    return o + [wire([(cx, cy - 2 * r), (cx + 2 * r, cy), (cx, cy + 2 * r), (cx - 2 * r, cy), (cx, cy - 2 * r)], sgn * d, m, rr * 0.8, 4)]
def vesica(cx, cy, w, h, sgn, d, m, rr=0.4):
    """pointed leaf / almond (two arcs)"""
    L = [(cx - w / 2 * math.sin(math.pi * k / 10), cy - h / 2 + h * k / 10) for k in range(11)][::2]
    Rr = [(cx + w / 2 * math.sin(math.pi * k / 10), cy + h / 2 - h * k / 10) for k in range(11)][::2]
    return [wire(L + Rr, sgn * d, m, rr, 4)]
def vine(x0, x1, y, amp, sgn, d, m, per=60, r=0.55, ph=0.0):
    """thorny vine: sine tube + small thorn triangles"""
    pts = [(x0 + (x1 - x0) * k / 40, y + amp * math.sin((x0 + (x1 - x0) * k / 40) / per * 2 * math.pi + ph)) for k in range(41)]; pw = pts[::2]
    o = [wire(pw, sgn * d, m, r, 5)]
    for k in range(3, 40, 4):
        x, yv = pts[k]; up = 1 if k % 8 == 3 else -1
        o.append(PL([(x - 3, yv), (x + 3, yv), (x + 1, yv - up * 9)], sgn, d - 0.3, m, 0.7, 0.15))
    return o
GLOW = []
def crack(x0, y0, sgn, d, n=6, step=14):
    """red glowing crack: jagged emissive tube on the steel (collected into the GlowVeins part)"""
    pts = [(x0, y0)]
    for _ in range(n): pts.append((pts[-1][0] + random.uniform(4, step), pts[-1][1] + random.uniform(-step * 0.8, step * 0.8)))
    GLOW.append(wire(pts, sgn * d, M['gred'], 0.35, 4)); return None
def text_plate(txt, ux, vy, size_px, sgn, d, m, ext=0.25):
    cu = bpy.data.curves.new('tx', 'FONT'); cu.body = txt; cu.size = size_px * MMPX; cu.extrude = ext; cu.align_x = 'CENTER'; cu.align_y = 'CENTER'
    ob = bpy.data.objects.new('tx', cu); bpy.context.scene.collection.objects.link(ob)
    ob.rotation_euler = (math.pi / 2, 0, math.pi if sgn > 0 else 0); ob.location = (X(ux), sgn * d, Z(vy))
    dg = bpy.context.evaluated_depsgraph_get(); me = bpy.data.meshes.new_from_object(ob.evaluated_get(dg)); me.transform(ob.matrix_world)
    bpy.data.objects.remove(ob); bpy.data.curves.remove(cu)
    o = bpy.data.objects.new('tx', me); bpy.context.scene.collection.objects.link(o)
    return mat(o, m)

# ------------------------------------------------------------------ upper barrel block + bone/thorn under-shroud
def build_barrels():
    p = []
    st = (ostep(5, 30, 84, 198, 15.0, 9, 7, 17.0, 80, 202) + ostep(30, 90, 80, 202, 17.0, 12, 8, 23.0, 76, 205) + ostep(90, 420, 76, 205, 24.0, 15, 9, 24.5, 76, 205)
          + ostep(420, 800, 76, 205, 24.5, 15, 9, 25.0, 76, 205))
    b = oloft('Barrels', st, crown=0.8, sh=0.5)
    for row, yv in ((0, 150), (1, 178)):                                    # two rows of vent holes (8 + 3)
        for k in range(8): through(b, ngon(492 + k * 31, yv, 7.5, 10), ch=0.6, hw=60)
        for k in range(3): through(b, ngon(728 + k * 25, yv, 7.0, 10), ch=0.6, hw=60)
    p.append(mat(b, M['gm']))
    p.append(mat(gbox('core', X(790), X(480), -19.0, 19.0, Z(196), Z(130)), M['dk']))                                # dark bore core behind the vents
    p.append(mat(bevel(plathe('mz', [(X(4), 7.0), (X(4), 12.5), (X(7), 13.5), (X(30), 13.5), (X(30), 7.0)], 24, Z(140)), 0.4, 1), M['gm2']))   # muzzle ring
    p.append(mat(plathe('bo', [(X(3), 0), (X(3), 7.2), (X(40), 7.2), (X(40), 0)], 20, Z(140)), M['dk']))
    p.append(mat(bevel(gbox('rib', X(800), X(30), -6, 6, Z(80), Z(68)), 0.6, 1), M['gm2']))                              # top rib
    for sgn in (1, -1):
        d = 24.5
        p.append(PL([(44, 100), (82, 100), (82, 186), (44, 186)], sgn, 21.0, M['gm2'], 1.4, 0.5))                         # muzzle end plate
        p.append(wire([(48, 104), (78, 104), (78, 182), (48, 182), (48, 104)], sgn * 22.4, M['st'], 0.45))
        p.append(wire(arc(63, 143, 12, 0, 360, 18), sgn * 22.4, M['st'], 0.45))
        # slanted filigree panel (front half) - recessed field with raised frame
        pan = [(90, 98), (300, 98), (440, 192), (90, 192)]
        p.append(PL(pan, sgn, d, M['gm2'], 1.2, 0.5))
        p.append(PL([(98, 108), (296, 108), (418, 184), (98, 184)], sgn, d + 1.0, M['dk'], 0.6, 0.2))
        p.append(wire(pan + [pan[0]], sgn * (d + 1.4), M['st'], 0.6))
        for k in range(4): p.append(wire(lancet(122 + k * 52, 180, 34, 58), sgn * (d + 1.7), M['st'], 0.5))   # gothic lancet arches
        p += vine(100, 290, 118, 6, sgn, d + 1.9, M['st'], 55)
        p += vine(100, 290, 118, 6, sgn, d + 1.9, M['st'], 55, 0.45, math.pi)                                      # second vine, crossing
        p += cusps((104, 128), (290, 128), 6, 7, sgn, d + 1.7, M['st'])                                               # cusped arcade under the vines
        p += cusps((300, 116), (404, 180), 4, -6, sgn, d + 1.7, M['st'])                                              # cusping along the slant
        p += cusps((104, 132), (104, 178), 2, -6, sgn, d + 1.7, M['st'])
        for k in range(4): p += quatrefoil(148 + k * 52, 150, 3.2, sgn, d + 1.7, M['st'], 0.35)                     # tracery between the arches
        p.append(wire([(300, 100), (470, 100), (480, 108), (790, 108)], sgn * (d + 0.5), M['st'], 0.5))              # strap line
        p.append(text_plate('BLOOD OF MY BLOOD', 640, 118, 9, sgn, d - 0.2, M['dk'], 0.6))                            # rune line
        p.append(wire(rrect(472, 132, 798, 194, 4) + [(476, 132)], sgn * (d + 0.4), M['st'], 0.5))                       # vent frame
        p.append(PL([(860, 92), (905, 92), (905, 100), (860, 100)], sgn, d, M['st'], 0.8, 0.3))
        for (x, y) in ((88, 196), (452, 182), (472, 112)): p.append(scr(x, y, sgn, d - 1, d + 1.6, 1.6))
        for (x0, y0) in ((150, 160), (330, 175), (430, 150), (700, 200), (240, 196)): p.append(crack(x0, y0, sgn, d + 0.9))
    # ---- under-shroud: dark steel case, bone core, thorn crown edge, skull, bat-web emblem, red glow pockets
    us = cprism('us', cp([(40, 218), (600, 218), (700, 262), (700, 300), (612, 332), (40, 332)], 6), 19.0, 9.0)
    p.append(mat(bevel(us, 0.5, 1), M['gm']))
    p.append(mat(bevel(plathe('uc', [(X(36), 0), (X(36), 15), (X(40), 16.5), (X(70), 16.5), (X(70), 0)], 20, Z(275)), 0.5, 1), M['gm2']))   # front cap
    p.append(mat(bevel(cyl('ucd', P(38, 275), 4.5, -1.0, 1.0, 'Y', 12), 0.2, 1), M['gred']))
    for sgn in (1, -1):
        p.append(PL([(80, 244), (580, 244), (600, 262), (600, 318), (80, 318)], sgn, 19.0, M['bone'], 1.6, 0.6))         # bone core
        for x0, x1 in ((120, 260), (300, 420), (440, 560)): p.append(PL([(x0, 238), (x1, 238), (x1, 252), (x0, 252)], sgn, 20.9, M['gred'], 0.5, 0.15))   # glow pockets
        crown = [(78, 236)]
        for k in range(12): xa = 90 + k * 42; crown += [(xa, 236), (xa + 10, 262 if k % 2 else 256), (xa + 21, 240), (xa + 32, 258 if k % 2 else 266), (xa + 42, 236)]
        crown += [(600, 236), (600, 230), (78, 230)]
        p.append(PL(crown, sgn, 20.2, M['gm2'], 1.0, 0.35))                                                                  # thorn crown band
        p += vine(90, 580, 300, 7, sgn, 20.8, M['gm2'], 70, 0.7)
        p += vine(130, 580, 296, 9, sgn, 20.8, M['gm2'], 70, 0.6, math.pi)                                           # second thorn vine, crossing
        for x0, x1 in ((130, 320), (460, 590)): p += cusps((x0, 312), (x1, 312), 5, 6, sgn, 20.8, M['gm2'], 0.45)
        p.append(PL([(80, 318), (600, 318), (600, 328), (80, 328)], sgn, 19.6, M['gm2'], 0.9, 0.3))
        web = [(330, 236), (390, 236), (452, 236), (430, 262), (420, 300), (392, 322), (364, 300), (352, 262)]
        p.append(PL(web, sgn, 20.6, M['gm2'], 1.4, 0.5))                                                                      # bat-web emblem
        for a in range(0, 181, 30): p.append(wire([(391, 240), (391 + 40 * math.cos(math.radians(a)), 240 + 60 * math.sin(math.radians(a)) * 0.8)], sgn * 22.1, M['st'], 0.4))
        for r_ in (18, 34, 50): p.append(wire(arc(391, 240, r_, 200, 340, 10), sgn * 22.1, M['st'], 0.4))
        p.append(PL([(140, 326), (154, 326), (147, 346)], sgn, 18.0, M['gm2'], 1.2, 0.4)); p.append(PL([(588, 326), (602, 326), (595, 346)], sgn, 18.0, M['gm2'], 1.2, 0.4))
        # skull: domed cranium + eye sockets + jaw
        p.append(mat(bevel(cyl('sk', P(102, 266), 13.0, *yy(sgn, 19.0, 23.6), 'Y', 18), 1.8, 2), M['bone']))
        for ex in (95, 109): p.append(mat(cyl('ske', P(ex, 266), 3.6, *yy(sgn, 23.0, 24.0), 'Y', 10), M['dk']))
        p.append(PL([(100, 274), (104, 274), (102, 279)], sgn, 23.4, M['dk'], 0.5, 0.1))
        p.append(PL(rrect(92, 280, 112, 292, 2), sgn, 21.6, M['bone'], 1.0, 0.3))
        for tx in (96, 100, 104, 108): p.append(PL(rrect(tx - 0.6, 281, tx + 0.6, 291, 0.2), sgn, 22.4, M['dk'], 0.3, 0.05))
        p.append(scr(620, 300, sgn, 17.0, 19.4, 1.6))
    return J('Barrels', p)

# ------------------------------------------------------------------ frame: top strap over cylinder, recoil shield, lower frame, trigger guard
def build_frame():
    p = []
    st = ostep(780, 1048, 74, 120, 25.0, 10, 3, 23.0, 74, 122)
    s = oloft('strap', st, crown=0.8, sh=0.5); p.append(mat(s, M['gm']))
    fr = cprism('Frame', cp([(700, 205), (790, 118), (1045, 118), (1062, 150), (1062, 255), (1045, 325), (1010, 352), (900, 345), (720, 334), (700, 300)], 5), 27.0, 10.0)
    through(fr, rrect(797, 120, 983, 298, 6), ch=1.0, hw=60)
    p.append(mat(bevel(fr, 0.4, 1), M['gm']))
    p.append(mat(tube_path('tg', [Vector((X(x), 0, Z(py))) for x, py in ((842, 336), (834, 372), (848, 432), (898, 466), (962, 470), (1012, 450), (1036, 402), (1032, 348))], 4.2, M['gm2'], 10), M['gm2']))
    for sgn in (1, -1):
        p.append(PL([(708, 210), (790, 210), (790, 326), (722, 326), (708, 300)], sgn, 27.4, M['gm2'], 1.0, 0.4))       # crane-side scroll plate
        p += rosette(748, 262, 20, sgn, 28.6, M['st'])
        p.append(PL([(800, 304), (990, 304), (1000, 338), (810, 336)], sgn, 27.4, M['gm2'], 1.0, 0.4))                   # under-cylinder plate
        p += vine(812, 990, 320, 4, sgn, 28.6, M['st'], 45, 0.45)
        p.append(PL([(990, 128), (1056, 128), (1056, 250), (1040, 300), (990, 300)], sgn, 27.4, M['gm2'], 1.0, 0.4))     # recoil shield plate
        p.append(wire(arc(1022, 200, 18, 0, 360, 18), sgn * 28.6, M['st'], 0.5))
        p.append(PL([(800, 82), (1040, 82), (1040, 112), (800, 112)], sgn, 25.4, M['gm2'], 0.9, 0.3))                     # strap side band
        for k in range(6): p.append(wire(arc(822 + k * 38, 98, 9, 0, 360, 10), sgn * 26.5, M['st'], 0.4))
        for k in range(5): p += vesica(841 + k * 38, 98, 6, 14, sgn, 26.5, M['st'], 0.3)                             # leaves between the rings
        p += cusps((996, 136), (996, 292), 6, 6, sgn, 28.6, M['st'], 0.4)                                            # cusped foil chain, recoil shield
        p += cusps((716, 222), (782, 222), 3, 6, sgn, 28.6, M['st'], 0.4)
        p += quatrefoil(1022, 260, 4.0, sgn, 28.6, M['st'], 0.35)
        for (x, y) in ((705, 262), (850, 334), (1020, 282), (1048, 140), (980, 330)): p.append(scr(x, y, sgn, 26.0, 29.4, 2.0))
        for (x0, y0) in ((720, 300), (1000, 150), (880, 318)): p.append(crack(x0, y0, sgn, 28.0, 5, 12))
    return J('Frame', p)

def build_crane():
    p = [mat(bevel(cprism('Crane', cp([(708, 214), (786, 214), (792, 236), (792, 300), (708, 300)], 4), 20.0, 5.0), 0.4, 1), M['gm2'])]
    for sgn in (1, -1): p.append(PL(rrect(724, 240, 774, 276, 3), sgn, 20.4, M['st'], 0.8, 0.3))
    return J('Crane', p)

# ------------------------------------------------------------------ fluted cylinder with red glow windows (spins on fire)
def rotX(o, a, zc):
    o.data.transform(Matrix.Translation((0, 0, zc)) @ Matrix.Rotation(a, 4, 'X') @ Matrix.Translation((0, 0, -zc))); return o
def build_cyl():
    zc = Z(CYV); x0, x1 = 800, 980; R = CYR
    p = [mat(bevel(plathe('SpinCyl', [(X(x0), 5.0), (X(x0), R - 2.0), (X(x0 + 6), R), (X(x1 - 6), R), (X(x1), R - 2.0), (X(x1), 5.0)], 36, zc), 0.4, 1), M['gm'])]
    for k in range(6):
        a = k * math.pi / 3 + math.pi / 6
        w = gbox('win', X(x1 - 40), X(x0 + 40), -4.5, 4.5, zc + R - 1.6, zc + R + 0.2); p.append(mat(rotX(w, a, zc), M['gred']))           # glow window
        for dy in (-6.0, 6.0):
            f = gbox('fr', X(x1 - 36), X(x0 + 36), dy - 1.5, dy + 1.5, zc + R - 0.6, zc + R + 1.6); p.append(mat(rotX(f, a, zc), M['gm2']))   # window bars
        xb = gbox('xb', X(x1 - 44), X(x0 + 44), -0.5, 0.5, zc + R + 0.1, zc + R + 0.8)
        for xe in (x0 + 37, x1 - 37):
            e = gbox('fe', X(xe + 3), X(xe - 3), -7.5, 7.5, zc + R - 0.6, zc + R + 1.6); p.append(mat(rotX(e, a, zc), M['gm2']))
        for s_ in (-1, 1):
            q = xb.copy(); q.data = xb.data.copy(); bpy.context.scene.collection.objects.link(q)
            q.data.transform(Matrix.Translation((X((x0 + x1) / 2), 0, zc + R)) @ Matrix.Rotation(s_ * 0.38, 4, 'Z') @ Matrix.Translation((-X((x0 + x1) / 2), 0, -(zc + R))))
            p.append(mat(rotX(q, a, zc), M['dk']))
        bpy.data.objects.remove(xb)
        ch = plathe('chm', [(X(x0 - 0.5), 0), (X(x0 - 0.5), 4.6), (X(x0 + 14), 4.6), (X(x0 + 14), 0)], 12, 0)              # chamber mouth
        ch.data.transform(Matrix.Translation((0, 16.5 * math.cos(a), zc + 16.5 * math.sin(a)))); p.append(mat(ch, M['dk']))
    for x in (x0 + 3, x1 - 3):
        p.append(mat(bevel(plathe('rim', [(X(x + 2.5), R - 3.0), (X(x + 2.5), R + 1.0), (X(x - 2.5), R + 1.0), (X(x - 2.5), R - 3.0)], 36, zc), 0.3, 1), M['st']))
    return J('SpinCyl', p)

def build_mag():
    p = [mat(bevel(plathe('Mag', [(X(796), 0), (X(796), 9.0), (X(790), 9.0), (X(790), 0)], 6, Z(CYV)), 0.4, 1), M['st'])]
    p.append(mat(plathe('ax', [(X(990), 0), (X(990), 4.5), (X(786), 4.5), (X(786), 0)], 12, Z(CYV)), M['st']))
    return J('Mag', p)

# ------------------------------------------------------------------ hammer, sights, trigger
def build_hammer():
    p = [mat(bevel(cprism('RecoilHammer', cp([(1050, 140), (1062, 104), (1100, 94), (1150, 98), (1178, 106), (1176, 124), (1130, 122), (1096, 130), (1076, 165), (1056, 168)], 2), 6.0, 2.0), 0.3, 1), M['gm2'])]
    for k in range(6): p.append(mat(bevel(cprism('hk', cp(rrect(1120 + k * 9, 97, 1124 + k * 9, 106, 0.5), 0.2), 6.2, 0.3), 0.1, 1), M['dk']))
    return J('RecoilHammer', p)

def build_optic():
    p = []
    fs = [(18, 76), (24, 44), (34, 60), (44, 50), (52, 64), (66, 58), (72, 76)]                                   # front crown sight (spikes)
    p.append(mat(bevel(cprism('Optic', cp(fs, 0.6), 5.0, 1.0), 0.2, 1), M['gm2']))
    rs = [(820, 76), (840, 48), (880, 44), (980, 44), (1000, 30), (1006, 46), (1016, 14), (1026, 46), (1034, 26), (1040, 54), (1046, 76)]
    r = cprism('rs', cp(rs, 0.8), 13.0, 2.0)
    p.append(mat(bevel(r, 0.3, 1), M['gm2']))
    for sgn in (1, -1):
        p.append(PL([(850, 52), (990, 52), (990, 72), (850, 72)], sgn, 13.3, M['dk'], 0.6, 0.2))
        for k in range(6): p.append(wire(arc(862 + k * 23, 62, 6, 0, 360, 10), sgn * 14.0, M['st'], 0.35))
    p.append(mat(bevel(cyl('dot', P(46, 62), 1.4, -2.7, 2.7, 'Y', 8), 0.1, 1), M['gred']))
    return J('Optic', p)

TRG = [(955, 340), (976, 338), (992, 390), (986, 432), (960, 448), (968, 426), (972, 392)]

# ------------------------------------------------------------------ blood-wood grip with carved bone inlay, skull cap, butt plate
def build_grip():
    p = []
    g = spl([(1000, 205), (1100, 200), (1180, 198), (1216, 206), (1232, 218), (1214, 232), (1198, 246), (1204, 282), (1226, 326), (1250, 376), (1272, 426),
             (1290, 476), (1303, 526), (1311, 576), (1310, 606), (1290, 618), (1214, 632), (1140, 644), (1126, 628), (1124, 588), (1119, 545), (1108, 500),
             (1090, 462), (1064, 436), (1040, 410), (1022, 372), (1008, 330), (1001, 288)], 2)
    p.append(mat(bevel(cprism('Grip', cp(g, 0.4), 20.0, 10.0), 0.5, 1), M['blood']))
    p.append(mat(bevel(cprism('bp', cp([(1136, 630), (1276, 616), (1290, 632), (1144, 652)], 2), 22.5, 4.0), 0.3, 1), M['gm2']))   # butt plate
    for sgn in (1, -1):
        p.append(PL([(1040, 214), (1172, 210), (1200, 222), (1188, 250), (1050, 260)], sgn, 20.2, M['gm2'], 1.2, 0.5))         # skull strap
        p.append(mat(bevel(cyl('gsk', P(1110, 234), 8.0, *yy(sgn, 21.0, 23.8), 'Y', 14), 1.2, 2), M['bone']))
        for ex in (1106, 1114): p.append(mat(cyl('gse', P(ex, 233), 1.8, *yy(sgn, 23.2, 24.2), 'Y', 8), M['dk']))
        inlay = spl([(1024, 306), (1090, 278), (1160, 258), (1188, 268), (1212, 350), (1238, 430), (1258, 497), (1270, 550), (1266, 588), (1247, 603),
                     (1200, 552), (1160, 472), (1120, 418), (1080, 384), (1042, 350)], 3)
        p.append(PL(inlay, sgn, 20.0, M['bone'], 1.6, 0.6))
        p.append(wire(inlay + [inlay[0]], sgn * 21.7, M['blood'], 0.6))
        inner = spl([(1050, 316), (1100, 294), (1160, 276), (1178, 284), (1198, 354), (1224, 432), (1244, 500), (1254, 550), (1248, 578),
                     (1206, 534), (1168, 462), (1128, 410), (1086, 376), (1058, 346)], 2)
        p.append(wire(inner + [inner[0]], sgn * 21.7, M['blood'], 0.45, 4))                                              # inner border line
        for k in range(3):                                                                                                 # pointed tracery window down the inlay axis
            cx, cy = 1146 + k * 34, 380 + k * 64
            p.append(wire(lancet(cx, cy, 34, 58), sgn * 21.7, M['blood'], 0.5)); p.append(wire(lancet(cx, cy, 18, 36), sgn * 21.7, M['blood'], 0.4))
            p.append(wire([(cx, cy - 36), (cx, cy)], sgn * 21.7, M['blood'], 0.4))                                       # mullion
            p += quatrefoil(cx, cy - 46, 2.4, sgn, 21.7, M['blood'], 0.3)
        p += rosette(1170, 300, 11, sgn, 21.7, M['blood'], 0.4)
        p += vesica(1088, 330, 12, 30, sgn, 21.7, M['blood'], 0.4); p += vesica(1240, 560, 10, 30, sgn, 21.7, M['blood'], 0.4)
        for k in range(5): p += vesica(1214 + k * 7, 400 + k * 30, 6, 16, sgn, 21.7, M['blood'], 0.3)                      # leaf column along the backstrap side
        p += cusps((1092, 382), (1204, 532), 6, 7, sgn, 21.7, M['blood'], 0.35)                                       # cusped inner borders (front / rear)
        p += cusps((1196, 360), (1240, 492), 5, -7, sgn, 21.7, M['blood'], 0.35)
        p += cusps((1062, 340), (1170, 290), 4, -6, sgn, 21.7, M['blood'], 0.35)
        for k in range(4): p += quatrefoil(1118 + k * 26, 338 + k * 4, 2.6, sgn, 21.7, M['blood'], 0.3)                # foil chain under the rosette
        for k in range(3): p += quatrefoil(1196 + k * 14, 470 + k * 34, 2.4, sgn, 21.7, M['blood'], 0.3)
        p.append(scr(1078, 320, sgn, 19.5, 22.6, 2.4)); p.append(scr(1096, 406, sgn, 19.5, 22.6, 2.6))
    return J('Grip', p)

def build_all():
    materials()
    O = {}
    O['Barrels'] = build_barrels(); O['Frame'] = build_frame(); O['Crane'] = build_crane(); O['SpinCyl'] = build_cyl()
    O['Mag'] = build_mag(); O['RecoilHammer'] = build_hammer(); O['Optic'] = build_optic(); O['Grip'] = build_grip()
    O['Trigger'] = mat(bevel(cprism('Trigger', cp(TRG, 1.0), 3.0, 0.8), 0.2, 1), M['gm2'])
    O['GlowVeins'] = J('GlowVeins', GLOW)
    tri_report(O)
    par = {n: 'Frame' for n in O if n != 'Frame'}
    return finish(O, 'Pistol', par, {'Trigger': P3(960, 360), 'Mag': P3(890, CYV), 'SpinCyl': P3(890, CYV), 'RecoilHammer': P3(1060, 150), 'Crane': Vector((X(800), 0.85 * CYR, Z(CYV) - 0.85 * CYR))})   # crane pin: left, below the axis

run(build_all, 'cif')
