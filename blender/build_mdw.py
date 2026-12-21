# MEDAL OF WAR - Mythic camo bullpup carbine (showcase kit). Ref: Mythic Grade/Medal Of War.jpg turnaround (right-side view crop
# x820-1584 y90-400 at 2x, grid refs/myth/mdw_grid.png, 0.53 mm/px, bore V 185, muzzle left) + Medal Of War2.jpg 3/4 hero.
# Parts: crown flash hider, barrel stub + gas tube; camo handguard w/ gold engraved borders + accessory plate; big under-barrel battery
# box + flashlight; camo bullpup receiver w/ ORIGINAL gold coiled-serpent engraving (not the ref's dragon), ejection window w/ green
# glow, cheek plates; carry handle w/ knurled wraps; side cable; flip-up irons w/ green tritium dots; sweeping thumbhole grip;
# rear stick mag; butt pad on post. Camo = own blob pattern (not a copy).
# JUMPING JACKRABBIT - Mythic purple bullpup (showcase kit). Ref: Mythic Grade/Jumping Jackrabbit.jpg (3/4 side, de-sheared 0.12,
# grid refs/myth/jjr_grid.png, 0.56 mm/px, bore V 385, muzzle left). Parts: bronze 3-port brake + barrel, gas block w/ rabbit-ear
# front sight; rounded purple front body w/ engraved side panel (ORIGINAL leaping-hare emblem + scrollwork - the ref's cartoon
# character art and name plate are not copied); textured ribs; bullpup receiver w/ ported bronze bolt + spring windows, runic
# engraving, bronze 'JACKRABBIT' plate; boxy red-dot w/ status screen; D-guard frame; grip; brass-plated mag w/ hare emblem; butt pad.
# ELECTRIC ACCELERATOR - Mythic engraved arc SMG (showcase detail kit). Ref: Mythic Grade/Electric Accelarator.jpg (3/4 side,
# de-sheared 0.09, grid refs/myth/eac_grid.png, 0.60 mm/px, bore V 270, muzzle left). Parts: bronze muzzle brake with ports + glowing
# runes; bronze honeycomb handguard with lit cells; steel receiver with gold engraved panels, blue lightning channel, LED display
# window; rail + charging block (RecoilBolt); holo optic with twin glyph screens; four glass energy tubes (glass + arc filament,
# runtime lightning) with bronze sockets into the leather rear block; capacitor ring (SpinCore); lower rail frame with leather inlay;
# slanted leather fore grip, loop tube + ring; leather pistol grip; leather/bronze butt pad + wrapped diagonal strut; steel mag.
import os, math, random
import bpy, bmesh
from mathutils import Vector, Matrix
GID, ASSETS, GLB = 'mdw', 'assets_leg_mdw', 'mdw.glb'
_d = os.path.dirname(os.path.abspath(__file__))
exec(open(os.path.join(_d, 'leg_common.py'), encoding='utf8').read())
PX0, PY0, MMPX = 0, 185, 0.53
C0 = (-0.40, 0, -0.08)
def rel(dx, dy, dz): return (C0[0] + dx * 1.25, C0[1] + dy * 1.25, C0[2] + dz * 1.25)
SHOTS = {'side': (rel(0.0, 2.0, 0.0), C0), 'hero': (rel(1.1, 1.3, 0.45), C0),
         'q_front_hi': (rel(1.1, 0.9, 0.7), C0), 'q_rear_hi': (rel(-1.1, 0.9, 0.7), C0),
         'q_front_low': (rel(1.1, -1.0, -0.38), C0), 'q_rear_right': (rel(-1.1, -1.1, 0.38), C0),
         'front': (rel(2.0, 0.0, 0.0), C0), 'rear': (rel(-2.0, 0.0, 0.0), C0),
         'top': (rel(0.0, 0.001, 2.0), C0), 'under': (rel(0.0, 0.001, -2.0), C0),
         'zmid': ((-0.45, 0.30, 0.06), (-0.45, 0, 0.0)), 'zfront': ((0.05, 0.32, 0.06), (-0.12, 0, 0.0)), 'zrear': ((-0.62, 0.32, 0.06), (-0.62, 0, 0.0))}
