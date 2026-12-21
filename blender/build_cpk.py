# COMPACT KILLER v2 - rebuilt from a levelled trace. 0.30 mm/px, muzzle U 62, bore V 199. Parts in cpk_parts.py. Old version: build_cpk_v1.py.
import os, math, random
import bpy, bmesh
from mathutils import Vector, Matrix
GID, ASSETS, GLB = 'cpk', 'assets_leg_cpk', 'cpk.glb'
_d = os.path.dirname(os.path.abspath(__file__))
exec(open(os.path.join(_d, 'leg_common.py'), encoding='utf8').read())
PX0, PY0, MMPX = 62, 199, 0.3
C0 = (-0.222, 0, -0.07)
def rel(dx, dy, dz): return (C0[0] + dx * 0.92, C0[1] + dy * 0.92, C0[2] + dz * 0.92)
SHOTS = {'side': (rel(0.0, 2.0, 0.0), C0), 'hero': (rel(1.0, 1.1, 0.3), C0),
         'q_front_hi': (rel(1.1, 0.9, 0.7), C0), 'q_rear_hi': (rel(-1.1, 0.9, 0.7), C0),
         'q_front_low': (rel(1.1, -1.0, -0.38), C0), 'q_rear_right': (rel(-1.1, -1.1, 0.38), C0),
         'front': (rel(2.0, 0.0, 0.0), C0), 'rear': (rel(-2.0, 0.0, 0.0), C0),
         'top': (rel(0.0, 0.001, 2.0), C0), 'under': (rel(0.0, 0.001, -2.0), C0),
         'zmid': ((-0.2, 0.34, 0.06), (-0.255, 0, -0.03)), 'zfront': ((0.06, 0.3, 0.06), (-0.1, 0, -0.005)), 'zrear': ((-0.3, 0.28, 0.06), (-0.36, 0, -0.01)), 'zscope': ((-0.2, 0.16, 0.12), (-0.33, 0, 0.02)), 'zdrum': ((-0.3, 0.36, -0.1), (-0.345, 0, -0.14))}
GROUPS = {'upper': ['Barrel', 'RecoilSlide', 'PlasmaTubes', 'PlasmaGalaxy'], 'lower': ['Frame', 'Trigger', 'Guard', 'SpinCore', 'Crystal'], 'attach': ['Grip', 'Mag', 'Sight', 'GlassSight', 'GlowReticle', 'GlowScreen']}
exec(open(os.path.join(_d, 'fcb_helpers.txt'), encoding='utf8').read())
exec(open(os.path.join(_d, 'leg_detail.py'), encoding='utf8').read())
_src = open(os.path.join(_d, 'form3d.py'), encoding='utf8').read()
_i = _src.index('def pocket'); _j = _src.index('def gear_badge')
exec(_src[_i:_j].replace('for k in range(8):', 'for k in range(2):').replace('t = k / 8', 't = k / 2'))
random.seed(10004)

