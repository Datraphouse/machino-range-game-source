# KING CANNON - Mythic royal hand cannon: lion-head muzzle with glowing eyes, glowing slide window, gold crown-topped spinning rod, crimson filigree under-shroud with rail, white crest plate (crown + crossed sceptres), red grip with medallion. Extremely metallic finish (user). Ref 'King Cannon ref 2.jpg' left side, refs/myth/kgc_gA/gB (x2 grid), 0.27 mm/px, BZ 200.
import os, math, random
from mathutils import Vector
GID, ASSETS, GLB = 'kgc', 'assets_leg_kgc', 'kgc.glb'
_d = os.path.dirname(os.path.abspath(__file__))
exec(open(os.path.join(_d, 'leg_common.py'), encoding='utf8').read())
PX0, PY0, MMPX = 15, 200, 0.27
C0 = (-0.19, 0, -0.04)
def rel(dx, dy, dz): return (C0[0] + dx * 0.8, C0[1] + dy * 0.8, C0[2] + dz * 0.8)
SHOTS = {'side': (rel(0.0, 2.0, 0.0), C0), 'hero': (rel(1.1, 1.3, 0.45), C0),
         'q_front_hi': (rel(1.1, 0.9, 0.7), C0), 'q_rear_hi': (rel(-1.1, 0.9, 0.7), C0),
         'q_front_low': (rel(1.1, -1.0, -0.38), C0), 'q_rear_right': (rel(-1.1, -1.1, 0.38), C0),
         'front': (rel(2.0, 0.0, 0.0), C0), 'rear': (rel(-2.0, 0.0, 0.0), C0),
         'top': (rel(0.0, 0.001, 2.0), C0), 'under': (rel(0.0, 0.001, -2.0), C0)}
GROUPS = {'upper': ['Slide', 'RecoilSlide', 'SpinRod', 'Lion', 'Barrel'], 'lower': ['Frame', 'Shroud', 'Trigger', 'Mag'], 'attach': ['Grip']}
exec(open(os.path.join(_d, 'fcb_helpers.txt'), encoding='utf8').read())
_src = open(os.path.join(_d, 'form3d.py'), encoding='utf8').read()
_i = _src.index('def tube_path'); _j = _src.index('def gear_badge')
exec(_src[_i:_j].replace('for k in range(8):', 'for k in range(3):').replace('t = k / 8', 't = k / 3'))
BZ = 200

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

def materials():
    base_materials()
    M['gm'] = wornH('kgc_gm', '#6a6e76', '#585c64', metal=1.0, rough=0.12, wear='#d4d8e0', edge=0.5, scratch=0.35, dirt=0.15, seed=19101)
    M['sil'] = wornH('kgc_sil', '#c8ccd2', '#b0b4ba', metal=1.0, rough=0.08, wear='#ffffff', edge=0.4, scratch=0.3, dirt=0.1, seed=19102)
    M['blk'] = wornH('kgc_blk', '#26282c', '#1c1e22', metal=1.0, rough=0.16, wear='#7a7e88', edge=0.5, scratch=0.3, dirt=0.15, seed=19103)
    M['gold'] = wornH('kgc_gold', '#d4a84a', '#b08a36', metal=1.0, rough=0.1, wear='#fff0c0', edge=0.4, scratch=0.25, dirt=0.1, seed=19104)
    M['red'] = wornH('kgc_red', '#7a1020', '#5a0a16', metal=1.0, rough=0.14, wear='#c84858', edge=0.35, scratch=0.25, dirt=0.1, seed=19105)
    M['ivo'] = wornH('kgc_ivo', '#dcdad4', '#c4c2bc', metal=1.0, rough=0.1, wear='#ffffff', edge=0.3, scratch=0.25, dirt=0.1, seed=19106)
    M['brz'] = M['gold']; M['rub'] = M['blk']
    energy('void', '#ff5a0a', 2.2)
    energy('core', '#ff6a14', 2.6)
    energy('lens', '#ff6020', 3.0)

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

