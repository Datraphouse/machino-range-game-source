# SLEEPING JOE - Mythic void sniper rifle: twin-window muzzle brake, walnut + engraved steel forend with crescent marks and violet glow line, barrel band, ribbed bolt, filigree receiver with void port, scope with spinning brass cage over a void core + two side cells, brass rangefinder, ring trigger guard, walnut grip, skeleton stock with walnut cheek riser and folding butt plate. Ref 'Sleeping Joe Ref.jpg' left profile (mirrored), refs/myth/slj_g0-3 (x3 grid), top view sljtop_g0/1. 0.38 mm/px, bore V 240. Widths set by the width rule (wider than the ref's top view).
import os, math, random
from mathutils import Vector
GID, ASSETS, GLB = 'slj', 'assets_leg_slj', 'slj.glb'
_d = os.path.dirname(os.path.abspath(__file__))
exec(open(os.path.join(_d, 'leg_common.py'), encoding='utf8').read())
PX0, PY0, MMPX = 12, 240, 0.38
C0 = (-0.53, 0, -0.015)
def rel(dx, dy, dz): return (C0[0] + dx * 1.3, C0[1] + dy * 1.3, C0[2] + dz * 1.3)
SHOTS = {'side': (rel(0.0, 2.0, 0.0), C0), 'hero': (rel(1.1, 1.3, 0.45), C0),
         'q_front_hi': (rel(1.1, 0.9, 0.7), C0), 'q_rear_hi': (rel(-1.1, 0.9, 0.7), C0),
         'q_front_low': (rel(1.1, -1.0, -0.38), C0), 'q_rear_right': (rel(-1.1, -1.1, 0.38), C0),
         'front': (rel(2.0, 0.0, 0.0), C0), 'rear': (rel(-2.0, 0.0, 0.0), C0),
         'top': (rel(0.0, 0.001, 2.0), C0), 'under': (rel(0.0, 0.001, -2.0), C0)}
GROUPS = {'upper': ['Receiver', 'Optic', 'SpinCoil', 'PulseCore', 'RecoilBolt'], 'lower': ['Fore', 'Barrel', 'Mag', 'Trigger', 'Lower'], 'attach': ['Stock', 'Grip']}
exec(open(os.path.join(_d, 'fcb_helpers.txt'), encoding='utf8').read())
_src = open(os.path.join(_d, 'form3d.py'), encoding='utf8').read()
_i = _src.index('def tube_path'); _j = _src.index('def gear_badge')
exec(_src[_i:_j].replace('for k in range(8):', 'for k in range(3):').replace('t = k / 8', 't = k / 3'))
BZ = 240

def carbon_weave(m, light='#2a2f3a', scale=420.0):
    nt = m.node_tree; bs = next(n for n in nt.nodes if n.type == 'BSDF_PRINCIPLED')
    tc = nt.nodes.new('ShaderNodeTexCoord'); ck = nt.nodes.new('ShaderNodeTexChecker'); ck.inputs['Scale'].default_value = scale
    nt.links.new(tc.outputs['Object'], ck.inputs['Vector'])
    ck.inputs['Color1'].default_value = (0, 0, 0, 1); ck.inputs['Color2'].default_value = (1, 1, 1, 1)
    src = bs.inputs['Base Color'].links[0].from_socket if bs.inputs['Base Color'].links else None
    mx = nt.nodes.new('ShaderNodeMix'); mx.data_type = 'RGBA'; mx.blend_type = 'MIX'; nt.links.new(ck.outputs['Fac'], mx.inputs[0])
    if src: nt.links.new(src, mx.inputs[6])
    else: mx.inputs[6].default_value = bs.inputs['Base Color'].default_value
    h = light.lstrip('#'); c = [((int(h[i:i + 2], 16) / 255) ** 2.2) for i in (0, 2, 4)]
    mx.inputs[7].default_value = (*c, 1); nt.links.new(mx.outputs[2], bs.inputs['Base Color'])
    return m

def wood_grain(m, dark, scale=3.0):
    """walnut grain: distorted wave bands running along the gun (object space) mixed into the worn base colour"""
    nt = m.node_tree; bs = next(n for n in nt.nodes if n.type == 'BSDF_PRINCIPLED')
    tc = nt.nodes.new('ShaderNodeTexCoord'); mp = nt.nodes.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value = (0.12, 1.0, 1.0)
    nt.links.new(tc.outputs['Object'], mp.inputs['Vector'])
    wv = nt.nodes.new('ShaderNodeTexWave'); wv.wave_type = 'BANDS'; wv.bands_direction = 'Z'
    wv.inputs['Scale'].default_value = scale; wv.inputs['Distortion'].default_value = 12.0; wv.inputs['Detail'].default_value = 4.0; wv.inputs['Detail Scale'].default_value = 1.5
    nt.links.new(mp.outputs['Vector'], wv.inputs['Vector'])
    rp = nt.nodes.new('ShaderNodeValToRGB'); rp.color_ramp.elements[0].position = 0.35; rp.color_ramp.elements[1].position = 0.85
    nt.links.new(wv.outputs['Fac'], rp.inputs['Fac'])
    src = bs.inputs['Base Color'].links[0].from_socket if bs.inputs['Base Color'].links else None
    mx = nt.nodes.new('ShaderNodeMix'); mx.data_type = 'RGBA'; mx.blend_type = 'MULTIPLY'; nt.links.new(rp.outputs['Color'], mx.inputs[0])
    mx.inputs[0].default_value = 0.6
    if src: nt.links.new(src, mx.inputs[6])
    else: mx.inputs[6].default_value = bs.inputs['Base Color'].default_value
    h = dark.lstrip('#'); c = [((int(h[i:i + 2], 16) / 255) ** 2.2) for i in (0, 2, 4)]
    mx.inputs[7].default_value = (*c, 1); nt.links.new(mx.outputs[2], bs.inputs['Base Color'])
    return m

