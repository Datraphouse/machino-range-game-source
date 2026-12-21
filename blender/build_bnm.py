# BOOMNIMYTE - Mythic carbon & gold rocket launcher. Ref: "Boomnimyte.jpg" (3/4 view, muzzle left), traced on
# refs/myth/bnm_gridA/B_grid.png. Image px U = x, V = y, perspective tilt removed (V + 0.044 * (U - 12)) so the bore is V 330.
#  big carbon tube 12-990 (r 72 px) with a glowing bell mouth; gold top box 38-375 + carbon top housing 375-830 with a white
#  glow slot; gold constellation inlay on the tube; gold side truss 230-700 with a glowing energy wire; under rail + carbon
#  foregrip 520-575; gold lattice lower receiver 652-915 with a glow slot, trigger guard, carbon pistol grip; coil window
#  640-734 and orb chamber 865-950 cut through the tube; holo sight 734-915; gold collar 977-1015; engraved brass sleeve
#  1015-1215 with a diamond point; orange rear tube to 1355; rear top rail + carry/sight frame 1230-1325.
# Moving parts: SpinOrb (orb + cage in the chamber), PulseCoil (glowing coil), Trigger. 1343 px ~ 1150 mm -> 0.86 mm/px.
import os, math, random
from mathutils import Vector
GID, ASSETS, GLB = 'bnm', 'assets_leg_bnm', 'bnm.glb'
_d = os.path.dirname(os.path.abspath(__file__))
exec(open(os.path.join(_d, 'leg_common.py'), encoding='utf8').read())
PX0, PY0, MMPX = 12, 330, 0.86
C0 = (-0.58, 0, -0.03)
def rel(dx, dy, dz): return (C0[0] + dx * 1.25, C0[1] + dy * 1.25, C0[2] + dz * 1.25)
SHOTS = {'side': (rel(0.0, 2.0, 0.0), C0), 'hero': (rel(1.1, 1.3, 0.45), C0),
         'q_front_hi': (rel(1.1, 0.9, 0.7), C0), 'q_rear_hi': (rel(-1.1, 0.9, 0.7), C0),
         'q_front_low': (rel(1.1, -1.0, -0.38), C0), 'q_rear_right': (rel(-1.1, -1.1, 0.38), C0),
         'front': (rel(2.0, 0.0, 0.0), C0), 'rear': (rel(-2.0, 0.0, 0.0), C0),
         'top': (rel(0.0, 0.001, 2.0), C0), 'under': (rel(0.0, 0.001, -2.0), C0)}
GROUPS = {'upper': ['Receiver', 'Top', 'Optic', 'SpinOrb'], 'lower': ['Lower', 'Fore', 'Trigger', 'PulseCoil'], 'attach': ['Rear']}
exec(open(os.path.join(_d, 'fcb_helpers.txt'), encoding='utf8').read())
_src = open(os.path.join(_d, 'form3d.py'), encoding='utf8').read()   # lighter tube_path: 3 samples per span
_i = _src.index('def tube_path'); _j = _src.index('def gear_badge')
exec(_src[_i:_j].replace('for k in range(8):', 'for k in range(3):').replace('t = k / 8', 't = k / 3'))
BZ = 330
RT = 62.0          # main tube radius (mm)
RR = 41.0          # rear orange tube radius

def carbon_weave(m, light='#3c4456', scale=260.0):
    """woven carbon look: 3D checker (object space, ~3.8 mm cells) tints base colour + roughness; the bake captures it"""
    nt = m.node_tree; bs = next(n for n in nt.nodes if n.type == 'BSDF_PRINCIPLED')
    tc = nt.nodes.new('ShaderNodeTexCoord'); ck = nt.nodes.new('ShaderNodeTexChecker'); ck.inputs['Scale'].default_value = scale
    nt.links.new(tc.outputs['Object'], ck.inputs['Vector'])
    ck.inputs['Color1'].default_value = (0, 0, 0, 1); ck.inputs['Color2'].default_value = (1, 1, 1, 1)
    src = bs.inputs['Base Color'].links[0].from_socket if bs.inputs['Base Color'].links else None
    mx = nt.nodes.new('ShaderNodeMix'); mx.data_type = 'RGBA'; mx.blend_type = 'MIX'
    nt.links.new(ck.outputs['Fac'], mx.inputs[0]); mx.inputs[0].default_value = 0.0
    if src: nt.links.new(src, mx.inputs[6])
    else: mx.inputs[6].default_value = bs.inputs['Base Color'].default_value
    h = light.lstrip('#'); c = [((int(h[i:i + 2], 16) / 255) ** 2.2) for i in (0, 2, 4)]
    mx.inputs[7].default_value = (*c, 1); nt.links.new(mx.outputs[2], bs.inputs['Base Color'])
    rs = bs.inputs['Roughness'].links[0].from_socket if bs.inputs['Roughness'].links else None
    if rs:
        mr = nt.nodes.new('ShaderNodeMath'); mr.operation = 'MULTIPLY_ADD'; nt.links.new(ck.outputs['Fac'], mr.inputs[0])
        mr.inputs[1].default_value = -0.12; nt.links.new(rs, mr.inputs[2]); nt.links.new(mr.outputs[0], bs.inputs['Roughness'])
    return m