GROUPS = {'upper': ['Body', 'Receiver', 'Optic', 'GlowVents', 'GlowLens'], 'lower': ['Muzzle', 'Frame', 'Magazine', 'Trigger', 'RecoilBolt'], 'attach': ['Grip', 'Stock']}
exec(open(os.path.join(_d, 'fcb_helpers.txt'), encoding='utf8').read())
exec(open(os.path.join(_d, 'leg_detail.py'), encoding='utf8').read())
_src = open(os.path.join(_d, 'form3d.py'), encoding='utf8').read()
_i = _src.index('def pocket'); _j = _src.index('def gear_badge')
exec(_src[_i:_j].replace('for k in range(8):', 'for k in range(2):').replace('t = k / 8', 't = k / 2'))
random.seed(9301)

def materials():
    base_materials()
    M['slv'] = wornH('mdw_olv', '#5c5a42', '#4a4834', metal=0.35, rough=0.42, wear='#a8a488', edge=1.6, scratch=1.0, dirt=0.6, seed=92611)
    M['eng'] = M['slv']
    M['wd'] = wornH('mdw_ply', '#2a2c2c', '#343636', metal=0.1, rough=0.5, wear='#6a6c6a', edge=1.2, scratch=0.5, dirt=0.6, seed=92614)
    M['red'] = wornH('mdw_khk', '#7a7454', '#68624a', metal=0.4, rough=0.3, wear='#b0a888', edge=1.0, scratch=0.4, dirt=0.3, seed=92615)
    M['tar'] = wornH('mdw_cf', '#16171a', '#22242a', metal=0.3, rough=0.38, wear='#4a4e56', edge=0.8, scratch=0.3, dirt=0.3, seed=92116)
    M['brz'] = wornH('eac_brz', '#8a6a3e', '#6a4e2a', metal=1.0, rough=0.32, wear='#e0b878', edge=1.6, scratch=0.8, dirt=0.8, seed=91612)
    M['gld'] = wornH('eac_gld', '#d2a850', '#a88232', metal=1.0, rough=0.26, wear='#f0d898', edge=1.5, scratch=0.6, dirt=0.6, seed=91613)
    M['lth'] = wornH('elk_lac', '#121416', '#1c1e22', metal=0.3, rough=0.30, wear='#6a5040', edge=1.2, scratch=0.6, dirt=0.8, seed=91614)
    M['blk'] = wornH('eac_blk', '#1c1e22', '#26282c', metal=0.6, rough=0.34, wear='#5a5c64', edge=1.2, scratch=0.6, seed=91615)
    M['stl'] = M['slv']; M['scl'] = M['blk']; M['gun'] = M['slv']
    energy('lens', '#d0e8d0', 0.6); energy('vg', '#30ff60', 3.0); energy('cy', '#30ff60', 2.0); energy('tp', '#ff4030', 3.0); energy('gem', '#30e8ff', 1.4); energy('amy', '#30ff80', 2.0)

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