def materials():
    base_materials()
    M['gm'] = wornH('slj_gm', '#4e5054', '#3c3e42', metal=1.0, rough=0.3, wear='#a8aab0', edge=0.8, scratch=0.6, dirt=0.55, seed=23101)
    M['sil'] = wornH('slj_sil', '#8e9094', '#76787c', metal=1.0, rough=0.26, wear='#d8d8dc', edge=0.6, scratch=0.5, dirt=0.6, seed=23102)
    M['blk'] = wornH('slj_blk', '#1e1f22', '#161719', metal=0.9, rough=0.4, wear='#5a5c62', edge=0.6, scratch=0.4, dirt=0.4, seed=23103)
    M['gold'] = wornH('slj_gold', '#c8a258', '#a07e3c', metal=1.0, rough=0.24, wear='#f0dcaa', edge=0.5, dirt=0.35, seed=23104)
    M['brz'] = wornH('slj_brz', '#9a7438', '#7a5a2a', metal=1.0, rough=0.3, wear='#e0c088', edge=0.7, scratch=0.5, dirt=0.5, seed=23105)
    M['rub'] = wornH('slj_rub', '#1a1a1c', '#121214', metal=0.0, rough=0.75, wear='#404248', edge=0.5, dirt=0.4, seed=23106)
    M['wood'] = wood_grain(wornH('slj_wood', '#6a3420', '#5a2a18', metal=0.0, rough=0.38, wear='#9a5a38', edge=0.5, scratch=0.3, dirt=0.4, seed=23107), '#9a7058', 70.0)
    M['lgl'] = wornH('slj_lgl', '#2a1c4a', '#20143a', metal=0.5, rough=0.1, wear='#6a50a0', edge=0.2, seed=23108)
    energy('void', '#6a48ff', 2.0)
    energy('core', '#8a7aff', 2.2)
    energy('lens', '#2a8a7a', 1.2)

GL = []; GP = []
def J(name, parts):
    keep = []
    for o in parts:
        if o is None: continue
        m = o.data.materials[0] if o.data.materials else None
        (GL if m == M['lens'] else GP if m in (M['void'], M['core']) else keep).append(o)
    return join(name, keep)
def PL(pts, sgn, d, m, t=1.8, ch=0.7): return mat(bevel(cprism('pl', cp(pts, 3), t, ch, sgn * d), 0.15, 1), m)
def wire(pts, y, m, r=0.7, n=4): return mat(tube_path('w', [Vector((X(x), y, Z(py))) for x, py in pts], r, m, n), m)
def scr(x, y, sgn, a, b, r=2.0, m=None): return mat(bevel(cyl('sc', P(x, y), r, *yy(sgn, a, b), 'Y', 10), 0.3, 1), m or M['sil'])
def ring(x0, x1, r, m, z=BZ, seg=32, lip=1.0, r0=0.0):
    return mat(bevel(plathe('rg', [(X(x0), r0), (X(x0), r - lip), (X(x0) - lip, r), (X(x1) + lip, r), (X(x1), r - lip), (X(x1), r0)], seg, Z(z)), 0.3, 1), m)
def pill(x0, x1, y, h, sgn, d, m=None):
    return mat(gbox('GlowPill', X(x1), X(x0), sgn * d, sgn * (d + 1.2), Z(y + h), Z(y - h)), m or M['void'])

def scroll(x0, x1, ymid, amp, y, seed, r=0.5, m=None, n=3, curls=True):
    """engraved acanthus scroll: wavy stem + spiral curls (own design)"""
    R = random.Random(seed); out = []; pts = []
    for i in range(11):
        x = x0 + (x1 - x0) * i / 10; pts.append((x, ymid + amp * math.sin(i * 1.4 + seed)))
    out.append(wire(pts, y, m or M['sil'], r, n))
    for i in (range(1, 10, 2) if curls else ()):
        x, py = pts[i]; s = R.choice((-1, 1)); c = []
        for k in range(6):
            a = k / 5 * 4.4; rr = 6 * (1 - k / 7); c.append((x + rr * math.cos(a), py + s * rr * math.sin(a)))
        out.append(wire(c, y, m or M['sil'], r * 0.75, n))
    return out

def text_plate(txt, ux, vy, size_px, sgn, d, m, ext=0.25):
    cu = bpy.data.curves.new('tx', 'FONT'); cu.body = txt; cu.size = size_px * MMPX; cu.extrude = ext; cu.align_x = 'CENTER'; cu.align_y = 'CENTER'
    ob = bpy.data.objects.new('tx', cu); bpy.context.scene.collection.objects.link(ob)
    ob.rotation_euler = (math.pi / 2, 0, math.pi if sgn > 0 else 0); ob.location = (X(ux), sgn * d, Z(vy))
    dg = bpy.context.evaluated_depsgraph_get(); me = bpy.data.meshes.new_from_object(ob.evaluated_get(dg)); me.transform(ob.matrix_world)
    bpy.data.objects.remove(ob); bpy.data.curves.remove(cu)
    o = bpy.data.objects.new('tx', me); bpy.context.scene.collection.objects.link(o)
    return mat(o, m)

def EYE(cx, cy, a, b, n=10):
    return [(cx - a + 2 * a * k / n, cy - b * math.sin(math.pi * k / n) ** 0.8) for k in range(n + 1)] + [(cx + a - 2 * a * k / n, cy + b * math.sin(math.pi * k / n) ** 0.8) for k in range(1, n)]

def engrave(x0, y0, x1, y1, sgn, d, seed, rows=None, r=0.38, m=None, border=True):
    """dense engraved fill: stacked scroll rows with curls between two border lines (own pattern)"""
    out = []; rows = rows or max(1, int((y1 - y0) / 16))
    for k in range(rows):
        yc = y0 + (y1 - y0) * (k + 0.5) / rows
        out += scroll(x0 + 3, x1 - 3, yc, min(4.0, (y1 - y0) / rows * 0.3), sgn * d, seed + k * 7, r, m, 3, True)
    if border: out.append(wire([(x0, y0), (x1, y0)], sgn * d, m or M['sil'], r * 1.1, 3)); out.append(wire([(x0, y1), (x1, y1)], sgn * d, m or M['sil'], r * 1.1, 3))
    return out

def frame(pts, inner, sgn, d, m, t=1.0):
    fr = cprism('fr', cp(pts, 2), t, 0.3, sgn * d); cut(fr, cprism('fh', cp(inner, 2), t + 2.0, 0.3, sgn * d))
    return mat(bevel(fr, 0.15, 1), m)