def materials():
    base_materials()
    M['cf'] = wornH('bnm_cf', '#0e0f12', '#16181d', metal=0.35, rough=0.3, wear='#5a5e68', edge=0.6, scratch=0.4, dirt=0.25, seed=16101)
    carbon_weave(M['cf'], '#232832', 420.0)
    M['gold'] = wornH('bnm_gold', '#c9a246', '#a8822e', metal=1.0, rough=0.18, wear='#fff0b8', edge=0.5, dirt=0.3, seed=16102)
    M['brass'] = wornH('bnm_brass', '#a8873e', '#7e6430', metal=1.0, rough=0.26, wear='#f0dca0', edge=0.6, dirt=0.45, seed=16103)
    M['stl'] = wornH('bnm_stl', '#4a4c52', '#3c3e44', metal=1.0, rough=0.3, wear='#c8cace', edge=0.7, scratch=0.7, dirt=0.3, seed=16104)
    M['org'] = wornH('bnm_org', '#b8562e', '#9a4424', metal=0.3, rough=0.4, wear='#e0a080', edge=0.6, scratch=0.5, dirt=0.35, seed=16105)
    M['blk'] = wornH('bnm_blk', '#121215', '#0c0c0e', metal=0.7, rough=0.4, wear='#55575e', edge=0.6, scratch=0.4, seed=16106)
    M['bron'] = wornH('bnm_bron', '#6a5434', '#4e3e26', metal=1.0, rough=0.32, wear='#d8c08a', edge=0.6, dirt=0.5, seed=16107)
    energy('fire', '#ff8a24', 8.0)
    energy('lens', '#ffb040', 3.0)
    energy('wht', '#fff0c8', 6.0)

GL = []; GP = []
def J(name, parts):
    keep = []
    for o in parts:
        if o is None: continue
        m = o.data.materials[0] if o.data.materials else None
        (GL if m in (M['lens'], M['wht']) else GP if m == M['fire'] else keep).append(o)
    return join(name, keep)
def PL(pts, sgn, d, m, t=1.8, ch=0.7): return mat(bevel(cprism('pl', cp(pts, 3), t, ch, sgn * d), 0.15, 1), m)
def wire(pts, y, m, r=0.7, n=4): return mat(tube_path('w', [Vector((X(x), y, Z(py))) for x, py in pts], r, m, n), m)
def scr(x, y, sgn, a, b, r=2.4, m=None): return mat(bevel(cyl('sc', P(x, y), r, *yy(sgn, a, b), 'Y', 10), 0.3, 1), m or M['stl'])
def ring(x0, x1, r, m, z=BZ, seg=36, lip=1.2):
    return mat(bevel(plathe('rg', [(X(x0), 0), (X(x0), r - lip), (X(x0) - lip, r), (X(x1) + lip, r), (X(x1), r - lip), (X(x1), 0)], seg, Z(z)), 0.3, 1), m)
def surf(x, a, r):            # point on a tube surface (a = angle around the bore, 0 = +Y side, pi/2 = top)
    return Vector((X(x), r * math.cos(a), Z(BZ) + r * math.sin(a)))

def filigree(x0, x1, ymid, amp, y, seed, r=0.6, m=None, n=4, curls=True):
    R = random.Random(seed); out = []; pts = []
    for i in range(15):
        x = x0 + (x1 - x0) * i / 14; pts.append((x, ymid + amp * math.sin(i * 1.3 + seed)))
    out.append(wire(pts, y, m or M['gold'], r, n))
    for i in (range(1, 14, 2) if curls else ()):
        x, py = pts[i]; s = R.choice((-1, 1)); c = []
        for k in range(6):
            a = k / 5 * 4.2; rr = 8 * (1 - k / 7); c.append((x + rr * math.cos(a) * 0.9, py + s * rr * math.sin(a)))
        out.append(wire(c, y, m or M['gold'], r * 0.75, n))
    return out