def crown(cx, ytop, s=1.0):
    """little 3D crown: band + 5 points with balls"""
    o = [mat(bevel(cyl('cb', (X(cx), 0.0), 6.5 * s, Z(ytop + 14), Z(ytop + 6), 'Z', 20), 0.3, 1), M['gold'])]
    for k in range(6):
        a = k / 6 * 2 * math.pi; px, py = X(cx) + 5.6 * s * math.cos(a), 5.6 * s * math.sin(a)
        o.append(mat(bevel(cyl('cp', (px, py), 1.3 * s, Z(ytop + 7), Z(ytop - 2), 'Z', 8), 0.2, 1), M['gold']))
        o.append(mat(bevel(cyl('cbl', (px, py), 1.7 * s, Z(ytop - 1), Z(ytop - 5), 'Z', 8), 0.3, 1), M['gold']))
    o.append(mat(bevel(cyl('cgem', (X(cx), 0.0), 2.4 * s, Z(ytop + 7), Z(ytop - 1), 'Z', 10), 0.3, 1), M['red']))
    return o

def build_lion():
    p = []
    prof = [(15, 0), (15, 26), (26, 46), (46, 60), (80, 68), (130, 70), (160, 62), (184, 42), (184, 0)]
    p.append(mat(bevel(plathe('Lion', [(X(x), r * MMPX) for x, r in prof], 28, Z(125)), 0.3, 1), M['gold']))
    for j in range(6):                                   # wavy mane rings
        x = 100 + j * 13; pts = []
        for i in range(37):
            a = i / 36 * 2 * math.pi; rad = 17.6 + 2.4 * math.sin(9 * a + j * 1.3) + j * 0.15
            pts.append(Vector((X(x) + 2.2 * math.sin(5 * a + j), rad * math.cos(a), Z(125) + rad * math.sin(a))))
        p.append(mat(tube_path('mn', pts, 2.6, M['gold'], 6), M['gold']))
    p.append(mat(bevel(cprism('sn', cp([(8, 112), (40, 104), (56, 150), (40, 182), (12, 176)], 3), 9.0, 3.0), 0.3, 1), M['gold']))
    p.append(mat(bevel(cprism('mo', cp([(6, 142), (36, 138), (40, 168), (12, 172)], 2), 7.0, 1.5), 0.2, 1), M['blk']))
    for k in range(3):
        for (y0, d) in ((140, 1), (172, -1)):
            p.append(mat(bevel(cprism('fg', cp([(8 + k * 9, y0), (14 + k * 9, y0), (11 + k * 9, y0 + d * 12)], 0.3), 6.0, 0.5), 0.1, 1), M['sil']))
    for j in range(28):                                  # mane tufts (spiky locks around the face)
        a = j / 28 * 2 * math.pi; r0 = 19.0 + (j % 2) * 1.5; ln = 9.0 + 3.0 * ((j * 7) % 3)
        base = Vector((X(118), r0 * math.cos(a), Z(125) + r0 * math.sin(a)))
        tip = Vector((X(118) - ln * 0.9, (r0 + ln * 0.45) * math.cos(a + 0.18), Z(125) + (r0 + ln * 0.45) * math.sin(a + 0.18)))
        mid = (base + tip) / 2 + Vector((0, 1.5 * math.cos(a + 1.6), 1.5 * math.sin(a + 1.6)))
        p.append(mat(tube_path('tf', [base, mid, tip], 2.2 - 0.3 * (j % 2), M['gold'], 6), M['gold']))
    for e in (-1, 1):
        p.append(mat(bevel(cyl('ck', (X(44), e * 7.0), 6.5, Z(150), Z(122), 'Z', 14), 0.8, 1), M['gold']))
        for k in range(3): p.append(mat(tube_path('wh', [Vector((X(16), e * 6.0, Z(140 + k * 6))), Vector((X(12), e * 12.0, Z(138 + k * 8)))], 0.4, M['gold'], 4), M['gold']))
    p.append(mat(bevel(cprism('nb', cp([(10, 118), (48, 96), (60, 102), (22, 132)], 2), 5.0, 2.0), 0.4, 1), M['gold']))
    p.append(mat(bevel(cprism('ns', cp([(4, 128), (18, 124), (20, 138), (6, 140)], 2), 6.5, 2.0), 0.4, 1), M['blk']))
    for e in (-1, 1):
        GP.append(mat(gbox('GlowEye', X(52), X(32), e * 5.0, e * 10.0, Z(92), Z(106)), M['core']))
        p.append(mat(tube_path('br', [Vector((X(x), e * (5 + (x - 30) * 0.12), Z(84 - 6 * math.sin((x - 30) / 40 * math.pi)))) for x in range(28, 72, 4)], 2.0, M['gold'], 6), M['gold']))
        p.append(mat(bevel(cyl('ear', P(120, 62), 5.0, *yy(e, 8.0, 20.0), 'Y', 12), 0.6, 1), M['gold']))
    return J('Lion', p)