# ------------------------------------------------------------------ small helpers
def loftx(name, xs, top, bot, hw, ct, cb, crown=0.7, sh=0.5):
    """multi-station oloft: xs in px, top/bot/hw are functions of px (or constants)"""
    f = lambda v, x: v(x) if callable(v) else v
    return oloft(name, [(X(x), Z(f(top, x)), Z(f(bot, x)), f(hw, x), ct, cb) for x in xs], crown=crown, sh=sh)

def lerp(pts):
    """piecewise-linear function from [(px, value), ...]"""
    def g(x):
        if x <= pts[0][0]: return pts[0][1]
        for (a, va), (b, vb) in zip(pts, pts[1:]):
            if x <= b: return va + (vb - va) * (x - a) / (b - a)
        return pts[-1][1]
    return g

def zcut(x0, x1, y0, y1, ztop_px, depth):
    """box cutter coming down from the top surface (for slots seen from above)"""
    return gbox('zc', X(x1), X(x0), y0, y1, Z(ztop_px) - depth, Z(ztop_px) + 20.0)

def stadium_z(x0, x1, w, ztop_px, depth):
    r = w / 2.0; xa, xb = X(x0) - r, X(x1) + r
    cs = [gbox('sz', xb, xa, -r, r, Z(ztop_px) - depth, Z(ztop_px) + 20.0)]
    for xc in (xa, xb): cs.append(cyl('szc', (xc, 0.0), r, Z(ztop_px) - depth, Z(ztop_px) + 20.0, 'Z', 16))
    return cs

def crescent(cx, cy, r, sgn, d, m=None):
    """engraved crescent moon (the ref's moon marks on the forend)"""
    pts = [(cx + r * math.cos(math.radians(a)), cy - r * math.sin(math.radians(a))) for a in range(40, 330, 15)]
    pts += [(cx + 0.38 * r + 0.78 * r * math.cos(math.radians(a)), cy - 0.78 * r * math.sin(math.radians(a))) for a in range(300, 50, -15)]
    return mat(bevel(cprism('cs', cp(pts, 0.2), 0.7, 0.25, sgn * d), 0.1, 1), m or M['gold'])

def spiral(cx, cy, r, sgn, d, seed, m=None, w=0.45):
    """filigree curl: a 1.6-turn spiral with a tail (own pattern)"""
    R = random.Random(seed); s = R.choice((-1, 1)); a0 = R.random() * 6.28; pts = []
    for k in range(22):
        t = k / 21; ang = a0 + s * t * 10.0; rr = r * (1 - 0.8 * t)
        pts.append((cx + rr * math.cos(ang), cy + rr * math.sin(ang)))
    tail = [(cx + r * math.cos(a0) + j * 0.35 * r * math.cos(a0 - s * 1.2), cy + r * math.sin(a0) + j * 0.35 * r * math.sin(a0 - s * 1.2)) for j in range(4)]
    return [wire(list(reversed(tail)) + pts, sgn * d, m or M['gold'], w, 3)]

def filigree(x0, y0, x1, y1, sgn, d, seed, step=26, m=None):
    """fill a panel with spaced curls + small knots"""
    out = []; R = random.Random(seed); j = 0
    nx = max(1, int((x1 - x0) / step)); ny = max(1, int((y1 - y0) / step))
    for i in range(nx):
        for k in range(ny):
            cx = x0 + (i + 0.5) * (x1 - x0) / nx + R.uniform(-2, 2); cy = y0 + (k + 0.5) * (y1 - y0) / ny + R.uniform(-2, 2)
            out += spiral(cx, cy, step * 0.42, sgn, d, seed + j, m); j += 1
    return out

def topvine(x0, x1, amp, z, seed, m=None, r=0.55):
    """gold vine engraved along the top surface (XY plane) with curls"""
    out = []; pts = []
    for i in range(17):
        x = x0 + (x1 - x0) * i / 16; pts.append(Vector((X(x), amp * math.sin(i * 1.3 + seed), z)))
    out.append(mat(tube_path('tv', pts, r, m or M['gold'], 3), m or M['gold']))
    for i in range(1, 16, 3):
        x = x0 + (x1 - x0) * i / 16; y0 = amp * math.sin(i * 1.3 + seed); c = []
        for k in range(8):
            a = k / 7 * 4.0; rr = 2.6 * (1 - k / 9); c.append(Vector((X(x) + rr * math.cos(a), y0 + (1 if i % 2 else -1) * rr * math.sin(a), z)))
        out.append(mat(tube_path('tc', c, r * 0.8, m or M['gold'], 3), m or M['gold']))
    return out

def oval_frame(cx, cy, a, b, y, m, r=0.5):
    return wire([(cx + a * math.cos(t / 24 * 2 * math.pi), cy + b * math.sin(t / 24 * 2 * math.pi)) for t in range(25)], y, m, r, 3)

def flourish(cx, cy, s, sgn, d, seed, m=None):
    """gold filigree knot: two mirrored scroll curls + a small leaf (own pattern)"""
    out = []
    for mir in (-1, 1):
        pts = []
        for k in range(14):
            t = k / 13; ang = t * 5.2; rr = s * (1.0 - 0.7 * t)
            pts.append((cx + mir * (s * 0.4 + rr * math.cos(ang)), cy - rr * math.sin(ang) * 0.8))
        out.append(wire(pts, sgn * d, m or M['gold'], 0.45, 3))
    out.append(wire([(cx - s * 1.4, cy + s * 0.5), (cx, cy + s * 0.15), (cx + s * 1.4, cy + s * 0.5)], sgn * d, m or M['gold'], 0.45, 3))
    return out