def scales(x0, y0, x1, y1, sgn, ysurf, d, m, h=1.6):
    """raised diamond scales (quilted armour) in a staggered grid on a side face"""
    out = []; r = d / 2; j = 0; y = y0 + r
    while y <= y1 - r + 0.1:
        x = x0 + r + (r if j % 2 else 0)
        while x <= x1 - r + 0.1:
            pts = [(x - r * 0.92, y), (x, y - r * 0.92), (x + r * 0.92, y), (x, y + r * 0.92)]
            out.append(mat(cprism('ds', cp(pts, 0.6), h / 2, h * 0.45, sgn * (ysurf + h / 2)), m)); x += d
        y += r; j += 1
    return out

def constellation(x0, x1, a0, a1, r, seed, n=9):
    """gold star-map inlay wrapped on the tube: dots joined by thin lines (own pattern)"""
    R = random.Random(seed); pts = [(R.uniform(x0, x1), R.uniform(a0, a1)) for _ in range(n)]; pts.sort()
    out = []
    for (xa, aa), (xb, ab) in zip(pts, pts[1:]):
        out.append(mat(tube_path('cl', [surf(xa, aa, r + 0.5), surf((xa + xb) / 2, (aa + ab) / 2, r + 0.5), surf(xb, ab, r + 0.5)], 0.7, M['gold'], 3), M['gold']))
    for x, a in pts:
        c = surf(x, a, r); out.append(mat(bevel(plathe('st', [(c.x + 1.6, 0), (c.x + 1.6, 3.4), (c.x - 1.6, 3.4), (c.x - 1.6, 0)], 8, c.z, c.y), 0.2, 1), M['gold']))
    return out

def lattice_sleeve(x0, x1, r, m):
    """engraved diamond lattice around the rear sleeve: two families of helical brass wires"""
    out = []
    for fam in (1, -1):
        for k in range(10):
            a0 = k / 10 * 2 * math.pi; pts = [surf(x0 + (x1 - x0) * i / 6, a0 + fam * i / 6 * 1.6, r + 0.6) for i in range(7)]
            out.append(mat(tube_path('lt', pts, 0.9, m, 4), m))
    return out

# ------------------------------------------------------------------ main tube (receiver)
def build_receiver():
    p = []
    t = plathe('Receiver', [(X(12), 0), (X(12), RT + 4), (X(20), RT + 6), (X(40), RT + 5), (X(46), RT), (X(990), RT), (X(990), 0)], 48, Z(BZ))
    cut(t, plathe('bore', [(X(4), 0), (X(4), RT - 7), (X(60), RT - 9), (X(80), 0)], 32, Z(BZ)))       # glowing bell mouth
    through(t, rrect(865, 297, 950, 362, 8), ch=1.2, hw=120)          # orb chamber window (both sides)
    through(t, rrect(640, 303, 734, 360, 8), ch=1.2, hw=120)          # coil window
    cut(t, plathe('hol', [(X(630), 0), (X(630), RT - 7), (X(960), RT - 7), (X(960), 0)], 32, Z(BZ)))
    p.append(mat(bevel(t, 0.8, 1), M['cf']))
    GP.append(mat(plathe('bg', [(X(72), 0), (X(72), RT - 9), (X(76), RT - 9), (X(76), 0)], 32, Z(BZ)), M['fire']))  # bore glow disc
    p.append(mat(bevel(plathe('bi', [(X(10), RT - 8), (X(10), RT - 5), (X(68), RT - 7), (X(68), RT - 10)], 32, Z(BZ)), 0.3, 1), M['blk']))
    for x in range(20, 64, 9): GP.append(mat(plathe('br', [(X(x), RT - 9.4), (X(x), RT - 8.2), (X(x + 3), RT - 8.2), (X(x + 3), RT - 9.4)], 32, Z(BZ)), M['fire']))
    # front lip + seams, rings in front of the windows
    p.append(mat(bevel(plathe('lip', [(X(10), RT - 6), (X(10), RT + 5.5), (X(12), RT + 6.5), (X(22), RT + 6.5), (X(22), RT - 6)], 48, Z(BZ)), 0.4, 1), M['blk']))
    p.append(ring(160, 166, RT + 1.2, M['blk'], lip=0.5))
    for x0, x1 in ((630, 640), (734, 744), (855, 865), (950, 960)): p.append(ring(x0, x1, RT + 2.0, M['gold'], lip=0.8))
    # window frames + screws
    for sgn in (1, -1):
        for (a, b, c, d) in ((865, 297, 950, 362), (640, 303, 734, 360)):
            fr = cprism('wf', cp(rrect(a - 7, b - 7, c + 7, d + 7, 12), 3), 2.6, 0.9, sgn * (RT - 3))
            cut(fr, cprism('wh', cp(rrect(a, b, c, d, 8), 3), 8.0, 1.0, sgn * (RT - 3)))
            p.append(mat(bevel(fr, 0.4, 1), M['gold']))
            for (x, y) in ((a - 2, b - 2), (c + 2, b - 2), (a - 2, d + 2), (c + 2, d + 2)): p.append(scr(x, y, sgn, RT - 6, RT + 0.6, 2.4, M['brass']))
        p += dstamp(['BOOMNIMYTE'], 800, 372, sgn, RT + 0.4, 70.0, M['gold'])
    p += constellation(400, 720, 0.1, 1.0, RT, 3, 16)
    p += constellation(400, 720, math.pi - 1.0, math.pi - 0.1, RT, 4, 16)
    p += constellation(760, 850, 0.3, 0.8, RT, 5, 5) + constellation(760, 850, math.pi - 0.8, math.pi - 0.3, RT, 6, 5)
    return J('Receiver', p)