def build_barrel():
    b = plathe('Barrel', [(X(105), 0), (X(105), 34 * MMPX), (X(112), 37 * MMPX), (X(190), 37 * MMPX), (X(190), 0)], 32, Z(230))
    cut(b, plathe('bo', [(X(95), 0), (X(95), 14 * MMPX), (X(150), 14 * MMPX), (X(150), 0)], 20, Z(230)))
    p = [mat(bevel(b, 0.4, 1), M['blk'])]
    p.append(ring(125, 135, 38 * MMPX, M['gold'], z=230, lip=0.5))
    return J('Barrel', p)

def build_slide():
    p = []
    s = oloft('Slide', ostep(175, 200, 62, 150, 17.0, 7, 3, 21.0, 60, 152) + ostep(200, 870, 60, 152, 21.0, 8, 3, 22.0, 60, 152), crown=0.5, sh=0.45)
    pocket(s, rrect(340, 98, 722, 140, 20), 22.0, depth=6.0, sides=(1, -1), ch=0.8)
    p.append(mat(s, M['gm']))
    for sgn in (1, -1):
        for (a, b) in ((356, 446), (490, 586), (626, 712)): GP.append(pill(a, b, 119, 9, sgn, 15.6))
        p.append(scr(250, 120, sgn, 20.0, 23.0, 2.2, M['gold']))
    p.append(mat(oloft('rl', ostep(320, 840, 50, 62, 9.0, 2, 0, 9.0, 50, 62), crown=0.6), M['blk']))
    for k in range(16): p.append(mat(gbox('rt', X(330 + k * 32), X(342 + k * 32), -9.6, 9.6, Z(48), Z(54)), M['blk']))
    p.append(mat(bevel(cprism('fs', cp([(195, 62), (208, 24), (240, 22), (275, 62)], 3), 6.0, 1.5), 0.3, 1), M['blk']))
    for x in (390, 610): p.append(mat(bevel(cyl('rp', (X(x), 0.0), 3.0, Z(50), Z(36), 'Z', 12), 0.3, 1), M['gold']))
    GP.append(mat(gbox('gb', X(888), X(882), -22.2, 22.2, Z(150), Z(62)), M['void']))
    return J('Slide', p)

def build_rod():
    prof = [(330, 0), (330, 4.5), (338, 6.0), (356, 6.0), (362, 4.2), (420, 4.2), (424, 5.6), (436, 5.6), (440, 4.2), (520, 4.2), (524, 5.6), (536, 5.6), (540, 4.2), (812, 4.2), (818, 5.4), (826, 5.4), (826, 0)]
    p = [mat(bevel(plathe('SpinRod', [(X(x), r) for x, r in prof], 20, Z(36)), 0.2, 1), M['gold'])]
    for k in range(10): p.append(mat(plathe('kn', [(X(560 + k * 22), 4.0), (X(560 + k * 22), 4.9), (X(568 + k * 22), 4.9), (X(568 + k * 22), 4.0)], 16, Z(36)), M['gold']))
    for cx in (690, 795): p += crown(cx, 8, 1.0)
    return join('SpinRod', p)