# ------------------------------------------------------------------ muzzle brake + barrel + gas rod
def build_barrel():
    p = []
    top = lerp([(12, 201), (22, 192), (206, 192), (214, 197), (250, 210)]); bot = lerp([(12, 282), (22, 291), (206, 291), (214, 287), (250, 270)])
    hw = lerp([(12, 17.0), (22, 21.0), (206, 21.0), (214, 19.0), (250, 14.0)])
    b = loftx('Barrel', [12, 22, 206, 214, 250], top, bot, hw, 4, 4, crown=0.85)
    cutters = [plathe('bo', [(X(-4), 0), (X(-4), 7.0), (X(250), 7.0), (X(250), 0)], 20, Z(BZ))]
    for (a, c) in ((40, 100), (122, 182)):
        cutters.append(cprism('sw', cp(rrect(a, 221, c, 263, 9), 1.0), 40.0, 0.8))
        cutters += stadium_z(a + 10, c - 10, 20.0, 192, 60.0)
    cut(b, *cutters)
    p.append(mat(bevel(b, 0.6, 1), M['gm']))
    p.append(mat(bevel(loftx('bb', [100, 104, 120, 124], lambda x: 189 if 104 <= x <= 120 else 191, lambda x: 294 if 104 <= x <= 120 else 292, lambda x: 22.2 if 104 <= x <= 120 else 21.4, 3, 3, crown=0.85), 0.3, 1), M['gm']))
    face = plathe('mf', [(X(10), 7.0), (X(10), 11.0), (X(13), 12.5), (X(13), 7.0)], 24, Z(BZ))
    p.append(mat(bevel(face, 0.3, 1), M['blk']))
    for sgn in (1, -1):
        for x in (30, 112, 194): p.append(scr(x, 210, sgn, 19.0, 22.4, 1.8, M['sil']))
    # barrel tube (runs under the forend to the receiver) + collar
    p.append(mat(bevel(plathe('bt', [(X(240), 0), (X(240), 15.0), (X(262), 15.0), (X(264), 12.0), (X(1560), 12.0), (X(1560), 0)], 28, Z(BZ)), 0.4, 1), M['gm']))
    for x in (276, 300, 324): p.append(ring(x, x + 6, 12.6, M['blk'], lip=0.4))
    # gas rod over the barrel + its clamp
    p.append(mat(bevel(plathe('gr', [(X(226), 0), (X(226), 3.4), (X(232), 4.2), (X(392), 4.2), (X(392), 0)], 14, Z(224)), 0.2, 1), M['sil']))
    p.append(mat(bevel(cprism('gc', cp(rrect(214, 214, 238, 252, 4), 1.2), 9.0, 2.0), 0.3, 1), M['gm']))
    return J('Barrel', p)

# ------------------------------------------------------------------ front cap, forend (metal channel + walnut), barrel band
FTOP = 197
WBOT = lerp([(380, 300), (640, 318), (1000, 320), (1200, 324), (1300, 336), (1360, 358), (1420, 372), (1480, 372)])
def build_fore():
    p = []
    # front cap block with the round lightening hole
    top = lerp([(340, 204), (380, 200), (520, 197)]); bot = lerp([(340, 250), (379, 252), (381, 300), (440, 305), (452, 338), (520, 340)])
    hw = lerp([(340, 20.0), (380, 27.0), (460, 27.0), (470, 24.0), (520, 24.0)])
    fc = loftx('fc', [340, 379, 381, 440, 452, 460, 470, 520], top, bot, hw, 5, 5, crown=0.8)
    cut(fc, cyl('fh', P(478, 314), 12 * MMPX, -60, 60, 'Y', 24))
    p.append(mat(bevel(fc, 0.5, 1), M['gm']))
    p.append(mat(bevel(cprism('fs', cp([(420, 199), (430, 186), (456, 186), (464, 199)], 2), 5.0, 1.5), 0.3, 1), M['gm']))   # front sight blade base
    # upper metal channel
    xs = [480, 500, 1480, 1500]
    ch = loftx('Fore', xs, FTOP, 262, lambda x: 29.0 if 500 <= x <= 1480 else 27.0, 7, 2, crown=0.72)
    cuts = []
    for (a, c) in ((935, 1025), (1100, 1185), (1220, 1305), (1340, 1415)): cuts += stadium_z(a, c, 9.0, FTOP, 3.2)
    cut(ch, *cuts)
    pocket(ch, rrect(500, 207, 1480, 253, 6), 29.0, depth=1.4, sides=(1, -1), ch=0.5)
    p.append(mat(ch, M['gm']))
    for (a, c) in ((935, 1025), (1100, 1185), (1220, 1305), (1340, 1415)):
        p.append(mat(tube_path('ov', [Vector((X((a + c) / 2) + ((c - a) / 2 * MMPX + 7.5) * math.cos(t / 24 * 2 * math.pi), 8.5 * math.sin(t / 24 * 2 * math.pi), Z(FTOP) + 0.1)) for t in range(25)], 0.75, M['gold'], 3), M['gold']))
    p += topvine(520, 900, 6.0, Z(FTOP) + 0.1, 1); p += topvine(1420, 1490, 4.0, Z(FTOP) + 0.1, 2)
    for (a, c) in ((935, 1025), (1100, 1185), (1220, 1305), (1340, 1415)):
        for sgn in (1, -1): p.append(mat(tube_path('tl', [Vector((X(a + (c - a) * k / 10), sgn * (10.5 + 1.6 * math.sin(k * 1.2)), Z(FTOP) + 0.1)) for k in range(11)], 0.5, M['gold'], 3), M['gold']))
    for x in (1060, 1202, 1322):
        for sgn in (1, -1): p.append(mat(bevel(cyl('tk', (X(x), sgn * 4.0), 2.2, Z(FTOP) - 1.6, Z(FTOP) + 0.8, 'Z', 8), 0.2, 1), M['gold']))
    for sgn in (1, -1):
        p.append(wire([(502, 208), (1478, 208)], sgn * 28.0, M['gold'], 0.55, 3)); p.append(wire([(502, 252), (1478, 252)], sgn * 28.0, M['gold'], 0.55, 3))
        for x in (830, 940, 1262): p.append(crescent(x, 229, 10, sgn, 28.0))
        for x in (885, 1100): p.append(mat(bevel(cyl('dt', P(x, 229), 1.6, *yy(sgn, 27.0, 28.6), 'Y', 8), 0.2, 1), M['gold']))
        p += flourish(545, 230, 11, sgn, 28.0, 3); p += flourish(1440, 230, 11, sgn, 28.0, 5)
        p += scroll(1380, 1478, 222, 3.0, sgn * 28.0, 41, 0.45, M['gold'])
        p += scroll(560, 640, 238, 3.0, sgn * 28.0, 43, 0.45, M['gold'])
        p.append(PL(rrect(960, 262, 1066, 273, 4), sgn, 29.6, M['sil'], 1.6, 0.6))                      # take-down latch bar
        p.append(mat(bevel(cyl('ls', P(1066, 267), 3.4, *yy(sgn, 28.5, 32.0), 'Y', 12), 0.3, 1), M['sil']))
    # walnut lower forend
    wxs = [380, 420, 640, 1000, 1200, 1300, 1340, 1360, 1400, 1420, 1480]
    w = loftx('wd', wxs, 258, WBOT, lambda x: 30.2 if x > 400 else 26.0, 2, 9, crown=1.0, sh=0.35)
    p.append(mat(bevel(w, 0.4, 1), M['wood']))
    for sgn in (1, -1):
        p.append(PL(rrect(405, 297, 995, 318, 10), sgn, 30.4, M['gm'], 1.4, 0.5))                          # lower steel strip
        p.append(PL(rrect(422, 304, 978, 311, 3), sgn, 31.6, M['blk'], 0.6, 0.2))
        # sling swivel: stud + flat ring
        p.append(mat(bevel(cyl('ss', P(895, 268), 3.6, *yy(sgn, 29.0, 35.5), 'Y', 14), 0.4, 1), M['sil']))
        p.append(mat(tube_path('sr', [Vector((X(895) + 8.2 * math.sin(t / 24 * 2 * math.pi), sgn * 34.0, Z(290) + 8.2 * math.cos(t / 24 * 2 * math.pi))) for t in range(25)], 1.7, M['sil'], 6), M['sil']))
        # violet glow line along the walnut, curving down at the rear
        gl = [(1085, 284), (1200, 283), (1300, 282), (1385, 284), (1410, 292), (1428, 315), (1442, 345), (1452, 368)]
        GP.append(mat(tube_path('gl', [Vector((X(x), sgn * (30.0 + 0.4), Z(y))) for x, y in gl], 1.1, M['void'], 6), M['void']))
    # barrel band with lips and a cross screw
    bxs = [1478, 1488, 1489, 1534, 1535, 1545]
    bhw = lambda x: 33.5 if (x <= 1488 or x >= 1535) else 32.6
    band = loftx('band', bxs, lambda x: 192 if (x <= 1488 or x >= 1535) else 194, lambda x: 377 if (x <= 1488 or x >= 1535) else 375, bhw, 6, 6, crown=0.85)
    p.append(mat(bevel(band, 0.4, 1), M['sil']))
    for sgn in (1, -1):
        p.append(scr(1512, 340, sgn, 31.0, 34.6, 3.0, M['brz']))
        GP.append(mat(gbox('gb', X(1520), X(1497), sgn * 33.0, sgn * 34.0, Z(306), Z(314)), M['void']))
    return J('Fore', p)