# ------------------------------------------------------------------ top: gold front box + carbon housing
def build_top():
    p = []
    bx = oloft('Top', ostep(38, 52, 222, 262, 34.0, 6, 2, 40.0, 214, 262) + ostep(52, 344, 214, 262, 40.0, 8, 2, 40.0, 214, 262)
               + ostep(344, 375, 205, 262, 42.0, 8, 2, 42.0, 205, 262), crown=0.8, sh=0.5)
    p.append(mat(bx, M['gold']))
    for sgn in (1, -1):
        p.append(PL([(60, 238), (340, 238), (340, 244), (60, 244)], sgn, 40.2, M['blk'], 1.0, 0.3))
        p.append(scr(100, 228, sgn, 38.0, 41.6, 4.0, M['brass']))
        for x in range(120, 340, 44): p.append(PL([(x, 222), (x + 30, 222), (x + 30, 232), (x, 232)], sgn, 40.0, M['brass'], 1.4, 0.4))
    hs = oloft('hs', ostep(375, 392, 230, 266, 38.0, 8, 2, 46.0, 216, 266) + ostep(392, 830, 216, 266, 46.0, 12, 2, 44.0, 218, 266), crown=0.75, sh=0.5)
    p.append(mat(hs, M['cf']))
    for sgn in (1, -1):
        p.append(mat(gbox('GlowSlot', X(655), X(470), sgn * 44.2, sgn * 45.4, Z(236), Z(230)), M['wht']))
        p.append(PL([(462, 226), (664, 226), (664, 240), (462, 240)], sgn, 43.6, M['gold'], 1.2, 0.4))
        p.append(PL([(400, 254), (820, 254), (820, 260), (400, 260)], sgn, 44.4, M['gold'], 1.2, 0.3))
        p += filigree(690, 820, 238, 4, sgn * 45.2, 7 + (sgn > 0), 0.5, M['gold'], 3)
    for sgn in (1, -1):
        p.append(PL([(722, 222), (830, 220), (836, 262), (716, 264)], sgn, 46.0, M['gold'], 1.6, 0.6))
        p += filigree(726, 826, 242, 6, sgn * 47.8, 17 + (sgn > 0), 0.55, M['brass'])
    p.append(mat(gbox('GlowLamp', X(720), X(690), -6.0, 6.0, Z(214), Z(211)), M['fire']))
    # rear transition plate down onto the collar
    p.append(mat(bevel(cprism('tp', cp([(820, 218), (980, 238), (990, 262), (820, 266)], 6), 40.0, 4.0), 0.4, 1), M['gold']))
    for sgn in (1, -1): p += filigree(830, 970, 246, 4, sgn * 40.8, 11 + (sgn > 0), 0.5, M['brass'], 3)
    return J('Top', p)