def build_rslide():
    p = []
    s = oloft('RecoilSlide', ostep(870, 1000, 56, 150, 22.0, 9, 3, 23.0, 54, 150) + ostep(1000, 1290, 54, 246, 23.0, 10, 4, 21.0, 58, 246), crown=0.5, sh=0.45)
    for k in range(10):
        x = 912 + k * 24; pocket(s, [(x, 104), (x + 9, 104), (x + 24, 236), (x + 15, 236)], 23.0, depth=2.6, sides=(1, -1), ch=0.6)
    p.append(mat(s, M['gm']))
    p.append(mat(bevel(cprism('rs', cp([(1205, 58), (1220, 28), (1250, 30), (1268, 58)], 3), 10.0, 2.5), 0.3, 1), M['blk']))
    for sgn in (1, -1):
        p.append(PL(rrect(1068, 92, 1182, 150, 24), sgn, 22.6, M['gold'], 2.0, 0.8))
        p.append(mat(bevel(cyl('sfd', P(1150, 121), 7.0, *yy(sgn, 24.0, 26.6), 'Y', 18), 0.4, 1), M['gold']))
    return J('RecoilSlide', p)

def build_shroud():
    p = []
    s = oloft('Shroud', ostep(180, 560, 150, 336, 24.0, 7, 6, 24.0, 150, 336), crown=0.5, sh=0.45)
    p.append(mat(s, M['red']))
    p.append(mat(oloft('gb1', ostep(180, 232, 148, 340, 26.0, 7, 6, 26.0, 148, 340), crown=0.5, sh=0.45), M['gold']))
    for x in (190, 205, 220): p.append(ring(x, x + 4, 0.1, M['gold'])) if False else None
    p.append(mat(oloft('br', ostep(180, 560, 334, 352, 20.0, 3, 2, 20.0, 334, 352), crown=0.6), M['blk']))
    for k in range(10): p.append(mat(bevel(cprism('bt', cp(rrect(190 + k * 37, 350, 208 + k * 37, 372, 2), 0.5), 14.0, 2.0), 0.2, 1), M['blk']))
    for sgn in (1, -1):
        p.append(frame(rrect(238, 160, 556, 330, 12), rrect(245, 167, 549, 323, 9), sgn, 23.6, M['gold'], 1.2))
        p += engrave(250, 172, 545, 208, sgn, 24.0, 41 + (sgn > 0), 3, 0.6, M['gold'])
        p += engrave(250, 290, 545, 322, sgn, 24.0, 47 + (sgn > 0), 3, 0.6, M['gold'])
        for (cx, cy, sx, sy) in ((250, 172, 1, 1), (545, 172, -1, 1), (250, 322, 1, -1), (545, 322, -1, -1)):
            for k in range(3): p.append(wire([(cx + sx * (6 + k * 6) * math.cos(a), cy + sy * (6 + k * 6) * math.sin(a)) for a in [i / 8 * math.pi / 2 for i in range(9)]], sgn * 24.2, M['gold'], 0.55, 3))
        p += engrave(186, 160, 228, 330, sgn, 26.2, 53 + (sgn > 0), 8, 0.5, M['sil'], border=False)
        p.append(mat(bevel(cprism('sr', cp(rrect(250, 212, 522, 288, 4), 1.5), 3.0, 1.0, sgn * 25.0), 0.2, 1), M['blk']))
        for k in range(8): p.append(mat(bevel(cprism('srt', cp(rrect(300 + k * 28, 214, 316 + k * 28, 286, 2), 0.5), 1.4, 0.4, sgn * 27.6), 0.1, 1), M['gm']))
        p.append(mat(bevel(cprism('cl', cp(rrect(240, 214, 300, 270, 8), 1.5), 2.4, 0.8, sgn * 27.4), 0.2, 1), M['gold']))
        p.append(mat(bevel(cyl('kn', P(318, 240), 8.0, *yy(sgn, 25.0, 31.0), 'Y', 22), 0.6, 1), M['gold']))
        p.append(mat(gbox('ks', X(312), X(324), sgn * 30.4, sgn * 31.4, Z(232), Z(248)), M['blk']))
    p.append(mat(bevel(cyl('lp', (X(425), 0.0), 2.6, Z(400), Z(346), 'Z', 12), 0.3, 1), M['gold']))
    p.append(mat(bevel(cyl('lj', P(425, 352), 3.2, -3.4, 3.4, 'Y', 12), 0.3, 1), M['red']))
    p.append(mat(tube_path('lr', [Vector((X(425) + 5.5 * math.sin(a), 0.0, Z(418) + 5.5 * math.cos(a))) for a in [i / 20 * 2 * math.pi for i in range(21)]], 1.4, M['gold'], 6), M['gold']))
    return J('Shroud', p)

