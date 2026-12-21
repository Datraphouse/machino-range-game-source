# KNOCK 'EM DEAD v2 (game id 'shotgun'). Parts in ken_parts.py. Old version: build_ken_v1.py.
import os, math, random
import bpy, bmesh
from mathutils import Vector, Matrix
GID, ASSETS, GLB = 'ken', 'assets_uc_ken', 'ken.glb'
_d = os.path.dirname(os.path.abspath(__file__))
exec(open(os.path.join(_d, 'leg_common.py'), encoding='utf8').read())
PX0, PY0, MMPX = 1154, 240, 0.5
C0 = (0.11, 0, -0.04)
def rel(dx, dy, dz): return (C0[0] + dx * 1.4, C0[1] + dy * 1.4, C0[2] + dz * 1.4)
SHOTS = {'side': (rel(0.0, 2.0, 0.0), C0), 'hero': (rel(1.0, 1.1, 0.3), C0),
         'q_front_hi': (rel(1.1, 0.9, 0.7), C0), 'q_rear_hi': (rel(-1.1, 0.9, 0.7), C0),
         'q_front_low': (rel(1.1, -1.0, -0.38), C0), 'q_rear_right': (rel(-1.1, -1.1, 0.38), C0),
         'front': (rel(2.0, 0.0, 0.0), C0), 'rear': (rel(-2.0, 0.0, 0.0), C0),
         'top': (rel(0.0, 0.001, 2.0), C0), 'under': (rel(0.0, 0.001, -2.0), C0),
         'zmid': ((0.28, 0.62, 0.1), (0.12, 0, -0.01)), 'zfront': ((0.8, 0.46, 0.08), (0.42, 0, -0.01)), 'zrear': ((-0.36, 0.62, 0.1), (-0.16, 0, -0.05)), 'zscope': ((0.28, 0.34, 0.18), (0.08, 0, 0.03)), 'zdrum': ((0.34, -0.6, 0.12), (0.16, 0, -0.01))}
GROUPS = {'upper': ['Receiver', 'Safety'], 'lower': ['Stock', 'Riser', 'Forend', 'Trigger'], 'attach': ['Barrel', 'MagTube', 'Bolt', 'Sight', 'Shell']}
exec(open(os.path.join(_d, 'fcb_helpers.txt'), encoding='utf8').read())
exec(open(os.path.join(_d, 'leg_detail.py'), encoding='utf8').read())
_src = open(os.path.join(_d, 'form3d.py'), encoding='utf8').read()
_i = _src.index('def pocket'); _j = _src.index('def gear_badge')
exec(_src[_i:_j].replace('for k in range(8):', 'for k in range(2):').replace('t = k / 8', 't = k / 2'))
random.seed(10020)