# ------------------------------------------------------------------ receiver (engraved), side port, neck
RTOP = lerp([(1545, 255), (1600, 250), (1700, 213), (1960, 214), (2010, 222), (2075, 252)])
RBOT = lerp([(1545, 372), (1600, 375), (1828, 375), (1832, 345), (1960, 345), (2010, 330), (2075, 300)])
RHW = lerp([(1545, 28.0), (1600, 31.0), (1700, 33.0), (1960, 33.0), (2010, 28.0), (2075, 21.0)])
def build_receiver():
    p = []
    xs = [1545, 1600, 1700, 1828, 1832, 1960, 2010, 2075]
    r = loftx('Receiver', xs, RTOP, RBOT, RHW, 7, 6, crown=0.72)
    pocket(r, rrect(1608, 262, 1700, 368, 8), 31.0, depth=1.6, sides=(1, -1), ch=0.5)
    pocket(r, rrect(1712, 292, 1825, 365, 8), 33.0, depth=1.6, sides=(1, -1), ch=0.5)
    p.append(mat(r, M['gm']))
    for sgn in (1, -1):
        p += filigree(1614, 268, 1694, 362, sgn, 29.8, 61 + 50 * (sgn > 0), 24)
        p += filigree(1718, 298, 1819, 359, sgn, 31.8, 67 + 50 * (sgn > 0), 24)
        p.append(frame(rrect(1606, 260, 1702, 370, 9), rrect(1610, 264, 1698, 366, 7), sgn, 31.0, M['gold'], 0.8))
        p.append(frame(rrect(1710, 290, 1827, 367, 9), rrect(1714, 294, 1823, 363, 7), sgn, 33.0, M['gold'], 0.8))
        # side energy port: brass bezel + violet lens
        p.append(mat(bevel(cyl('pb', P(1828, 266), 9.5, *yy(sgn, 31.5, 35.6), 'Y', 28), 0.6, 1), M['brz']))
        p.append(mat(bevel(cyl('pb2', P(1828, 266), 7.0, *yy(sgn, 35.0, 36.4), 'Y', 24), 0.3, 1), M['gm']))
        GP.append(mat(cyl('pl', P(1828, 266), 5.4, *yy(sgn, 35.8, 36.8), 'Y', 20), M['core']))
        # brass oval name bar + engraved lettering strip
        p.append(PL(rrect(1912, 262, 2002, 292, 14), sgn, 32.8, M['brz'], 1.6, 0.7))
        p.append(PL(rrect(1922, 270, 1992, 284, 7), sgn, 34.2, M['gm'], 0.6, 0.3))
        p.append(text_plate('OCRAT·UGUD', 1712, 356, 13, sgn, 33.2, M['gold'], 0.3)) if False else None
        p += filigree(1838, 298, 1958, 340, sgn, 33.0, 71 + 50 * (sgn > 0), 22)
        p += filigree(1600, 230, 1700, 256, sgn, 0.0, 0, 999) if False else []
        for (x, y) in ((1612, 262), (1712, 240), (1950, 240), (2000, 322)): p.append(scr(x, y, sgn, 26.0, 33.8, 2.2, M['brz']))
        for k in range(5): p.append(mat(bevel(cyl('rv', P(1715 + k * 22, 280), 1.4, *yy(sgn, 31.0, 33.8), 'Y', 8), 0.2, 1), M['gold']))
    # receiver top rail strip under the scope + neck to the stock (ringed tube)
    p.append(mat(bevel(cprism('rr', cp(rrect(1700, 206, 1960, 215, 3), 1.5), 13.0, 2.5), 0.3, 1), M['gm']))
    p.append(mat(bevel(plathe('nk', [(X(2060), 0), (X(2060), 16.0), (X(2140), 16.0), (X(2140), 0)], 28, Z(277)), 0.4, 1), M['gm']))
    for x in (2080, 2100, 2120): p.append(ring(x, x + 8, 17.4, M['sil'], z=277, lip=0.5))
    return J('Receiver', p)