def tpts(tb, n=40):                                          # smooth Catmull-Rom through the control points
    P = [V3(u, v, y) for u, v, y in tb]; out = []
    for i in range(len(P) - 1):
        p0, p1, p2, p3 = P[max(i - 1, 0)], P[i], P[i + 1], P[min(i + 2, len(P) - 1)]
        for k in range(n // (len(P) - 1)):
            t = k / (n // (len(P) - 1))
            out.append(0.5 * (2 * p1 + (-p0 + p2) * t + (2 * p0 - 5 * p1 + 4 * p2 - p3) * t * t + (-p0 + 3 * p1 - 3 * p2 + p3) * t ** 3))
    out.append(P[-1]); return out

def stars(box, sgn, y, seed, n=14):                      # constellation engraving: star dots joined by fine lines + 4-point stars
    random.seed(seed); u0, v0, u1, v1 = box; out = []; pts = [(random.uniform(u0, u1), random.uniform(v0, v1)) for _ in range(n)]
    pts.sort()
    for i in range(len(pts) - 1):
        if random.random() < 0.7: out.append(line([pts[i], pts[i + 1]], y, M['gld'], 0.3))
    for (u, v) in pts:
        out.append(blob('st', u, v, y, 1.6, 0.5, 1.6, M['gld'], 6))
        if random.random() < 0.35: out += [line([(u - 5, v), (u + 5, v)], y, M['gld'], 0.3), line([(u, v - 5), (u, v + 5)], y, M['gld'], 0.3)]
    return out

def gem(u, v, y, m, s=8):
    return mat(bevel(cprism('gm', [(X(u), Z(v - s)), (X(u + s * 0.7), Z(v)), (X(u), Z(v + s)), (X(u - s * 0.7), Z(v))], abs(y) + 1.5, 0.0, 0.0), 0.3, 1), m) if False else \
        mat(bevel(cprism('gm', cp([(u, v - s), (u + s * 0.7, v), (u, v + s), (u - s * 0.7, v)], 0.3), 2.0, 0.8, y), 0.2, 1), m)






def snapdec(p, maxt=4.0):                 # raycast each thin side decal onto the part's real (crowned) wall so nothing floats
    from mathutils.bvhtree import BVHTree
    base = p[0]; bpy.context.view_layer.update(); bm = bmesh.new(); bm.from_mesh(base.data); bm.transform(base.matrix_world); tree = BVHTree.FromBMesh(bm)
    drop = []
    for o in p[1:]:
        if not o or o.type != 'MESH': continue
        ws = [o.matrix_world @ v.co for v in o.data.vertices]
        if not ws: continue
        ys = [w.y for w in ws]; ty = max(ys) - min(ys)
        if ty > maxt: continue
        sgn = 1 if sum(ys) > 0 else -1; cx = sum(w.x for w in ws) / len(ws); cz = sum(w.z for w in ws) / len(ws)
        hit = tree.ray_cast(Vector((cx, sgn * 400.0, cz)), Vector((0, -sgn, 0)), 800.0)
        if hit[0] is None: continue
        inner = min(ys) if sgn > 0 else max(ys); d = hit[0].y - inner - sgn * 0.6
        if abs(d) > 14.0: drop.append(o); continue
        o.location.y += d
    bm.free()
    for o in drop: bpy.data.objects.remove(o, do_unlink=True)
    return [o for o in p if o not in drop]

def camo(box, sgn, y, seed, n=10):        # own camo: irregular blobs proud of the olive base, dark olive + charcoal
    random.seed(seed); u0, v0, u1, v1 = box; out = []
    for i in range(n):
        cu = random.uniform(u0 + 12, u1 - 12); cv = random.uniform(v0 + 6, v1 - 6); r = random.uniform(22, 40); k = random.choice((7, 8, 9)); a0 = random.uniform(0, 6.3)
        pts = [(min(u1 - 1, max(u0 + 1, cu + r * 1.7 * random.uniform(0.6, 1.1) * math.cos(a0 + j * 6.283 / k))), min(v1 - 1, max(v0 + 1, cv + r * 0.8 * random.uniform(0.6, 1.1) * math.sin(a0 + j * 6.283 / k)))) for j in range(k)]
        out.append(mat(bevel(cprism('cm', cp(pts, 0.4), 0.6, 0.15, y), 0.05, 1), M['tar'] if i % 2 else M['red']))
    return out

def snake(cx, cy, s, y, seed):            # original coiled-serpent engraving: S-body of linked gold tubes, diamond head, scale dots
    random.seed(seed); pts = [(cx + s * 0.9 * math.sin(t * 0.5) * (1 - t / 22), cy - s * 0.8 + t * s * 0.08) for t in range(21)]
    out = [line(pts, y, M['gld'], 0.9), line([(x + 2.2, v) for x, v in pts], y, M['gld'], 0.5)]
    hx, hy = pts[0]; out.append(mat(bevel(cprism('sh', cp([(hx - 6, hy), (hx, hy - 4), (hx + 7, hy), (hx, hy + 4)], 0.2), 0.8, 0.2, y), 0.1, 1), M['gld']))
    for (x, v) in pts[2::2]: out.append(blob('sc', x + 1, v, y, 0.9, 0.4, 0.9, M['gld'], 6))
    return out

def build_muzzle():                       # crown-tooth flash hider + barrel stub + gas tube collar
    zc = Z(185); p = [mat(bevel(plathe('Muzzle', [(X(25), 4.0), (X(25), 10.0), (X(34), 11.5), (X(160), 11.5), (X(166), 10.0), (X(166), 4.0)], 20, zc, 0.0), 0.4, 1), M['slv'])]
    cr = mat(bevel(plathe('cr', [(X(18), 6.0), (X(18), 13.0), (X(34), 13.0), (X(34), 6.0)], 20, zc, 0.0), 0.3, 1), M['slv'])
    for k in range(5): pocket(cr, [(16, 185 - 30 + k * 0), (30, 185 - 30), (30, 185 + 30), (16, 185 + 30)], 0.0, 0.0, (), 0) if False else None
    p.append(cr)
    for k in range(5):
        a = k * 2 * math.pi / 5; t = mat(bevel(cprism('tt', cp(rrect(10, 181, 20, 189, 1), 0.3), 5.0, 1.0), 0.2, 1), M['slv']); t.data.transform(Matrix.Translation((0, 0, -zc))); t.data.transform(Matrix.Rotation(a, 4, 'X')); t.data.transform(Matrix.Translation((0, 9.5 * math.sin(a), zc + 9.5 * math.cos(a)))); p.append(t)
    for u in (80, 110, 140): p.append(mat(bevel(plathe('fl', [(X(u), 0), (X(u), 12.2), (X(u + 8), 12.2), (X(u + 8), 0)], 20, zc, 0.0), 0.3, 1), M['tar']))
    p.append(mat(bevel(plathe('br', [(X(160), 0), (X(160), 13.0), (X(220), 13.0), (X(220), 0)], 20, zc, 0.0), 0.4, 1), M['tar']))
    p.append(mat(bevel(plathe('gt', [(X(128), 0), (X(128), 8.0), (X(220), 8.0), (X(220), 0)], 16, Z(150), 0.0), 0.3, 1), M['tar']))
    return J('Muzzle', p)

HG = [(186, 120, 250, 26.0), (300, 116, 256, 30.0), (600, 116, 262, 32.0)]
def build_body():                         # camo handguard w/ engraved gold border, accessory plate, rail slots, cable channel
    p = [mat(oloft('Body', [(X(u), Z(vt), Z(vb), hw, 18.0, 14.0) for u, vt, vb, hw in HG], crown=0.74, sh=0.45), M['slv'])]
    for (u0, u1, t) in ((190, 600, 24.0), (210, 580, 16.0), (230, 560, 8.0)): p.append(mat(bevel(cprism('tp', cp(rrect(u0, 112 - (24 - t) * 0.5, u1, 124, 3), 1), t, 3.0), 0.4, 1), M['tar']))
    for sgn in (1, -1):
        p += camo((190, 126, 600, 254), sgn, sgn * 31.4, 3011 + (sgn > 0), 10)
        p.append(PL([(226, 168), (440, 160), (460, 196), (440, 226), (240, 226)], sgn, 32.0, M['slv'], 2.6, 0.8))
        p.append(line([(230, 228), (590, 228)], sgn * 33.4, M['gld'], 0.7)); p.append(line([(230, 124), (590, 124)], sgn * 32.0, M['gld'], 0.7))
        for u in (380, 420): p.append(mat(bevel(cprism('lv', cp(rrect(u - 6, 168, u + 6, 214, 2), 0.4), 3.0, 0.8, sgn * 34.4), 0.2, 1), M['tar']))
        for k in range(4): pocket(p[0], rrect(470 + k * 30, 238, 490 + k * 30, 250, 3), 34.0, 3.0, (sgn,), 0.4)
        p += dscrews([(250, 200), (340, 196)], sgn, 34.4, 2.2, M['tar'], 0.9)
    return J('Body', snapdec([q for q in p if q]))

def build_frame():                        # big under-barrel battery box w/ panel grooves, flashlight head + lens, mount
    p = [mat(bevel(cprism('Frame', cp([(270, 286), (600, 286), (608, 300), (608, 410), (594, 420), (320, 420), (276, 404)], 8), 30.0, 9.0), 0.6, 1), M['wd'])]
    p.append(mat(bevel(cprism('lid', cp(rrect(360, 290, 560, 316, 6), 1), 32.0, 3.0), 0.4, 1), M['wd']))
    for sgn in (1, -1):
        for u in (390, 450, 510): p.append(mat(bevel(cprism('gv', cp(rrect(u - 1, 330, u + 1, 400, 0.5), 0.2), 1.0, 0.2, sgn * 30.2), 0.05, 1), M['tar']))
        p.append(PL(rrect(340, 336, 560, 404, 6), sgn, 30.0, M['wd'], 1.4, 0.4))
    for (u0, u1) in ((256, 290), (500, 536)): p.append(mat(bevel(cprism('mt', cp(rrect(u0, 256, u1, 290, 3), 0.6), 22.0, 3.0), 0.4, 1), M['tar']))
    fl = mat(bevel(cprism('fh', cp([(160, 290), (284, 290), (284, 406), (190, 406), (160, 380)], 6), 26.0, 7.0), 0.5, 1), M['red']); p.append(fl)
    zc = Z(352); p.append(mat(bevel(plathe('fl', [(X(120), 0), (X(120), 17.0), (X(170), 17.0), (X(170), 0)], 20, zc, 0.0), 0.5, 1), M['tar']))
    GL.append(mat(bevel(plathe('fln', [(X(118), 0), (X(118), 14.0), (X(122), 14.0), (X(122), 0)], 20, zc, 0.0), 0.2, 1), M['lens']))
    p.append(mat(bevel(plathe('fl2', [(X(150), 0), (X(150), 9.0), (X(170), 9.0), (X(170), 0)], 14, Z(310), 0.0), 0.4, 1), M['tar']))
    for sgn in (1, -1): p += dscrews([(200, 320), (250, 380)], sgn, 26.0, 2.4, M['gld'], 1.0)
    return J('Frame', [q for q in p if q])

RC = [(596, 112, 268, 32.0), (900, 100, 300, 36.0), (1100, 100, 312, 36.0), (1340, 104, 330, 32.0)]
SN = []
def build_receiver():                     # camo bullpup receiver: gold-snake engraved plate, ejection window w/ green glow, cheek rest, carry handle, cable
    p = [mat(oloft('Receiver', [(X(u), Z(vt), Z(vb), hw, 20.0, 16.0) for u, vt, vb, hw in RC], crown=0.74, sh=0.45), M['slv'])]
    pocket(p[0], rrect(1070, 118, 1320, 140, 6), 38.0, 8.0, (1, -1), 0.6)
    for sgn in (1, -1):
        GP.append(mat(bevel(cprism('ew', cp(rrect(1100, 124, 1136, 134, 3), 0.2), 1.0, 0.2, sgn * 31.0), 0.1, 1), M['vg']))
        p += camo((840, 108, 1340, 300), sgn, sgn * 36.6, 3021 + (sgn > 0), 16)
        p.append(PL([(612, 116), (820, 110), (830, 250), (720, 268), (620, 230)], sgn, 36.0, M['red'], 2.4, 0.8))
        SN.extend(snake(720, 186, 60, sgn * 40.0, 3031 + (sgn > 0)))
        p.append(PL([(1100, 220), (1360, 214), (1360, 310), (1120, 300)], sgn, 36.0, M['red'], 2.0, 0.6))
        for k in range(3): p.append(PL(rrect(1150 + k * 10, 316 + k * 6, 1330 - k * 10, 372 - k * 6, 6), sgn, 34.0 + k * 1.6, [M['slv'], M['red'], M['slv']][k], 1.6, 0.4))
        p.append(PL([(1110, 224), (1160, 222), (1160, 262), (1120, 270)], sgn, 38.4, M['brz'], 1.6, 0.5))
        p += dscrews([(640, 120), (1060, 116), (1280, 370)], sgn, 36.4, 2.2, M['tar'], 0.9)
        p.append(mat(textw('MEDAL', 60.0, 1190, Z(176), sgn, lambda x, z: 37.8, 0.15), M['tar']))
    ch = mat(bevel(cprism('ch', cp([(204, 30), (620, 10), (740, 10), (780, 30), (780, 100), (700, 100), (700, 70), (630, 70), (624, 48), (290, 70), (290, 110), (204, 110)], 6), 16.0, 4.0), 0.5, 1), M['tar'])
    through(ch, [(290, 42), (600, 34), (600, 64), (290, 70)], ch=0.8, hw=10); p.append(ch)
    for u in (300, 362, 424, 488, 690): p.append(mat(bevel(cprism('kn', cp(rrect(u, 28 if u < 600 else 20, u + 52, 74 if u < 600 else 100, 6), 1), 22.0, 4.0), 0.4, 1), M['wd']))
    for u in (306, 368, 430, 494):
        for k in range(4): p.append(mat(bevel(cprism('kr', cp(rrect(u + 6 + k * 11, 26, u + 9 + k * 11, 76, 1), 0.3), 23.0, 0.5), 0.1, 1), M['tar']))
    cab = [(560, 236), (640, 210), (760, 200), (880, 170), (900, 150)]
    for sgn in (1,):
        p.append(mat(tube_path('cb', [Vector((X(u), sgn * 36.0, Z(v))) for u, v in cab], 2.6, M['tar'], 6), M['tar']))
    return J('Receiver', snapdec([q for q in p if q]) + [q for q in SN if q])

def build_optic():                        # flip-up iron sights with green tritium dots
    p = [mat(bevel(cprism('Optic', cp([(920, 100), (1000, 100), (1000, 140), (920, 140)], 3), 26.0, 5.0), 0.5, 1), M['slv'])]
    p.append(mat(bevel(cprism('fp', cp([(944, 40), (958, 40), (968, 100), (936, 100)], 1), 18.0, 3.0), 0.4, 1), M['tar']))
    through(p[-1], rrect(946, 48, 956, 66, 2), ch=0.4, hw=12)
    for y in (6.0, -6.0): GP.append(blob('td', 951, 96, y, 2.4, 2.0, 2.4, M['vg'], 8))
    for u in (1000, 1030): GP.append(blob('td', u, 96, 0.0, 2.4, 2.4, 2.4, M['vg'], 8))
    p.append(mat(bevel(cprism('rs', cp(rrect(990, 84, 1044, 100, 3), 0.6), 20.0, 3.0), 0.4, 1), M['tar']))
    return J('Optic', p)

GRIP = [(640, 270), (900, 290), (1000, 300), (1074, 420), (1070, 516), (1040, 546), (940, 546), (900, 500), (740, 444), (650, 400)]
def build_grip():                         # sweeping polymer trigger-guard grip shell w/ thumbhole
    g = mat(bevel(cprism('Grip', cp(GRIP, 14), 26.0, 10.0), 0.6, 1), M['wd'])
    through(g, [(790, 330), (900, 340), (930, 370), (960, 500), (920, 500), (880, 440), (760, 400)], ch=2.0, hw=30)
    p = [g]
    for sgn in (1, -1):
        p.append(PL([(990, 360), (1060, 420), (1056, 510), (1000, 520), (960, 440)], sgn, 26.0, M['tar'], 1.8, 0.5))
        for k in range(5): p.append(mat(bevel(cprism('gs', cp(rrect(990 + k * 4, 440 + k * 14, 1044 - k * 2, 446 + k * 14, 2), 0.3), 1.0, 0.3, sgn * 27.6), 0.1, 1), M['wd']))
    return J('Grip', [q for q in p if q])

def build_stock():                        # butt pad on stand-off post + tube
    p = [mat(bevel(cprism('Stock', cp([(1390, 98), (1460, 98), (1468, 110), (1468, 370), (1456, 378), (1392, 378)], 10), 34.0, 10.0), 0.6, 1), M['wd'])]
    zc = Z(160); p.append(mat(bevel(plathe('pt', [(X(1336), 0), (X(1336), 13.0), (X(1392), 13.0), (X(1392), 0)], 18, zc, 0.0), 0.4, 1), M['slv']))
    for sgn in (1, -1):
        for k in range(8): p.append(mat(bevel(cprism('bp', cp(rrect(1400, 116 + k * 30, 1460, 124 + k * 30, 3), 0.3), 1.2, 0.3, sgn * 34.6), 0.1, 1), M['tar']))
    return J('Stock', [q for q in p if q])

TRG = [(906, 320), (918, 320), (922, 350), (912, 362), (906, 356), (910, 344)]
def build_all():
    materials()
    O = {}
    O['Muzzle'] = build_muzzle(); O['Body'] = build_body(); O['Frame'] = build_frame(); O['Receiver'] = build_receiver(); O['Optic'] = build_optic()
    O['Grip'] = build_grip(); O['Stock'] = build_stock()
    O['Magazine'] = mat(bevel(cprism('Magazine', cp([(1120, 300), (1280, 300), (1272, 420), (1240, 586), (1196, 586), (1100, 530), (1130, 420)], 6), 22.0, 6.0), 0.6, 1), M['wd'])
    mg = []
    for sgn in (1, -1):
        for k in range(4): mg.append(mat(bevel(cprism('mr', cp(rrect(1150 + k * 4, 430 + k * 28, 1230 - k * 6, 438 + k * 28, 3), 0.3), 1.2, 0.3, sgn * 22.0), 0.1, 1), M['tar']))
        mg.append(PL(rrect(1140, 316, 1260, 410, 6), sgn, 22.0, M['tar'], 1.2, 0.4))
    O['Magazine'] = J('Magazine', [O['Magazine']] + mg)
    O['Trigger'] = mat(bevel(cprism('Trigger', cp(TRG, 1.0), 5.0, 1.2), 0.2, 1), M['tar'])
    O['RecoilBolt'] = mat(bevel(cprism('RecoilBolt', cp(rrect(1100, 140, 1160, 152, 3), 0.6), 78.0, 2.0), 0.2, 1), M['tar'])
    for k in ('Body', 'Receiver', 'Frame', 'Grip', 'Stock', 'Magazine', 'Optic', 'RecoilBolt'): O[k].data.transform(Matrix.Scale(1.25, 4, (0, 1, 0)))
    O['GlowVents'] = join('GlowVents', [g for g in GP if g])
    if any(GL): O['GlowLens'] = join('GlowLens', [g for g in GL if g])
    tri_report(O)
    par = {n: 'Receiver' for n in O if n != 'Receiver'}
    return finish(O, 'Rifle', par, {'Trigger': P3(910, 322), 'RecoilBolt': P3(1130, 146), 'Magazine': P3(1200, 302)})

run(build_all, 'mdw')