def materials():
    base_materials()
    M['stl'] = wornH('hlj_stl', '#8a8c90', '#6e7074', metal=0.95, rough=0.3, wear='#c8cace', edge=1.6, scratch=1.0, dirt=1.0, pits=0.8, gouge=0.4, seed=96111)
    M['scl'] = wornH('hlj_eng', '#5e4618', '#76582a', metal=1.0, rough=0.36, wear='#e0c070', edge=1.8, scratch=1.0, dirt=1.1, pits=0.8, gouge=0.4, seed=96112)
    M['gld'] = wornH('hlj_gld', '#7e5e2a', '#6a4e22', metal=1.0, rough=0.36, wear='#e0c27a', edge=1.6, scratch=1.0, dirt=1.0, pits=0.8, gouge=0.4, seed=96113)
    M['blk'] = wornH('hlj_cf', '#1a1a1c', '#2a2a2e', metal=0.4, rough=0.45, wear='#4a4a50', edge=1.6, scratch=1.0, dirt=1.0, seed=96114)
    M['grp'] = wornH('hlj_grp', '#202022', '#2c2c30', metal=0.2, rough=0.6, wear='#55565c', edge=1.6, dirt=1.0, scratch=1.0, seed=96115)
    M['sky'] = wornH('hlj_sky', '#101a3a', '#1c2a5a', metal=0.3, rough=0.3, wear='#4a5a9a', edge=1.6, patch=1.0, scratch=1.0, dirt=1.0, seed=96116)
    M['stl'] = wornH('hlj_ham', '#6a6e74', '#52565c', metal=0.9, rough=0.42, wear='#b8bcc2', edge=1.8, scratch=1.0, dirt=1.2, patch=1.4, pits=1.6, gouge=0.4, seed=96211)
    M['stl2'] = wornH('hlj_ham2', '#666a70', '#4e5258', metal=0.9, rough=0.46, wear='#a8acb2', edge=1.6, scratch=1.0, dirt=1.3, patch=1.2, pits=1.4, gouge=0.4, seed=96212)
    M['brz'] = wornH('hlj_brz', '#8a5a2c', '#6e4420', metal=1.0, rough=0.38, wear='#d09a5a', edge=1.6, scratch=1.0, dirt=1.0, pits=0.8, gouge=0.4, seed=96213)
    M['gun2'] = wornH('hlj_gun', '#2a2b2e', '#37393d', metal=0.9, rough=0.4, wear='#8a8c90', edge=1.6, scratch=1.0, dirt=1.0, pits=0.8, gouge=0.4, seed=97101)
    M['stl'] = wornH('hlj_std', '#4a4846', '#5a5652', metal=0.95, rough=0.36, wear='#b0aca4', edge=1.6, scratch=1.0, dirt=1.0, pits=0.8, gouge=0.4, seed=97102)
    M['drk'] = wornH('hlj_drk', '#121213', '#1c1b1c', metal=0.6, rough=0.55, wear='#3a3836', edge=1.6, dirt=1.0, scratch=1.0, seed=97103)
    M['ant'] = wornH('hlj_ant', '#8c8274', '#6c6356', metal=1.0, rough=0.34, wear='#d8cdb8', edge=1.6, dirt=1.0, scratch=1.0, pits=0.8, gouge=0.4, seed=97104)
    M['hex'] = wornH('hlj_hex', '#33363a', '#26282b', metal=0.85, rough=0.42, wear='#7a7e84', edge=1.6, scratch=1.0, dirt=1.0, pits=0.8, gouge=0.4, seed=97105)
    M['crb'] = wornH('hlj_crb', '#19191b', '#2b2b2e', metal=0.35, rough=0.38, wear='#505056', edge=1.6, scratch=1.0, dirt=1.0, seed=97106)
    M['enm'] = wornH('hlj_enm', '#2c1458', '#3c2070', metal=0.4, rough=0.3, wear='#6a50a0', edge=1.6, scratch=1.0, dirt=1.0, seed=97107)
    M['slv'] = wornH('hlj_slv', '#b8bac4', '#8e90a0', metal=1.0, rough=0.2, wear='#f0f0f8', edge=1.6, scratch=1.0, dirt=1.0, pits=0.8, gouge=0.4, seed=97108)
    M['lea'] = wornH('hlj_lea', '#33261a', '#241a12', metal=0.0, rough=0.68, wear='#6e5436', edge=1.6, scratch=1.0, dirt=1.0, patch=0.8, seed=97109)
    M['sem'] = M['drk']; M['gld'] = wornH('hlj_gold', '#b08a3c', '#8a6828', metal=1.0, rough=0.28, wear='#f0d088', edge=1.2, dirt=0.6, seed=97110)
    M['wd'] = wornH('hlj_wd', '#4a3020', '#36221a', metal=0.0, rough=0.62, wear='#7a5a40', edge=1.6, scratch=1.2, dirt=1.0, seed=96214)
    M['wd2'] = wornH('hlj_wd2', '#3a2418', '#2a1a12', metal=0.0, rough=0.66, wear='#6a4a32', edge=1.6, scratch=1.0, dirt=1.0, seed=96215)
    M['tar'] = M['blk']; M['slv'] = M['stl']; M['gun'] = M['stl']; M['eng'] = M['gld']; M['rb'] = M['grp']
    M['gld'] = wornH('hlj_brs', '#8a6a34', '#5c4420', metal=1.0, rough=0.34, wear='#dcbc78', edge=1.7, scratch=1.0, dirt=1.4, patch=1.0, pits=0.8, gouge=0.4, seed=100200)
    M['brd'] = wornH('hlj_brd', '#4a3616', '#33240e', metal=1.0, rough=0.5, wear='#8a6a34', edge=1.6, dirt=1.4, scratch=1.0, pits=0.8, gouge=0.4, seed=100201)
    M['vio'] = wornH('hlj_vio', '#141126', '#1c1832', metal=0.7, rough=0.26, wear='#5c5480', edge=1.6, scratch=1.0, dirt=1.0, seed=100202)
    M['vi2'] = wornH('hlj_vi2', '#211b2e', '#2a2338', metal=0.6, rough=0.34, wear='#6e6488', edge=1.6, scratch=1.0, dirt=1.0, seed=100203)
    M['lac'] = wornH('hlj_lac', '#0e090d', '#171015', metal=0.4, rough=0.2, wear='#3a2c34', edge=1.6, scratch=1.0, dirt=1.0, seed=100204)
    M['lea'] = wornH('hlj_lea', '#0e0f11', '#15171a', metal=0.0, rough=0.6, wear='#3c4046', edge=1.6, scratch=1.0, dirt=1.0, seed=100205)
    M['pin'] = wornH('ken_pin', '#7d8286', '#6b7074', metal=0.9, rough=0.32, wear='#c4c9cd', edge=1.6, scratch=1.0, dirt=1.0, patch=0, pits=0.8, gouge=0.4, seed=102000)
    M['edg'] = wornH('ken_edg', '#aaa797', '#93907f', metal=0.6, rough=0.42, wear='#cfcdc0', edge=1.6, scratch=1.0, dirt=1.0, patch=0.1, seed=102001)
    M['dk'] = wornH('ken_dk', '#262727', '#1f2020', metal=0.7, rough=0.5, wear='#8a8a86', edge=1.6, scratch=1.0, dirt=1.0, patch=0.2, seed=102002)
    M['blk'] = wornH('ken_blk', '#0e0f10', '#0b0c0d', metal=0.3, rough=0.6, wear='#303234', edge=1.6, scratch=1.0, dirt=1.0, patch=0, seed=102003)
    M['gun2'] = wornH('ken_gun2', '#292929', '#222222', metal=0.9, rough=0.36, wear='#7b7a75', edge=1.6, scratch=1.0, dirt=1.0, patch=0.05, pits=0.8, gouge=0.4, seed=102004)
    M['stl'] = wornH('ken_stl', '#8a8c8e', '#606264', metal=1.0, rough=0.38, wear='#c0c2c4', edge=1.6, scratch=1.0, dirt=1.0, patch=0.2, pits=0.8, gouge=0.4, seed=102005)
    M['wh'] = wornH('ken_wh', '#d2d0c2', '#c2c0b2', metal=0.0, rough=0.6, wear='#8d8b78', edge=1.6, scratch=1.0, dirt=1.0, patch=0.3, seed=102006)
    M['gy'] = wornH('ken_gy', '#3b3f43', '#34383c', metal=0.6, rough=0.44, wear='#858b90', edge=1.6, scratch=1.0, dirt=1.0, patch=0.04, seed=102007)
    M['gy2'] = wornH('ken_gy2', '#292c2f', '#232629', metal=0.5, rough=0.5, wear='#6d7277', edge=1.6, scratch=1.0, dirt=1.0, patch=0.04, seed=102008)
    M['gy3'] = wornH('ken_gy3', '#5a6066', '#4d5358', metal=0.75, rough=0.38, wear='#a9afb5', edge=1.6, scratch=1.0, dirt=1.0, patch=0.03, seed=102009)
    M['cop'] = wornH('ken_cop', '#b0623a', '#7c4628', metal=1.0, rough=0.36, wear='#e09a6a', edge=1.6, scratch=1.0, dirt=1.0, patch=0.2, pits=0.8, gouge=0.4, seed=102010)
    M['rub'] = wornH('ken_rub', '#222321', '#1a1b19', metal=0.0, rough=0.82, wear='#565750', edge=1.6, scratch=1.0, dirt=1.0, patch=0.2, seed=102011)
    M['ol'] = wornH('ken_ol', '#56523c', '#484531', metal=0.15, rough=0.52, wear='#a9a695', edge=1.6, scratch=1.0, dirt=1.0, patch=0.75, seed=102012)
    M['od'] = wornH('ken_od', '#3a3828', '#2f2d20', metal=0.15, rough=0.6, wear='#7d7a66', edge=1.6, scratch=1.0, dirt=1.0, patch=0.3, seed=102013)
    M['blu'] = wornH('ken_blu', '#4a5560', '#3d4750', metal=0.25, rough=0.5, wear='#a3a9ac', edge=1.6, scratch=1.0, dirt=1.0, patch=0.7, seed=102014)
    M['bl2'] = wornH('ken_bl2', '#36404a', '#2c353d', metal=0.25, rough=0.55, wear='#7f878c', edge=1.6, scratch=1.0, dirt=1.0, patch=0.3, seed=102015)
    M['tan'] = wornH('ken_tan', '#7a6b4c', '#675a3f', metal=0.05, rough=0.6, wear='#a59a7e', edge=1.6, scratch=1.0, dirt=1.0, patch=0.6, seed=102016)
    M['tn2'] = wornH('ken_tn2', '#4a4434', '#3c372a', metal=0.1, rough=0.62, wear='#827a64', edge=1.6, scratch=1.0, dirt=1.0, patch=0.4, seed=102017)
    M['grt'] = wornH('ken_grt', '#5a564b', '#4a463c', metal=0.3, rough=0.55, wear='#9a9688', edge=1.6, scratch=1.0, dirt=1.0, patch=0.4, seed=102018)
    M['gun'] = wornH('ken_gun', '#4a4b4b', '#3b3c3c', metal=0.9, rough=0.42, wear='#b3b4b4', edge=1.6, scratch=1.0, dirt=1.0, patch=0.5, pits=0.8, gouge=0.4, seed=102019)
    M['brl'] = wornH('ken_brl', '#5c5d5f', '#4a4b4d', metal=0.95, rough=0.34, wear='#bcbdbe', edge=1.6, scratch=1.0, dirt=1.0, patch=0.4, pits=0.8, gouge=0.4, seed=102020)
    M['gp'] = wornH('ken_gp', '#5e6266', '#505458', metal=0.5, rough=0.5, wear='#a0a4a6', edge=1.6, scratch=1.0, dirt=1.0, patch=0.4, seed=102021)
    M['clip'] = wornH('ken_clip', '#6f5f50', '#4e4239', metal=0.85, rough=0.48, wear='#b0a598', edge=1.6, scratch=1.0, dirt=1.0, patch=0.5, pits=0.8, gouge=0.4, seed=102022)
    M['teal'] = wornH('ken_teal', '#24444c', '#1a343c', metal=0.2, rough=0.2, wear='#4a707a', edge=1.6, scratch=1.0, dirt=1.0, patch=0, seed=102023)
    M['red'] = wornH('ken_red', '#a02018', '#801810', metal=0.0, rough=0.5, wear='#c06050', edge=1.6, scratch=1.0, dirt=1.0, patch=0.1, seed=102024)
    M['grn'] = wornH('ken_grn', '#8fd0a0', '#7fc090', metal=0.0, rough=0.5, wear='#a0c0a8', edge=1.6, scratch=1.0, dirt=1.0, patch=0, seed=102025)
    M['hull'] = wornH('ken_hull', '#8a1e18', '#6e1712', metal=0.0, rough=0.5, wear='#b08a7a', edge=1.6, scratch=1.0, dirt=1.0, patch=0.2, seed=102026)
    M['tip'] = wornH('ken_tip', '#b8964a', '#96783a', metal=1.0, rough=0.3, wear='#d8bf7a', edge=1.6, scratch=1.0, dirt=1.0, patch=0.1, pits=0.8, gouge=0.4, seed=102027)
    M['gd2'] = M['gy2']
    energy('lens', '#30b0a0', 0.1); energy('vg', '#ff4a30', 1.8); energy('cy', '#7fd8d8', 1.0); energy('tp', '#c8e84a', 1.6)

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