def build_optic():
    p = []
    p.append(mat(bevel(cprism('om', cp([(792, 236), (872, 236), (866, 220), (798, 220)], 3), 16.0, 3.0), 0.4, 1), M['stl']))
    for x in (800, 852): p.append(mat(bevel(cprism('cl', cp([(x, 214), (x + 16, 214), (x + 16, 238), (x, 238)], 2), 19.0, 2.0), 0.3, 1), M['blk']))
    hood = cprism('oh', cp(rrect(736, 156, 884, 222, 22, 4), 2), 21.0, 6.0)
    through(hood, rrect(800, 168, 832, 210, 6), ch=0.8, hw=40)
    p.append(mat(bevel(hood, 0.5, 1), M['cf']))
    p.append(mat(bevel(plathe('ob', [(X(880), 0), (X(880), 26.0), (X(886), 28.0), (X(912), 28.0), (X(918), 24.0), (X(918), 0)], 24, Z(188)), 0.4, 1), M['gold']))
    p.append(mat(bevel(plathe('oc', [(X(904), 0), (X(904), 18.0), (X(920), 18.0), (X(920), 0)], 20, Z(188)), 0.3, 1), M['blk']))
    for sgn in (1, -1):
        p.append(PL([(744, 162), (878, 160), (878, 166), (744, 168)], sgn, 21.0, M['gold'], 1.4, 0.4))
        p.append(PL([(744, 214), (878, 214), (878, 220), (744, 220)], sgn, 21.0, M['gold'], 1.4, 0.4))
        p.append(PL([(838, 172), (874, 172), (874, 206), (838, 206)], sgn, 20.6, M['blk'], 1.2, 0.4))
        p += dstamp(['PYTM-UR', 'S7208'], 856, 182, sgn, 21.8, 30.0, M['gold'])
        p += filigree(842, 876, 200, 2, sgn * 21.9, 13 + (sgn > 0), 0.35, M['gold'], 3, False)
    for sgn in (1, -1):                                   # round reticle emblem on the side face + crosshair
        em = cyl('em', P(772, 189), 16.0, *yy(sgn, 20.0, 22.6), 'Y', 28); cut(em, cyl('eh', P(772, 189), 13.0, *yy(sgn, 21.4, 24.0), 'Y', 28))
        p.append(mat(bevel(em, 0.3, 1), M['gold']))
        p.append(mat(gbox('ch', X(786), X(758), sgn * 21.0, sgn * 22.2, Z(189.6), Z(188.4)), M['gold']))
        p.append(mat(gbox('cv', X(772.6), X(771.4), sgn * 21.0, sgn * 22.2, Z(203), Z(175)), M['gold']))
        p.append(mat(bevel(cyl('ed', P(772, 189), 3.0, *yy(sgn, 21.0, 22.8), 'Y', 12), 0.2, 1), M['gold']))
    lens = mat(gbox('OpticLens', X(828), X(824), -16.0, 16.0, Z(210), Z(168)), M['lens'])
    ret = mat(bevel(plathe('ret', [(X(822.5), 6.0), (X(822.5), 8.0), (X(822.0), 8.0), (X(822.0), 6.0)], 16, Z(189)), 0.05, 1), M['fire'])
    pv = Vector((X(825), 0.0, Z(238)))                   # ref sight is ~1.3x my first trace: grow it about the mount
    for o in p[3:] + [lens, ret]:
        for v in o.data.vertices: v.co = pv + (o.matrix_world @ v.co - pv) * 1.3
        o.location = (0, 0, 0); o.rotation_euler = (0, 0, 0); o.scale = (1, 1, 1)
    GL.append(lens); GP.append(ret)
    return J('Optic', p)