def build_bolt():
    """ribbed bolt cylinder on the receiver front (racks back on every shot)"""
    p = [mat(bevel(plathe('RecoilBolt', [(X(1545), 0), (X(1545), 11.0), (X(1550), 13.0), (X(1700), 13.0), (X(1706), 11.0), (X(1706), 0)], 28, Z(226)), 0.4, 1), M['sil'])]
    for k in range(9): p.append(mat(plathe('rb', [(X(1565 + k * 15), 12.0), (X(1565 + k * 15), 13.7), (X(1572 + k * 15), 13.7), (X(1572 + k * 15), 12.0)], 28, Z(226)), M['gm']))
    p.append(mat(bevel(plathe('rbc', [(X(1540), 0), (X(1540), 8.0), (X(1546), 8.0), (X(1546), 0)], 20, Z(226)), 0.3, 1), M['brz']))
    return join('RecoilBolt', p)

# ------------------------------------------------------------------ scope, energy core, cells, rangefinder
SZ = 125
def build_optic():
    p = []
    prof = [(1638, 0), (1638, 14.0), (1642, 17.4), (1696, 17.4), (1700, 16.2), (1742, 16.2), (1748, 12.0), (1752, 9.6), (2096, 9.6), (2100, 12.0),
            (2112, 15.0), (2148, 15.0), (2150, 13.0), (2150, 0)]
    t = plathe('Optic', [(X(x), r) for x, r in prof], 32, Z(SZ))
    cut(t, plathe('oc', [(X(1630), 0), (X(1630), 13.2), (X(1648), 13.2), (X(1648), 0)], 28, Z(SZ)))
    p.append(mat(bevel(t, 0.3, 1), M['gm']))
    for x in (1660, 1676): p.append(ring(x, x + 5, 17.9, M['blk'], z=SZ, lip=0.3))
    p.append(mat(bevel(plathe('ec', [(X(2148), 9.0), (X(2148), 16.4), (X(2170), 17.2), (X(2172), 15.0), (X(2172), 9.0)], 28, Z(SZ)), 0.4, 1), M['rub']))
    GL.append(mat(plathe('OpticLens', [(X(1646), 0), (X(1646), 13.4), (X(1650), 13.4), (X(1650), 0)], 24, Z(SZ)), M['lens']))
    # brass bands framing the glowing mid section
    for x in (1752, 1800, 2040, 2088): p.append(ring(x, x + 9, 12.0, M['brz'], z=SZ, lip=0.6))
    # elevation turret (top) + windage turret (left)
    p.append(mat(bevel(cyl('et', (X(1845), 0.0), 7.5, Z(SZ) + 9.0, Z(SZ) + 21.0, 'Z', 24), 0.5, 1), M['gm']))
    p.append(mat(bevel(cyl('et2', (X(1845), 0.0), 6.2, Z(SZ) + 20.0, Z(SZ) + 25.0, 'Z', 24), 0.4, 1), M['brz']))
    for k in range(12):
        a = k / 12 * 2 * math.pi; p.append(mat(gbox('kn', X(1845) + 7.6 * math.cos(a) - 0.6, X(1845) + 7.6 * math.cos(a) + 0.6, 7.6 * math.sin(a) - 0.6, 7.6 * math.sin(a) + 0.6, Z(SZ) + 10.0, Z(SZ) + 20.0), M['gm']))
    p.append(mat(bevel(cyl('wt', P(1845, SZ), 6.5, -21.0, -9.0, 'Y', 22), 0.5, 1), M['gm']))
    p.append(mat(bevel(cyl('wt2', P(1845, SZ), 5.0, -24.0, -20.0, 'Y', 20), 0.4, 1), M['brz']))
    # mounts: front + rear blocks with ring clamps
    for (a, c, zt) in ((1760, 1792, SZ + 6), (2040, 2078, SZ + 6)):
        p.append(mat(bevel(cprism('mt', cp([(a, zt + 20), (c, zt + 20), (c + 4, 214), (a - 4, 214)], 3), 9.0, 2.5), 0.3, 1), M['gm']))
        p.append(ring(a + 6, c - 6, 11.6, M['gm'], z=SZ, lip=0.5))
        for sgn in (1, -1): p.append(scr((a + c) / 2, zt + 40, sgn, 8.0, 10.6, 1.8, M['brz']))
    # rangefinder tube on top + its bent feed pipe into the eyepiece
    RZ = 57
    p.append(mat(bevel(plathe('rf', [(X(1908), 0), (X(1908), 7.6), (X(1914), 8.8), (X(2088), 8.8), (X(2094), 7.6), (X(2094), 0)], 24, Z(RZ)), 0.3, 1), M['brz']))
    for x in (1940, 1990, 2040): p.append(ring(x, x + 6, 9.4, M['gm'], z=RZ, lip=0.4))
    p.append(mat(bevel(plathe('rfl', [(X(1902), 0), (X(1902), 6.4), (X(1910), 6.4), (X(1910), 0)], 20, Z(RZ)), 0.3, 1), M['gm']))
    GL.append(mat(plathe('OpticLens', [(X(1900), 0), (X(1900), 4.6), (X(1903), 4.6), (X(1903), 0)], 16, Z(RZ)), M['lens']))
    for x in (1935, 2060): p.append(mat(bevel(cyl('rp', (X(x), 0.0), 2.6, Z(SZ) + 8.0, Z(RZ) - 7.0, 'Z', 12), 0.2, 1), M['gm']))
    pipe = [Vector((X(2092), 0.0, Z(RZ))), Vector((X(2112), 0.0, Z(RZ) - 1.0)), Vector((X(2128), 0.0, Z(RZ) - 6.0)), Vector((X(2136), 0.0, Z(90))), Vector((X(2136), 0.0, Z(SZ) + 13.0))]
    p.append(mat(tube_path('pp', pipe, 2.8, M['brz'], 8), M['brz']))
    # cell carrier: two stacked energy cells on the right of the scope (brass caps + bands), linked by brackets
    for (zc, yo) in ((SZ, 21.0), (178, 15.0)):
        for (a, c) in ((1786, 1798), (1996, 2008)):
            p.append(mat(bevel(plathe('cc', [(X(a), 0), (X(a), 9.6), (X(c), 9.6), (X(c), 0)], 24, Z(zc), y=yo), 0.4, 1), M['brz']))
        for xb in (1840, 1893, 1946):
            p.append(mat(bevel(plathe('cb', [(X(xb), 0), (X(xb), 9.8), (X(xb + 8), 9.8), (X(xb + 8), 0)], 24, Z(zc), y=yo), 0.3, 1), M['brz']))
        for k in range(4):
            ang = k / 4 * 2 * math.pi + 0.4
            p.append(mat(tube_path('cr', [Vector((X(x), yo + 9.0 * math.cos(ang), Z(zc) + 9.0 * math.sin(ang))) for x in (1794, 1900, 2004)], 0.7, M['brz'], 5), M['brz']))
        for x in (1792, 2002): p.append(mat(gbox('br', X(x + 6), X(x - 6), 0.0, yo, Z(zc) - 3.0, Z(zc) + 3.0), M['gm']))
    for x in (1792, 2002): p.append(mat(gbox('br2', X(x + 6), X(x - 6), 12.0, 20.0, Z(178), Z(SZ)), M['gm']))
    p.append(mat(gbox('cfoot', X(1900), X(1890), 8.0, 16.0, Z(214), Z(178)), M['gm']))
    return J('Optic', p)