def build_frame():
    p = []
    f = oloft('Frame', ostep(556, 1110, 150, 300, 20.0, 6, 6, 20.0, 150, 300), crown=0.5, sh=0.45)
    p.append(mat(f, M['gm']))
    CR = [(560, 205), (820, 205), (820, 300), (905, 300), (905, 475), (545, 385)]
    p.append(mat(bevel(cprism('crest', cp(CR, 2), 21.5, 3.0), 0.3, 1), M['ivo']))
    tg = cprism('tg', cp([(905, 282), (1110, 282), (1122, 310), (1112, 412), (1040, 418), (930, 408), (905, 380)], 8), 12.0, 3.0)
    through(tg, rrect(945, 298, 1095, 404, 26), ch=0.8, hw=40)
    p.append(mat(bevel(tg, 0.4, 1), M['gm']))
    p.append(mat(bevel(cprism('hm', cp([(1286, 120), (1320, 104), (1352, 108), (1386, 114), (1372, 140), (1332, 170), (1292, 172)], 4), 6.0, 1.5), 0.3, 1), M['gold']))
    for sgn in (1, -1):
        p.append(frame(rrect(548, 202, 905, 478, 2), rrect(556, 210, 897, 470, 2), sgn, 21.2, M['gold'], 1.0)) if False else None
        p.append(wire([(564, 210), (816, 210), (816, 304), (900, 304), (900, 470), (550, 382), (564, 210)], sgn * 21.6, M['gold'], 0.9, 4))
        p.append(wire([(552, 360), (902, 448)], sgn * 21.6, M['gold'], 0.9, 4))
        for k in range(14): p.append(wire([(560 + k * 24, 366 + k * 6), (572 + k * 24, 380 + k * 6)], sgn * 21.6, M['gold'], 0.5, 3))
        for (a, b) in (((640, 270), (770, 355)), ((770, 270), (640, 355))):
            p.append(wire([a, b], sgn * 21.8, M['gold'], 1.4, 6))
            p.append(mat(bevel(cyl('sb', P(*a), 3.4, *yy(sgn, 20.0, 23.4), 'Y', 12), 0.4, 1), M['gold']))
        p.append(mat(bevel(cprism('cr', cp([(675, 262), (672, 236), (686, 248), (705, 228), (724, 248), (738, 236), (735, 262)], 1), 1.4, 0.4, sgn * 21.6), 0.1, 1), M['gold']))
        for k in range(4): p.append(wire([(580 + k * 10, 230 + k * 10), (580 + k * 10, 330 - k * 10)], sgn * 21.6, M['gold'], 0.5, 3))
        p.append(PL(rrect(830, 204, 1030, 226, 4), sgn, 20.0, M['gold'], 1.6, 0.6))
        for (x, y) in ((925, 254), (925, 300), (1050, 214)): p.append(scr(x, y, sgn, 18.0, 22.6, 2.6, M['gold']))
    p.append(PL([(1050, 262), (1190, 258), (1196, 282), (1050, 284)], 1, 20.0, M['gold'], 2.0, 0.8))
    return J('Frame', p)

TRG = [(1025, 300), (1045, 300), (1060, 330), (1076, 384), (1062, 392), (1040, 346), (1028, 320)]

def SH(pts, k=0.16): return [(x + max(0, y - 262) * k, y) for x, y in pts]