# ------------------------------------------------------------------ forend: side truss + rail + foregrip
def build_fore():
    p = []
    for sgn in (1, -1):
        pl = cprism('tr', cp([(232, 344), (700, 336), (700, 440), (260, 446), (232, 420)], 8), 2.2, 0.8, sgn * (RT + 6.0))
        through(pl, [(248, 350), (318, 350), (248, 426)], ch=0.5, hw=80)
        for k in range(3):                                 # three big V's (thin gold diagonals) like the ref
            x = 256 + k * 140
            through(pl, [(x + 16, 434), (x + 136, 434), (x + 76, 358)], ch=0.5, hw=80)
            through(pl, [(x + 92, 350), (x + 212, 350), (x + 152, 426)], ch=0.5, hw=80)
        p.append(mat(bevel(pl, 0.4, 1), M['gold']))
        p += filigree(260, 690, 452, 2, sgn * (RT - 6), 21 + (sgn > 0), 0.5, M['gold'], 3)
        for x in (246, 690): p.append(scr(x, 392, sgn, RT + 1, RT + 5.4, 3.6, M['brass']))
        # glowing energy wire snaking along the top edge of the truss into the coil window
        a0 = -0.28 if sgn > 0 else math.pi + 0.28; da = 0.09 * sgn
        GP.append(mat(tube_path('gw', [surf(400 + k * 30, a0 + da * math.sin(k * 1.3), RT + 1.6) for k in range(9)] + [surf(632, a0 + 0.3 * sgn, RT + 1.2)], 2.4, M['fire'], 6), M['fire']))
        p.append(mat(bevel(cprism('gk', cp(rrect(612, 300, 640, 336, 4), 2), 4.0, 1.2, sgn * (RT + 1.0)), 0.3, 1), M['gold']))
    rail = oloft('rail', ostep(230, 646, 440, 466, 26.0, 4, 6, 26.0, 440, 466), crown=0.85)
    for x in range(260, 640, 14): cut(rail, gbox('rt', X(x + 7), X(x), -30.0, 30.0, Z(470), Z(460)))
    p.append(mat(rail, M['gold']))
    p.append(mat(bevel(cprism('rs', cp([(214, 420), (240, 410), (240, 466), (222, 470)], 4), 28.0, 3.0), 0.4, 1), M['gold']))
    # carbon vertical foregrip with gold collar + knurled cap
    fg = cprism('fg', cp([(522, 466), (578, 466), (576, 520), (572, 612), (526, 612), (522, 520)], 10), 15.0, 5.0)
    p.append(mat(bevel(fg, 0.6, 1), M['cf']))
    p.append(mat(bevel(cprism('fc', cp([(518, 462), (582, 462), (582, 476), (518, 476)], 3), 18.0, 3.0), 0.4, 1), M['gold']))
    p.append(mat(bevel(plathe('fk', [(X(527), 0), (X(527), 14.0), (X(530), 17.0), (X(568), 17.0), (X(571), 14.0), (X(571), 0)], 16, Z(625)), 0.3, 1), M['gold']))
    for sgn in (1, -1):
        for k in range(6): p.append(PL([(532, 500 + k * 16), (568, 500 + k * 16), (568, 504 + k * 16), (532, 504 + k * 16)], sgn, 14.4, M['blk'], 0.8, 0.2))
    return J('Fore', p)

# ------------------------------------------------------------------ lower receiver, trigger guard, pistol grip
def build_lower():
    p = []
    fr = oloft('Lower', ostep(652, 670, 372, 470, 30.0, 6, 8, 36.0, 368, 478) + ostep(670, 915, 368, 478, 36.0, 8, 8, 34.0, 368, 476), crown=0.75, sh=0.5)
    pocket(fr, rrect(702, 382, 793, 406, 6), 36.0, depth=6.0, sides=(1, -1), ch=0.6)
    p.append(mat(fr, M['blk']))
    for sgn in (1, -1):
        p.append(PL([(652, 368), (915, 368), (915, 374), (652, 374)], sgn, 36.2, M['gold'], 1.2, 0.4)); p.append(PL([(668, 472), (915, 470), (915, 477), (668, 478)], sgn, 34.4, M['gold'], 1.2, 0.4))
        GP.append(mat(gbox('GlowLow', X(791), X(704), sgn * 31.0, sgn * 31.8, Z(404), Z(384)), M['fire']))
        ins = cprism('li', cp(rrect(806, 386, 905, 468, 8), 3), 1.6, 0.6, sgn * 35.8)
        p.append(mat(bevel(ins, 0.3, 1), M['gold']))
        p += scales(810, 392, 902, 464, sgn, 37.4, 11, M['blk'])
        p.append(PL(rrect(668, 410, 800, 472, 6), sgn, 35.4, M['gold'], 1.2, 0.4)); p += scales(672, 414, 796, 468, sgn, 36.6, 10, M['blk'])
        p += filigree(672, 800, 432, 6, sgn * 37.0, 31 + (sgn > 0), 0.6, M['brass'])
        p += filigree(672, 800, 452, 3, sgn * 37.0, 33 + (sgn > 0), 0.45, M['brass'], 3)
        for x, y in ((664, 380), (664, 466), (910, 380)): p.append(scr(x, y, sgn, 30.0, 37.4, 3.0, M['brass']))
    # trigger guard frame (open loop) + mag-well block
    tg = cprism('tg', cp([(712, 476), (832, 476), (832, 548), (722, 552), (712, 540)], 6), 13.0, 3.0)
    through(tg, rrect(736, 482, 826, 532, 8), ch=0.6, hw=40)
    p.append(mat(bevel(tg, 0.4, 1), M['gold']))
    for sgn in (1, -1): p += filigree(716, 760, 520, 4, sgn * 13.6, 41 + (sgn > 0), 0.4, M['brass'], 3, False)
    # carbon pistol grip, raked, gold base + backstrap plate
    gp = cprism('gp', cp([(826, 476), (908, 476), (918, 520), (936, 600), (946, 640), (942, 660), (880, 668), (866, 636), (850, 570), (836, 520)], 14), 18.0, 6.5)
    p.append(mat(bevel(gp, 0.6, 1), M['cf']))
    p.append(mat(bevel(cprism('gb', cp([(872, 650), (946, 642), (952, 666), (878, 676)], 4), 19.0, 3.0), 0.4, 1), M['gold']))
    for sgn in (1, -1):
        p.append(PL([(904, 486), (912, 520), (924, 600), (916, 600), (904, 522), (896, 486)], sgn, 17.2, M['gold'], 1.2, 0.4))
        for k in range(6):
            y = 520 + k * 18; x = 846 + (y - 476) * 0.16
            p.append(PL([(x, y), (x + 48, y), (x + 48, y + 3), (x, y + 3)], sgn, 17.0, M['blk'], 0.8, 0.2))
    return J('Lower', p)