def build_core():
    """glowing void cells (pulse on fire): the scope's mid core + the two side cells"""
    p = [mat(plathe('PulseCore', [(X(1760), 0), (X(1760), 7.4), (X(2088), 7.4), (X(2088), 0)], 24, Z(SZ)), M['core'])]
    for (zc, yo) in ((SZ, 21.0), (178, 15.0)):
        p.append(mat(plathe('pc', [(X(1797), 0), (X(1797), 7.8), (X(1997), 7.8), (X(1997), 0)], 24, Z(zc), y=yo), M['core']))
    return join('PulseCore', p)

def build_coil():
    """brass cage around the scope's glowing core (spins on fire)"""
    p = []
    for k in range(6):
        a = k / 6 * 2 * math.pi
        p.append(mat(tube_path('cg', [Vector((X(x), 9.0 * math.cos(a + (x - 1760) / 330 * 1.2), Z(SZ) + 9.0 * math.sin(a + (x - 1760) / 330 * 1.2))) for x in range(1758, 2092, 22)], 0.9, M['brz'], 6), M['brz']))
    for x in (1880, 1960): p.append(mat(plathe('cr', [(X(x), 8.4), (X(x), 10.0), (X(x + 6), 10.0), (X(x + 6), 8.4)], 24, Z(SZ)), M['brz']))
    return join('SpinCoil', p)

# ------------------------------------------------------------------ magazine, guard, trigger, grip
def build_mag():
    p = []
    m = cprism('Mag', cp([(1665, 370), (1815, 370), (1821, 462), (1676, 480), (1663, 468)], 4), 20.0, 3.5)
    for k in range(3): cut(m, cprism('mw', cp(rrect(1702, 386 + k * 22, 1752, 398 + k * 22, 6), 0.6), 40.0, 0.4))
    p.append(mat(bevel(m, 0.4, 1), M['gm']))
    for k in range(3): p.append(mat(bevel(plathe('rd', [(X(1700), 0), (X(1700), 4.6), (X(1748), 4.6), (X(1756), 2.6), (X(1756), 0)], 16, Z(392 + k * 22)), 0.2, 1), M['brz']))
    p.append(mat(bevel(cprism('mb', cp([(1660, 462), (1824, 456), (1828, 492), (1674, 504), (1660, 490)], 4), 22.0, 4.0), 0.4, 1), M['gm']))
    for sgn in (1, -1):
        p.append(PL(rrect(1772, 384, 1808, 452, 6), sgn, 20.2, M['blk'], 1.0, 0.4))
        p.append(scr(1690, 482, sgn, 21.0, 23.4, 2.0, M['brz']))
    return J('Mag', p)

def build_lower():
    p = []
    ring_pts = [Vector((X(1912) + 46 * MMPX * math.cos(t / 40 * 2 * math.pi), 0.0, Z(400) + 46 * MMPX * math.sin(t / 40 * 2 * math.pi))) for t in range(41)]
    p.append(mat(tube_path('Lower', ring_pts, 3.6, M['gm'], 8), M['gm']))
    p.append(mat(bevel(cprism('tgb', cp(rrect(1890, 342, 1936, 352, 3), 1), 5.0, 1.2), 0.3, 1), M['gm']))
    return J('Lower', p)

TRG = [(1936, 345), (1952, 345), (1962, 382), (1972, 418), (1966, 438), (1955, 436), (1954, 402), (1942, 372)]

def build_grip():
    p = []
    G = [(1962, 335), (2090, 312), (2100, 332), (2120, 400), (2142, 470), (2150, 512), (2138, 536), (2052, 540), (2040, 520), (2010, 452), (1985, 392), (1968, 356)]
    p.append(mat(bevel(cprism('Grip', cp(G, 8), 16.0, 4.0), 0.5, 1), M['gm']))
    W = [(1986, 345), (2080, 328), (2106, 410), (2128, 478), (2126, 504), (2064, 510), (2032, 452), (2004, 392)]
    for sgn in (1, -1):
        p.append(mat(bevel(cprism('gw', cp(W, 6), 3.0, 1.8, sgn * 17.5), 0.4, 1), M['wood']))
        for (x, y) in ((2054, 430), (2090, 495)): p.append(scr(x, y, sgn, 19.0, 21.6, 2.4, M['brz']))
        for k in range(6): p.append(mat(bevel(cprism('gg', cp([(2010 + k * 9, 360 + k * 22), (2060 + k * 9, 350 + k * 22), (2062 + k * 9, 354 + k * 22), (2012 + k * 9, 364 + k * 22)], 0.5), 0.5, 0.2, sgn * 20.6), 0.1, 1), M['wood'])) if False else None
    p.append(mat(bevel(cprism('gcap', cp([(2042, 512), (2148, 506), (2152, 520), (2140, 540), (2052, 542)], 3), 18.0, 3.0), 0.4, 1), M['gm']))
    return J('Grip', p)