def snapdec(p, maxt=4.0):                 # raycast each thin side decal onto the nearest real surface (any non-decal part) so nothing floats
    from mathutils.bvhtree import BVHTree
    bpy.context.view_layer.update(); bm = bmesh.new(); dec = []
    for o in p:
        if not o or o.type != 'MESH': continue
        ys = [(o.matrix_world @ v.co).y for v in o.data.vertices]
        if ys and max(ys) - min(ys) <= maxt and abs(sum(ys) / len(ys)) > 8: dec.append(o); continue
        me = o.data.copy(); me.transform(o.matrix_world); bm.from_mesh(me); bpy.data.meshes.remove(me)
    tree = BVHTree.FromBMesh(bm); drop = []
    for o in dec:
        ws = [o.matrix_world @ v.co for v in o.data.vertices]; ys = [w.y for w in ws]
        sgn = 1 if sum(ys) > 0 else -1; cx = sum(w.x for w in ws) / len(ws); cz = sum(w.z for w in ws) / len(ws)
        hit = tree.ray_cast(Vector((cx, sgn * 400.0, cz)), Vector((0, -sgn, 0)), 800.0)
        if hit[0] is None: drop.append(o); continue
        inner = min(ys) if sgn > 0 else max(ys); d = hit[0].y - inner - sgn * 0.5
        if abs(d) > 14.0: drop.append(o); continue
        o.location.y += d
    bm.free()
    for o in drop: bpy.data.objects.remove(o, do_unlink=True)
    return [o for o in p if o not in drop]