def build_grip():
    p = []
    G = [(1110, 270), (1290, 240), (1335, 262), (1352, 330), (1372, 420), (1396, 560), (1396, 620), (1380, 645), (1190, 645), (1180, 600), (1165, 520), (1150, 430), (1135, 350)]
    G = SH(G); p.append(mat(bevel(cprism('Grip', cp(G, 10), 18.0, 7.0), 0.5, 1), M['gm']))
    p.append(mat(bevel(cprism('gsw', cp(SH([(1170, 300), (1320, 290), (1350, 420), (1370, 560), (1220, 590), (1190, 450)]), 14), 21.0, 6.0), 0.5, 1), M['gm']))
    p.append(mat(bevel(cprism('bv', cp([(1286, 240), (1350, 250), (1408, 272), (1362, 284), (1300, 286)], 4), 13.0, 3.0), 0.4, 1), M['gm']))
    RP = SH([(1152, 266), (1296, 254), (1326, 320), (1346, 420), (1368, 560), (1360, 608), (1212, 614), (1192, 520), (1172, 410), (1152, 320)])
    for sgn in (1, -1):
        p.append(mat(bevel(cprism('rp', cp(RP, 10), 3.0, 1.6, sgn * 21.6), 0.3, 1), M['red']))
        for i in range(1, 6):
            for j in range(6):
                if (i + j) % 2 == 0: p.append(mat(bevel(cyl('st', P(1196 + j * 26 + i * 6 + (300 + i * 30 - 262) * 0.16, 300 + i * 30), 1.6, *yy(sgn, 21.4, 23.6), 'Y', 6), 0.2, 1), M['red']))
        p.append(mat(bevel(cyl('md', P(1268 + 228 * 0.16, 490), 12.5, *yy(sgn, 22.0, 24.6), 'Y', 28), 0.5, 1), M['gold']))
        p.append(mat(tube_path('mr', [Vector((X(1268 + 228 * 0.16) + 9.5 * math.cos(a), sgn * 24.8, Z(490) + 9.5 * math.sin(a))) for a in [i / 24 * 2 * math.pi for i in range(25)]], 0.6, M['gold'], 4), M['gold']))
        p.append(mat(bevel(cprism('mc', cp([(x + 36, y) for x, y in [(1252, 500), (1250, 478), (1260, 488), (1268, 474), (1276, 488), (1286, 478), (1284, 500)]], 1), 0.8, 0.3, sgn * 25.0), 0.1, 1), M['red']))
    return J('Grip', p)

def build_mag():
    p = [mat(bevel(cprism('Mag', cp(SH(rrect(1196, 600, 1372, 646, 4)), 1.5), 15.0, 2.0), 0.3, 1), M['blk'])]
    p.append(mat(bevel(cprism('mbp', cp(SH(rrect(1186, 640, 1388, 668, 8)), 2), 19.0, 4.0), 0.4, 1), M['gold']))
    return J('Mag', p)

def build_all():
    materials()
    O = {}
    O['Lion'] = build_lion(); O['Barrel'] = build_barrel(); O['Slide'] = build_slide(); O['SpinRod'] = build_rod()
    O['RecoilSlide'] = build_rslide(); O['Shroud'] = build_shroud(); O['Frame'] = build_frame(); O['Grip'] = build_grip(); O['Mag'] = build_mag()
    O['GlowStrips'] = join('GlowStrips', GP)
    O['Trigger'] = mat(bevel(cprism('Trigger', cp(TRG, 1.0), 3.0, 0.8), 0.2, 1), M['gold'])
    from mathutils import Matrix
    for n, o in O.items():
        if n not in ('SpinRod',): o.data.transform(Matrix.Scale(1.12, 4, (0, 1, 0)))
    tri_report(O)
    par = {n: 'Frame' for n in O if n != 'Frame'}
    return finish(O, 'Pistol', par, {'Trigger': P3(1035, 305), 'Mag': P3(1345, 640), 'SpinRod': P3(575, 36), 'RecoilSlide': P3(1080, 150)})

run(build_all, 'kgc')