# ------------------------------------------------------------------ skeleton stock, walnut cheek riser, hinge, folding butt plate
def build_stock():
    p = []
    ST = [(2135, 230), (2150, 214), (2390, 212), (2580, 214), (2598, 224), (2604, 248), (2604, 430), (2592, 450), (2566, 452), (2240, 360), (2150, 352), (2135, 338)]
    fr = cprism('Stock', cp(ST, 9), 25.0, 7.0)
    through(fr, [(2420, 284), (2550, 284), (2550, 412), (2426, 350)], ch=1.2, hw=60)
    pocket(fr, [(2160, 262), (2400, 262), (2400, 330), (2240, 340), (2160, 336)], 25.0, depth=2.0, sides=(1, -1), ch=0.6)
    p.append(mat(bevel(fr, 0.6, 1), M['gm']))
    # walnut cheek riser on top
    xs = [2140, 2160, 2560, 2590]
    ck = loftx('ck', xs, lambda x: 210 if 2160 <= x <= 2560 else 222, 254, lambda x: 27.0 if 2160 <= x <= 2560 else 23.0, 6, 2, crown=0.8)
    p.append(mat(bevel(ck, 0.4, 1), M['wood']))
    for x in (2283, 2463):
        GP.append(mat(gbox('sg', X(x + 3), X(x - 3), -27.6, 27.6, Z(253), Z(209)), M['void']))
        GP.append(mat(gbox('sgt', X(x + 3), X(x - 3), -24.0, 24.0, Z(209.5), Z(208)), M['void']))
    GP.append(mat(gbox('sgl', X(2463), X(2283), -6.0, 6.0, Z(209), Z(207.5)), M['void']))
    for sgn in (1, -1):
        p.append(PL(rrect(2250, 280, 2346, 300, 4), sgn, 24.6, M['blk'], 1.2, 0.4))
        p.append(text_plate('OZBLZBZD', 2298, 290, 13, sgn, 25.9, M['sil'], 0.3))
        p.append(text_plate('61EA', 2378, 290, 15, sgn, 25.4, M['sil'], 0.3))
        for (x, y) in ((2570, 418), (2165, 248), (2588, 240), (2265, 345)): p.append(scr(x, y, sgn, 22.0, 26.4, 2.4, M['brz']))
        p.append(wire([(2168, 270), (2392, 270)], sgn * 23.6, M['gold'], 0.5, 3))
    # hinge knuckle + cheeks + arm
    p.append(mat(bevel(cyl('hk', P(2616, 312), 8.2, -11.0, 11.0, 'Y', 24), 0.5, 1), M['gm']))
    p.append(mat(bevel(cyl('hp', P(2616, 312), 3.0, -13.6, 13.6, 'Y', 12), 0.3, 1), M['brz']))
    for sgn in (1, -1): p.append(mat(bevel(cprism('hc', cp([(2598, 288), (2622, 292), (2630, 312), (2622, 334), (2598, 338)], 2), 2.0, 0.6, sgn * 13.0), 0.2, 1), M['gm']))
    p.append(mat(bevel(cprism('ha', cp(rrect(2622, 300, 2680, 326, 5), 2), 8.0, 2.0), 0.3, 1), M['gm']))
    # folding butt plate + its release tab + rubber edge
    BP = [(2672, 290), (2722, 284), (2730, 300), (2716, 500), (2704, 518), (2668, 518), (2660, 500), (2668, 302)]
    p.append(mat(bevel(cprism('bp', cp(BP, 4), 15.0, 4.0), 0.5, 1), M['gm']))
    p.append(mat(bevel(cprism('bpr', cp([(2716, 304), (2730, 302), (2718, 504), (2706, 504)], 2), 13.0, 3.0), 0.4, 1), M['rub']))
    p.append(mat(bevel(cprism('tab', cp([(2720, 290), (2770, 244), (2798, 254), (2744, 302)], 4), 6.0, 1.8), 0.4, 1), M['gm']))
    for sgn in (1, -1):
        for (x, y) in ((2728, 296), (2696, 320), (2688, 476)): p.append(scr(x, y, sgn, 5.0 if x == 2728 else 14.0, 7.6 if x == 2728 else 16.6, 2.2, M['brz']))
    return J('Stock', p)

def build_all():
    materials()
    O = {}
    O['Barrel'] = build_barrel(); O['Fore'] = build_fore(); O['Receiver'] = build_receiver(); O['RecoilBolt'] = build_bolt()
    O['Optic'] = build_optic(); O['SpinCoil'] = build_coil(); O['PulseCore'] = build_core()
    O['Mag'] = build_mag(); O['Lower'] = build_lower(); O['Grip'] = build_grip(); O['Stock'] = build_stock()
    O['GlowStrips'] = join('GlowStrips', GP)
    O['GlowLens'] = join('GlowLens', GL)
    O['Trigger'] = mat(bevel(cprism('Trigger', cp(TRG, 1.0), 3.0, 0.8), 0.2, 1), M['brz'])
    from mathutils import Matrix
    for n in ('Fore', 'Receiver', 'Stock', 'Grip', 'Mag', 'Lower', 'Trigger', 'GlowStrips'): O[n].data.transform(Matrix.Scale(1.2, 4, (0, 1, 0)))
    tri_report(O)
    par = {n: 'Receiver' for n in O if n != 'Receiver'}
    return finish(O, 'Rifle', par, {'Trigger': P3(1944, 350), 'Mag': P3(1740, 372), 'SpinCoil': P3(1920, SZ), 'PulseCore': P3(1920, SZ), 'RecoilBolt': P3(1625, 226)})

run(build_all, 'slj')