def circ(cu, cv, r, n=24): return [(cu + r * math.cos(2 * math.pi * k / n), cv + r * math.sin(2 * math.pi * k / n)) for k in range(n)]

exec(open(os.path.join(_d, 'ken_parts.py'), encoding='utf8').read())

def brushed(m, lo=0.62):                                           # long horizontal brush grain multiplied into colour + roughness
    nt = m.node_tree; b = next(n for n in nt.nodes if n.type == 'BSDF_PRINCIPLED'); g = nt.nodes.new('ShaderNodeNewGeometry'); mp = nt.nodes.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value = (14, 900, 900)
    nz = nt.nodes.new('ShaderNodeTexNoise'); nz.inputs['Scale'].default_value = 1.0; nz.inputs['Detail'].default_value = 3.0; rp = nt.nodes.new('ShaderNodeMapRange'); rp.inputs['From Min'].default_value = 0.3; rp.inputs['From Max'].default_value = 0.7; rp.inputs['To Min'].default_value = lo; rp.inputs['To Max'].default_value = 1.3
    nt.links.new(g.outputs['Position'], mp.inputs['Vector']); nt.links.new(mp.outputs['Vector'], nz.inputs['Vector']); nt.links.new(nz.outputs[0], rp.inputs['Value'])
    i = b.inputs['Base Color']
    if i.is_linked:
        src = i.links[0].from_socket; v = nt.nodes.new('ShaderNodeVectorMath'); v.operation = 'SCALE'; nt.links.new(src, v.inputs[0]); nt.links.new(rp.outputs[0], v.inputs['Scale']); nt.links.new(v.outputs[0], i)
_mat0 = materials
def materials():
    _mat0()
    for k_, m_ in list(M.items()):
        try: mt_ = next(n for n in m_.node_tree.nodes if n.type == 'BSDF_PRINCIPLED')
        except Exception: continue
        if k_ in ['ant', 'brd', 'brl', 'brz', 'clip', 'cop', 'gld', 'gun', 'gun2', 'hex', 'pin', 'scl', 'slv', 'stl', 'stl2', 'tip']: brushed(m_, 0.7)
run(build_all, 'ken')