TRG = [(790, 484), (804, 484), (808, 508), (800, 524), (792, 518), (796, 500)]

# ------------------------------------------------------------------ rear: collar, lattice sleeve, orange tube, rail + frame
def build_rear():
    p = []
    p.append(mat(bevel(plathe('col', [(X(975), 0), (X(975), RT + 2), (X(980), RT + 6), (X(1010), RT + 6), (X(1015), RT + 1), (X(1022), 50.0), (X(1022), 0)], 48, Z(BZ)), 0.5, 1), M['gold']))
    for x in range(984, 1008, 7): p.append(ring(x, x + 3, RT + 7.4, M['brass'], lip=0.5))
    ot = plathe('ot', [(X(1015), 0), (X(1015), RR), (X(1330), RR), (X(1345), RR - 6), (X(1355), RR - 18), (X(1357), 0)], 40, Z(BZ))
    p.append(mat(bevel(ot, 0.5, 1), M['org']))
    for x in (1240, 1290): p.append(ring(x, x + 3, RR + 0.8, M['blk'], lip=0.4))
    for sgn in (1, -1):
        for x in (1230, 1270, 1310): p.append(mat(bevel(cprism('od', cp(rrect(x, 300, x + 26, 310, 4), 1.5), 1.2, 0.4, sgn * (RR - 0.4)), 0.2, 1), M['blk']))
    # brass sleeve with diamond lattice + pointed tip (front half of the orange tube)
    sv = plathe('sv', [(X(1015), 0), (X(1015), RR + 6), (X(1180), RR + 6), (X(1215), RR + 1.5), (X(1215), 0)], 40, Z(BZ))
    for k in range(6):                                     # lattice windows show the orange tube through the sleeve
        a = k / 6 * 2 * math.pi
        for x in (1040, 1100):
            b = gbox('lw', X(x + 44), X(x), -9.0, 9.0, -80.0, 80.0); b.rotation_euler = (a + math.pi / 2, 0, 0); b.location = (0, 0, Z(BZ))
            bpy.context.view_layer.update(); bpy.ops.object.select_all(action='DESELECT'); b.select_set(True); bpy.context.view_layer.objects.active = b
            bpy.ops.object.transform_apply(location=True, rotation=True); cut(sv, b)
    p.append(mat(bevel(sv, 0.5, 1), M['bron']))
    p += lattice_sleeve(1020, 1175, RR + 6, M['brass'])
    for k in range(8):                                     # diamond point teeth at the sleeve's rear edge
        a = k / 8 * 2 * math.pi
        p.append(mat(tube_path('dp', [surf(1170, a - 0.18, RR + 6.4), surf(1222, a, RR + 1.0), surf(1170, a + 0.18, RR + 6.4)], 1.6, M['gold'], 4), M['gold']))
    # rear top rail on posts + carry / sight frame
    rl = oloft('rr', ostep(990, 1330, 256, 266, 9.0, 2, 2, 9.0, 256, 266), crown=0.9)
    p.append(mat(rl, M['gold']))
    for x in (1030, 1130, 1220, 1310): p.append(mat(bevel(cprism('rp', cp([(x, 264), (x + 10, 264), (x + 10, 290), (x, 290)], 2), 5.0, 1.0), 0.3, 1), M['gold']))
    fr = cprism('cf', cp([(1232, 230), (1322, 226), (1326, 258), (1316, 258), (1312, 238), (1244, 240), (1242, 258), (1232, 258)], 3), 16.0, 2.0)
    p.append(mat(bevel(fr, 0.4, 1), M['gold']))
    # lower strip under the sleeve + hanging lug
    p.append(mat(bevel(cprism('ls', cp([(915, 366), (1124, 362), (1110, 392), (915, 396)], 5), 22.0, 3.0), 0.4, 1), M['gold']))
    for sgn in (1, -1): p += filigree(930, 1100, 380, 4, sgn * 22.6, 51 + (sgn > 0), 0.5, M['brass'], 3)
    p.append(mat(bevel(cprism('lg', cp([(1012, 392), (1040, 392), (1044, 428), (1030, 436), (1016, 428)], 4), 8.0, 2.0), 0.4, 1), M['gold']))
    return J('Rear', p)