def materials():
    base_materials()
    M['stl'] = wornH('hlj_stl', '#8a8c90', '#6e7074', metal=0.95, rough=0.3, wear='#c8cace', edge=1.6, scratch=1.0, dirt=0.7, pits=0.3, seed=96111)
    M['scl'] = wornH('hlj_eng', '#5e4618', '#76582a', metal=1.0, rough=0.36, wear='#e0c070', edge=1.8, scratch=0.8, dirt=1.1, pits=0.6, seed=96112)
    M['gld'] = wornH('hlj_gld', '#7e5e2a', '#6a4e22', metal=1.0, rough=0.36, wear='#e0c27a', edge=1.5, scratch=0.5, dirt=0.8, seed=96113)
    M['blk'] = wornH('hlj_cf', '#1a1a1c', '#2a2a2e', metal=0.4, rough=0.45, wear='#4a4a50', edge=1.0, scratch=0.4, dirt=0.5, seed=96114)
    M['grp'] = wornH('hlj_grp', '#202022', '#2c2c30', metal=0.2, rough=0.6, wear='#55565c', edge=1.0, dirt=0.6, seed=96115)
    M['sky'] = wornH('hlj_sky', '#101a3a', '#1c2a5a', metal=0.3, rough=0.3, wear='#4a5a9a', edge=0.6, patch=1.0, seed=96116)
    M['stl'] = wornH('hlj_ham', '#6a6e74', '#52565c', metal=0.9, rough=0.42, wear='#b8bcc2', edge=1.8, scratch=0.9, dirt=1.2, patch=1.4, pits=1.6, seed=96211)
    M['stl2'] = wornH('hlj_ham2', '#666a70', '#4e5258', metal=0.9, rough=0.46, wear='#a8acb2', edge=1.6, scratch=0.8, dirt=1.3, patch=1.2, pits=1.4, seed=96212)
    M['brz'] = wornH('hlj_brz', '#8a5a2c', '#6e4420', metal=1.0, rough=0.38, wear='#d09a5a', edge=1.6, scratch=0.8, dirt=1.0, seed=96213)
    M['gun2'] = wornH('hlj_gun', '#2a2b2e', '#37393d', metal=0.9, rough=0.4, wear='#8a8c90', edge=1.4, scratch=0.5, dirt=0.5, seed=97101)
    M['stl'] = wornH('hlj_std', '#4a4846', '#5a5652', metal=0.95, rough=0.36, wear='#b0aca4', edge=1.6, scratch=0.6, dirt=1.0, seed=97102)
    M['drk'] = wornH('hlj_drk', '#121213', '#1c1b1c', metal=0.6, rough=0.55, wear='#3a3836', edge=0.6, dirt=0.8, seed=97103)
    M['ant'] = wornH('hlj_ant', '#8c8274', '#6c6356', metal=1.0, rough=0.34, wear='#d8cdb8', edge=1.4, dirt=1.0, seed=97104)
    M['hex'] = wornH('hlj_hex', '#33363a', '#26282b', metal=0.85, rough=0.42, wear='#7a7e84', edge=1.0, seed=97105)
    M['crb'] = wornH('hlj_crb', '#19191b', '#2b2b2e', metal=0.35, rough=0.38, wear='#505056', edge=0.8, scratch=0.3, seed=97106)
    M['enm'] = wornH('hlj_enm', '#2c1458', '#3c2070', metal=0.4, rough=0.3, wear='#6a50a0', edge=0.5, seed=97107)
    M['slv'] = wornH('hlj_slv', '#b8bac4', '#8e90a0', metal=1.0, rough=0.2, wear='#f0f0f8', edge=1.0, seed=97108)
    M['lea'] = wornH('hlj_lea', '#33261a', '#241a12', metal=0.0, rough=0.68, wear='#6e5436', edge=1.6, scratch=1.0, dirt=0.9, patch=0.8, seed=97109)
    M['sem'] = M['drk']; M['gld'] = wornH('hlj_gold', '#b08a3c', '#8a6828', metal=1.0, rough=0.28, wear='#f0d088', edge=1.2, dirt=0.6, seed=97110)
    M['wd'] = wornH('hlj_wd', '#4a3020', '#36221a', metal=0.0, rough=0.62, wear='#7a5a40', edge=1.2, scratch=1.2, dirt=0.9, seed=96214)
    M['wd2'] = wornH('hlj_wd2', '#3a2418', '#2a1a12', metal=0.0, rough=0.66, wear='#6a4a32', edge=1.0, scratch=1.0, dirt=1.0, seed=96215)
    M['tar'] = M['blk']; M['slv'] = M['stl']; M['gun'] = M['stl']; M['eng'] = M['gld']; M['rb'] = M['grp']
    M['gld'] = wornH('hlj_brs', '#8a6a34', '#5c4420', metal=1.0, rough=0.34, wear='#dcbc78', edge=1.7, scratch=0.8, dirt=1.4, patch=1.0, pits=0.8, seed=100040)
    M['brd'] = wornH('hlj_brd', '#4a3616', '#33240e', metal=1.0, rough=0.5, wear='#8a6a34', edge=0.8, dirt=1.4, seed=100041)
    M['vio'] = wornH('hlj_vio', '#141126', '#1c1832', metal=0.7, rough=0.26, wear='#5c5480', edge=1.1, scratch=0.5, dirt=0.4, seed=100042)
    M['vi2'] = wornH('hlj_vi2', '#211b2e', '#2a2338', metal=0.6, rough=0.34, wear='#6e6488', edge=1.2, scratch=0.5, dirt=0.4, seed=100043)
    M['lac'] = wornH('hlj_lac', '#0e090d', '#171015', metal=0.4, rough=0.2, wear='#3a2c34', edge=0.6, scratch=0.3, dirt=0.3, seed=100044)
    M['lea'] = wornH('hlj_lea', '#0e0f11', '#15171a', metal=0.0, rough=0.6, wear='#3c4046', edge=1.0, scratch=0.5, dirt=0.4, seed=100045)
    M['pin'] = wornH('cpk_pin', '#7d8286', '#6b7074', metal=0.9, rough=0.32, wear='#c4c9cd', edge=0.5, scratch=0.3, dirt=0.3, patch=0, seed=100400)
    M['edg'] = wornH('cpk_edg', '#8f979f', '#7d858d', metal=0.8, rough=0.38, wear='#c2c9cf', edge=0.3, scratch=0.2, dirt=0.1, patch=0, seed=100401)
    M['dk'] = wornH('cpk_dk', '#1e2022', '#191b1d', metal=0.4, rough=0.55, wear='#565a5e', edge=0.4, scratch=0.2, dirt=0.4, patch=0.05, seed=100402)
    M['blk'] = wornH('cpk_blk', '#0e0f10', '#0b0c0d', metal=0.3, rough=0.6, wear='#303234', edge=0.3, scratch=0.1, dirt=0.2, patch=0, seed=100403)
    M['gun2'] = wornH('cpk_gun2', '#292929', '#222222', metal=0.9, rough=0.36, wear='#7b7a75', edge=0.6, scratch=0.4, dirt=0.4, patch=0.05, seed=100404)
    M['stl'] = wornH('cpk_stl', '#4d5257', '#42474c', metal=0.9, rough=0.34, wear='#a6acb2', edge=0.5, scratch=0.3, dirt=0.4, patch=0.03, seed=100405)
    M['wh'] = wornH('cpk_wh', '#d3d7d4', '#c6cac7', metal=0.0, rough=0.5, wear='#8d958f', edge=0.3, scratch=0.4, dirt=0.25, patch=0.1, seed=100406)
    M['gy'] = wornH('cpk_gy', '#3b3f43', '#34383c', metal=0.6, rough=0.44, wear='#858b90', edge=0.45, scratch=0.3, dirt=0.35, patch=0.04, seed=100407)
    M['gy2'] = wornH('cpk_gy2', '#2c2a32', '#222028', metal=0.7, rough=0.42, wear='#6a6672', edge=0.4, scratch=0.3, dirt=0.4, patch=0.05, seed=100408)
    M['gy3'] = wornH('cpk_gy3', '#57535e', '#484450', metal=0.8, rough=0.38, wear='#a09ca8', edge=0.4, scratch=0.3, dirt=0.4, patch=0.04, seed=100409)
    M['cop'] = wornH('cpk_cop', '#6b4a36', '#593c2b', metal=0.9, rough=0.36, wear='#b98a68', edge=0.5, scratch=0.3, dirt=0.35, patch=0.04, seed=100410)
    M['rub'] = wornH('cpk_rub', '#2b2d2f', '#25272a', metal=0.0, rough=0.72, wear='#55595c', edge=0.4, scratch=0.2, dirt=0.4, patch=0.03, seed=100411)
    M['cfb'] = wornH('cpk_cfb', '#202024', '#18181c', metal=0.2, rough=0.35, wear='#505058', edge=0.15, scratch=0.15, dirt=0.2, patch=0, seed=100412)
    M['cfs'] = wornH('cpk_cfs', '#202024', '#18181c', metal=0.2, rough=0.35, wear='#505058', edge=0.15, scratch=0.15, dirt=0.2, patch=0, seed=100413)
    M['plq'] = wornH('cpk_plq', '#202024', '#18181c', metal=0.2, rough=0.35, wear='#505058', edge=0.15, scratch=0.15, dirt=0.2, patch=0, seed=100414)
    M['pls'] = wornH('cpk_pls', '#202024', '#18181c', metal=0.2, rough=0.35, wear='#505058', edge=0.15, scratch=0.15, dirt=0.2, patch=0, seed=100415)
    M['plt'] = wornH('cpk_plt', '#202024', '#18181c', metal=0.2, rough=0.35, wear='#505058', edge=0.15, scratch=0.15, dirt=0.2, patch=0, seed=100416)
    M['amb'] = wornH('cpk_amb', '#202024', '#18181c', metal=0.2, rough=0.35, wear='#505058', edge=0.15, scratch=0.15, dirt=0.2, patch=0, seed=100417)
    M['blu'] = wornH('cpk_blu', '#202024', '#18181c', metal=0.2, rough=0.35, wear='#505058', edge=0.15, scratch=0.15, dirt=0.2, patch=0, seed=100418)
    M['swl'] = wornH('cpk_swl', '#202024', '#18181c', metal=0.2, rough=0.35, wear='#505058', edge=0.15, scratch=0.15, dirt=0.2, patch=0, seed=100419)
    M['gld'] = wornH('cpk_gld', '#b39a6a', '#988050', metal=0.95, rough=0.3, wear='#ecdcb4', edge=0.2, scratch=0.15, dirt=0.3, patch=0.02, seed=100420)
    M['gdm'] = wornH('cpk_gdm', '#4a3618', '#3a2a12', metal=0.8, rough=0.5, wear='#7a5c30', edge=0.1, scratch=0.1, dirt=0.3, patch=0, seed=100421)
    M['lil'] = wornH('cpk_lil', '#77727e', '#66616e', metal=0.92, rough=0.3, wear='#c8c2d0', edge=0.4, scratch=0.3, dirt=0.35, patch=0.03, seed=100422)
    M['drk'] = wornH('cpk_drk', '#08070a', '#050506', metal=0.3, rough=0.5, wear='#26242a', edge=0.1, scratch=0.1, dirt=0.2, patch=0, seed=100423)
    M['vio'] = wornH('cpk_vio', '#281848', '#1c1036', metal=0.8, rough=0.3, wear='#6a52a0', edge=0.2, scratch=0.2, dirt=0.2, patch=0, seed=100424)
    M['cry'] = wornH('cpk_cry', '#8d7cc0', '#7462ac', metal=0.1, rough=0.14, wear='#d4c8f4', edge=0.1, scratch=0.1, dirt=0.1, patch=0, seed=100425)
    M['scn'] = wornH('cpk_scn', '#14111f', '#0f0c18', metal=0.1, rough=0.25, wear='#2c2640', edge=0.02, scratch=0.02, dirt=0.05, patch=0, seed=100426)
    M['amd'] = wornH('cpk_amd', '#3a1c0a', '#281206', metal=0.2, rough=0.3, wear='#7a4420', edge=0.05, scratch=0.05, dirt=0.1, patch=0, seed=100427)
    M['gd2'] = M['gy2']
    energy('lens', '#cdbcff', 0.1); energy('vg', '#ff4a30', 1.8); energy('cy', '#7fd8d8', 1.0); energy('tp', '#ff5a40', 2.4); energy('hot', '#8a5cf0', 1.6); energy('sta', '#f0e4ff', 3.0)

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

exec(open(os.path.join(_d, 'cpk_parts.py'), encoding='utf8').read())
run(build_all, 'cpk')