# ------------------------------------------------------------------ moving glow parts
def build_orb():
    p = [mat(plathe('orb', [(X(907) + 26, 0), (X(907) + 18, 18.0), (X(907), 25.0), (X(907) - 18, 18.0), (X(907) - 26, 0)], 24, Z(BZ)), M['fire'])]
    for k in range(3):                                     # gimbal cage rings around the orb
        r = mat(bevel(plathe('cg', [(2.0, 27.0), (2.0, 30.0), (-2.0, 30.0), (-2.0, 27.0)], 32, 0.0), 0.2, 1), M['gold'])
        r.rotation_euler = (0, 0, math.radians(30 + k * 60)); r.location = (X(907), 0, Z(BZ))
        bpy.context.view_layer.update(); bpy.ops.object.select_all(action='DESELECT'); r.select_set(True); bpy.context.view_layer.objects.active = r
        bpy.ops.object.transform_apply(location=True, rotation=True); p.append(r)
    p.append(mat(bevel(plathe('ax', [(X(870), 0), (X(870), 4.0), (X(944), 4.0), (X(944), 0)], 12, Z(BZ)), 0.2, 1), M['stl']))
    return join('SpinOrb', p)

def build_coil():
    p = [mat(bevel(plathe('cc', [(X(642), 0), (X(642), 12.0), (X(732), 12.0), (X(732), 0)], 16, Z(BZ)), 0.3, 1), M['blk'])]
    for x in range(648, 728, 9):
        p.append(mat(plathe('cw', [(X(x), 12.0), (X(x), 22.0), (X(x + 5), 22.0), (X(x + 5), 12.0)], 24, Z(BZ)), M['fire']))
    for x in (642, 726): p.append(mat(bevel(plathe('ce', [(X(x), 0), (X(x), 28.0), (X(x + 6), 28.0), (X(x + 6), 0)], 24, Z(BZ)), 0.3, 1), M['gold']))
    return join('PulseCoil', p)

def build_all():
    materials()
    O = {}
    O['Receiver'] = build_receiver(); O['Top'] = build_top(); O['Optic'] = build_optic(); O['Fore'] = build_fore()
    O['Lower'] = build_lower(); O['Rear'] = build_rear(); O['SpinOrb'] = build_orb(); O['PulseCoil'] = build_coil()
    O['GlowCore'] = join('GlowCore', GP)
    O['GlowLens'] = join('GlowLens', GL)
    O['Trigger'] = mat(bevel(cprism('Trigger', cp(TRG, 1.0), 3.0, 0.8), 0.2, 1), M['gold'])
    tri_report(O)
    par = {n: 'Receiver' for n in O if n != 'Receiver'}
    return finish(O, 'Rifle', par, {'Trigger': P3(798, 500), 'SpinOrb': P3(907, BZ), 'PulseCoil': P3(687, BZ)})

run(build_all, 'bnm')
