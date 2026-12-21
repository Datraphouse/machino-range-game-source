# VILE LEAD ("Hammerhead") - Mythic viper belt-fed light machine gun.
# Refs: "Vile Lead ref.jpg" (left/right profile, top, rear) + "Vile Lead.jpg" (3/4). Traced on refs/myth/vld_grid.png (left profile x1.6, muzzle left).
# Scale: muzzle U15 -> butt U1345 = 1330 px ~ 1104 mm -> 0.83 mm/px. Bore V 162.
# REAL-GUN SIZING (user: must look like an actual gun and fit Machino's hands): pistol grip 100 mm tall x 50 mm deep x 30 mm wide,
# trigger reach ~70 mm, trigger guard opening 42 x 38 mm, handguard 62 mm wide x 128 mm tall, LMG receiver 68 mm wide.
# Signature features: heat-blued muzzle device + slotted front collar, jade snake-scale top tube + coiled viper relief, twin green glow vents,
# green port ring, forward hand-stop block, stepped receiver top cover, belt feed window with green-tipped brass rounds, small green
# reflex optic, rear-sight drum block with snake head, twin carbon drums with snake-coil faces + brass rims, rubber pistol grip,
# skeleton stock with ribbed butt pad.  Moving parts: SpinDrum (drum faces), RecoilBolt (charging handle), Mag (drums + belt), Trigger.
import os, math, random
import bpy
from mathutils import Vector, Matrix
GID, ASSETS, GLB = 'vld', 'assets_leg_vld', 'vld.glb'
_d = os.path.dirname(os.path.abspath(__file__))
exec(open(os.path.join(_d, 'leg_common.py'), encoding='utf8').read())
PX0, PY0, MMPX = 15, 162, 0.83
C0 = (-0.52, 0, -0.05)
def rel(dx, dy, dz): return (C0[0] + dx * 1.45, C0[1] + dy * 1.45, C0[2] + dz * 1.45)
SHOTS = {'side': (rel(0.0, 2.0, 0.0), C0), 'hero': (rel(1.1, 1.3, 0.45), C0),
         'q_front_hi': (rel(1.1, 0.9, 0.7), C0), 'q_rear_hi': (rel(-1.1, 0.9, 0.7), C0),
         'q_front_low': (rel(1.1, -1.0, -0.38), C0), 'q_rear_right': (rel(-1.1, -1.1, 0.38), C0),
         'front': (rel(2.0, 0.0, 0.0), C0), 'rear': (rel(-2.0, 0.0, 0.0), C0),
         'top': (rel(0.0, 0.001, 2.0), C0), 'under': (rel(0.0, 0.001, -2.0), C0)}
GROUPS = {'upper': ['Barrels', 'Handguard', 'Receiver', 'RecoilBolt', 'Optic', 'GlowVents', 'GlowLens'], 'lower': ['Lower', 'Mag', 'SpinDrum', 'Trigger'], 'attach': ['Stock']}
exec(open(os.path.join(_d, 'fcb_helpers.txt'), encoding='utf8').read())
_src = open(os.path.join(_d, 'form3d.py'), encoding='utf8').read()
_i = _src.index('def tube_path'); _j = _src.index('def gear_badge')
exec(_src[_i:_j].replace('for k in range(8):', 'for k in range(2):').replace('t = k / 8', 't = k / 2'))
DCX, DCV, DR, DY0, DY1 = 818, 332, 72.0, 30.0, 86.0     # drums: centre U/V, radius mm, inner/outer face y (each side)
random.seed(7311)

def materials():
    base_materials()
    M['gm'] = wornH('vld_gm', '#3a3d42', '#2e3135', metal=0.95, rough=0.34, wear='#8e939a', edge=0.75, scratch=0.55, dirt=0.45, seed=73101)
    M['blk'] = wornH('vld_blk', '#1c1e21', '#141618', metal=0.8, rough=0.42, wear='#55595f', edge=0.6, scratch=0.4, dirt=0.4, seed=73102)
    M['grn'] = wornH('vld_grn', '#1f6b4c', '#17543b', metal=0.75, rough=0.3, wear='#7fd6ad', edge=0.55, scratch=0.35, dirt=0.35, seed=73103)   # jade snake paint
    M['brs'] = wornH('vld_brs', '#b38a45', '#8e6c33', metal=1.0, rough=0.25, wear='#ecd197', edge=0.5, scratch=0.4, dirt=0.3, seed=73104)
    M['blu'] = wornH('vld_blu', '#4f5a78', '#6a5470', metal=1.0, rough=0.22, wear='#b9a98a', edge=0.6, scratch=0.4, dirt=0.3, seed=73105)  # heat-blued muzzle
    M['rub'] = wornH('vld_rub', '#18191b', '#101112', metal=0.0, rough=0.8, wear='#3e4044', edge=0.5, dirt=0.35, seed=73106)
    M['cf'] = wornH('vld_cf', '#202226', '#17191c', metal=0.35, rough=0.33, wear='#4c5056', edge=0.4, dirt=0.25, seed=73107)
    M['tip'] = wornH('vld_tip', '#2f9c62', '#227a4c', metal=0.8, rough=0.3, wear='#9be8bf', edge=0.4, seed=73108)
    carbon(M['cf'])
    energy('lens', '#1f8a5a', 1.2); energy('vg', '#30ff86', 3.4)

def carbon(m, scale=260.0):
    nt = m.node_tree; bs = next(n for n in nt.nodes if n.type == 'BSDF_PRINCIPLED')
    tc = nt.nodes.new('ShaderNodeTexCoord'); ck = nt.nodes.new('ShaderNodeTexChecker'); ck.inputs['Scale'].default_value = scale
    nt.links.new(tc.outputs['Object'], ck.inputs['Vector']); ck.inputs['Color1'].default_value = (0.012, 0.013, 0.015, 1); ck.inputs['Color2'].default_value = (0.045, 0.048, 0.054, 1)
    nt.links.new(ck.outputs['Color'], bs.inputs['Base Color'])

GL = []; GP = []
def J(name, parts):
    keep = []
    for o in parts:
        if o is None: continue
        m = o.data.materials[0] if o.data.materials else None
        (GL if m == M['lens'] else GP if m == M['vg'] else keep).append(o)
    return join(name, keep)
def PL(pts, sgn, d, m, t=1.4, ch=0.5): return mat(bevel(cprism('pl', cp(pts, 2), t, ch, sgn * d), 0.15, 1), m)
def wire(pts, y, m, r=0.7, n=5): return mat(tube_path('w', [Vector((X(x), y, Z(py))) for x, py in pts], r, m, n), m)
def scr(x, y, sgn, a, b, r=1.8, m=None, n=8): return mat(bevel(cyl('sc', P(x, y), r, *yy(sgn, a - 4.0, b), 'Y', n), 0.25, 1), m or M['blk'])
def rotX(o, a, zc, yc=0.0):
    o.data.transform(Matrix.Translation((0, yc, zc)) @ Matrix.Rotation(a, 4, 'X') @ Matrix.Translation((0, -yc, -zc))); return o
def text_plate(txt, ux, vy, size_px, sgn, d, m, ext=0.25):
    cu = bpy.data.curves.new('tx', 'FONT'); cu.body = txt; cu.size = size_px * MMPX; cu.extrude = ext; cu.align_x = 'CENTER'; cu.align_y = 'CENTER'
    ob = bpy.data.objects.new('tx', cu); bpy.context.scene.collection.objects.link(ob)
    ob.rotation_euler = (math.pi / 2, 0, math.pi if sgn > 0 else 0); ob.location = (X(ux), sgn * d, Z(vy))
    dg = bpy.context.evaluated_depsgraph_get(); me = bpy.data.meshes.new_from_object(ob.evaluated_get(dg)); me.transform(ob.matrix_world)
    bpy.data.objects.remove(ob); bpy.data.curves.remove(cu)
    o = bpy.data.objects.new('tx', me); bpy.context.scene.collection.objects.link(o)
    return mat(o, m)
def spl(pts, n=4):
    P_ = pts + pts[:3]; out = []
    for i in range(len(pts)):
        p0, p1, p2, p3 = P_[i], P_[i + 1], P_[i + 2], P_[i + 3]
        for k in range(n):
            t = k / n; t2, t3 = t * t, t * t * t
            out.append(tuple(0.5 * (2 * p1[j] + (-p0[j] + p2[j]) * t + (2 * p0[j] - 5 * p1[j] + 4 * p2[j] - p3[j]) * t2 + (-p0[j] + 3 * p1[j] - 3 * p2[j] + p3[j]) * t3) for j in (0, 1)))
    return out

# ------------------------------------------------------------------ barrel + muzzle device + gas tube
def build_barrels():
    p = []; zc = Z(162)
    p.append(mat(bevel(plathe('Barrels', [(X(15), 6.5), (X(15), 16.5), (X(19), 18.6), (X(96), 18.6), (X(100), 16.0), (X(100), 6.5)], 32, zc), 0.4, 1), M['blu']))
    for k in range(4): p.append(mat(plathe('mb', [(X(28 + k * 17), 18.0), (X(28 + k * 17), 19.3), (X(36 + k * 17), 19.3), (X(36 + k * 17), 18.0)], 32, zc), M['blu']))   # muzzle ribs
    p.append(mat(plathe('bo', [(X(14), 0), (X(14), 7.0), (X(80), 7.0), (X(80), 0)], 16, zc), M['blk']))                     # bore
    p.append(mat(bevel(plathe('col', [(X(96), 9), (X(96), 21), (X(100), 23.5), (X(132), 23.5), (X(136), 21), (X(136), 9)], 24, zc), 0.5, 1), M['gm']))   # front collar
    p.append(mat(plathe('bar', [(X(130), 0), (X(130), 12.5), (X(200), 12.5), (X(200), 0)], 20, zc), M['gm']))
    p.append(mat(bevel(plathe('gas', [(X(92), 0), (X(92), 6.0), (X(140), 6.0), (X(140), 0)], 12, Z(188)), 0.4, 1), M['blk']))
    p.append(mat(bevel(cyl('gb', P(115, 176), 5.0, -9.0, 9.0, 'Y', 10), 0.3, 1), M['gm']))
    for sgn in (1, -1):
        for k in range(3): p.append(mat(bevel(cprism('cs', cp(rrect(104 + k * 10, 150, 110 + k * 10, 174, 1.5), 0.5), 2.0, 0.6, sgn * 22.8), 0.2, 1), M['blk']))   # collar slots
    return J('Barrels', p)

# ------------------------------------------------------------------ handguard: snake-scale top tube, glow vents, port ring, viper relief, hand stop
def build_handguard():
    p = []
    st = (ostep(135, 196, 128, 256, 32.0, 20, 16, 37.0, 128, 265) + ostep(196, 196, 128, 265, 37.0, 20, 16, 37.0, 140, 265) + ostep(196, 450, 140, 265, 37.0, 20, 16, 37.0, 140, 265)
          + ostep(450, 450, 140, 265, 37.0, 20, 16, 37.0, 112, 265) + ostep(450, 545, 112, 265, 37.0, 20, 16, 37.0, 112, 265))
    hg = oloft('Handguard', st, crown=0.8, sh=0.5)
    for k in range(4): through(hg, rrect(330 + k * 46, 246, 362 + k * 46, 254, 2), ch=0.4, hw=60)   # lower cooling slots (see-through)
    p.append(mat(hg, M['gm']))
    # jade scale tube along the top (proud, rounded) with scale edges
    p.append(mat(bevel(plathe('tube', [(X(190), 0), (X(190), 18.0), (X(200), 22.0), (X(440), 22.0), (X(452), 18.0), (X(452), 0)], 28, Z(137), 0), 0.4, 1), M['grn']))
    for c in range(14):
        x = 214 + c * 16.5
        for k in range(10):
            a = math.pi * (0.1 + 0.8 * k / 9); r = 23.9
            for sgn in (1, -1):
                pass
        for sgn in (1, -1):                                             # scale arcs on the tube flanks (two rows, staggered)
            for row, (a0) in enumerate((0.95, 0.45)):
                off = 8.25 if row else 0
                pts = []
                for k in range(6):
                    t = k / 5; ang = a0 + 0.38 * math.sin(math.pi * t)
                    pts.append(Vector((X(x + off + 14 * t), sgn * 22.4 * math.cos(ang), Z(137) + 22.4 * math.sin(ang))))
                p.append(mat(tube_path('sc', pts, 0.55, M['blk'], 4), M['blk']))
    for sgn in (1, -1):
        d = 37.4
        p.append(PL([(150, 150), (330, 150), (340, 160), (340, 186), (150, 186)], sgn, d, M['gm'], 1.2, 0.4))          # front side plate
        p.append(PL(rrect(190, 156, 312, 182, 3), sgn, d + 0.9, M['blk'], 0.8, 0.3))                                     # vent bezel
        for row in (0, 1):
            for k in range(2): p.append(PL(rrect(198 + k * 56, 158 + row * 12, 246 + k * 56, 166 + row * 12, 2), sgn, d + 1.6, M['vg'], 0.3, 0.05))
        p.append(PL([(150, 196), (520, 196), (540, 206), (540, 240), (150, 240)], sgn, d - 0.2, M['gm'], 1.0, 0.4))
        p.append(wire([(150, 192), (545, 192)], sgn * (d + 0.4), M['blk'], 0.6))                                       # panel seam
        p.append(mat(bevel(cyl('pr', P(485, 245), 12.0, *yy(sgn, d - 2, d + 2.2), 'Y', 24), 0.5, 1), M['grn']))         # green port ring
        p.append(mat(cyl('pri', P(485, 245), 7.0, *yy(sgn, d - 1, d + 2.6), 'Y', 18), M['blk']))
        # coiled viper relief climbing onto the tube
        body = [(442, 150), (470, 160), (505, 168), (540, 166), (568, 152), (580, 138), (572, 128), (556, 132)]
        p.append(wire(body, sgn * (d + 1.6), M['grn'], 4.4, 8))
        p.append(PL([(452, 172), (470, 168), (486, 176), (476, 186), (456, 184)], sgn, d + 1.0, M['grn'], 2.2, 0.8))   # head
        p.append(scr(468, 176, sgn, d + 1.0, d + 3.6, 1.5, M['vg'], 8))                                                 # eye
        for (x, y) in ((146, 214), (146, 232), (530, 214), (530, 232)): p.append(scr(x, y, sgn, d - 1, d + 1.4))
    p.append(mat(bevel(gbox('ftr', X(196), X(140), -10.0, 10.0, Z(128), Z(120)), 0.4, 1), M['blk']))           # front top rail ahead of the scale tube
    for k in range(3): p.append(mat(gbox('ftt', X(150 + k * 16) - 2.5, X(150 + k * 16) + 2.5, -10.6, 10.6, Z(122), Z(116)), M['gm']))
    p.append(mat(bevel(gbox('fsb', X(160), X(144), -5.0, 5.0, Z(121.5), Z(98)), 0.4, 1), M['gm']))                   # front sight post
    # forward hand-stop / bipod block under the receiver front (the support hand sits here)
    hs = cprism('hs', cp([(535, 248), (690, 248), (690, 296), (560, 300), (540, 290)], 4), 24.0, 9.0)
    for k in range(5): through(hs, rrect(590 + k * 18, 268, 600 + k * 18, 288, 2), ch=0.3, hw=4.0) if False else None
    p.append(mat(bevel(hs, 0.5, 1), M['blk']))
    for k in range(5):
        for sgn in (1, -1): p.append(PL(rrect(590 + k * 18, 266, 600 + k * 18, 290, 2), sgn, 22.0, M['rub'], 1.6, 0.6))   # grip pads
    p.append(mat(bevel(gbox('rl', X(545), X(140), -9.0, 9.0, Z(272), Z(262)), 0.5, 1), M['blk']))                       # bottom rail
    for k in range(19): p.append(mat(gbox('rt', X(158 + k * 20), X(150 + k * 20), -9.6, 9.6, Z(274), Z(266)), M['blk']))
    return J('Handguard', p)

# ------------------------------------------------------------------ receiver: stepped top cover, feed window, plates, text, charging slot
def build_receiver():
    p = []
    st = (ostep(545, 620, 98, 238, 41.0, 22, 16, 41.0, 98, 238) + ostep(620, 620, 98, 238, 41.0, 22, 16, 42.0, 88, 238) + ostep(620, 700, 88, 238, 42.0, 22, 16, 42.0, 88, 238)
          + ostep(700, 700, 88, 238, 42.0, 22, 16, 42.0, 70, 238) + ostep(700, 910, 70, 238, 42.0, 22, 16, 42.0, 70, 238)
          + ostep(910, 910, 70, 238, 42.0, 22, 16, 42.0, 80, 238) + ostep(910, 980, 80, 238, 42.0, 22, 16, 41.0, 80, 236)
          + ostep(980, 980, 80, 236, 41.0, 22, 16, 40.0, 90, 236) + ostep(980, 1050, 90, 236, 40.0, 20, 16, 38.0, 90, 234)
          + ostep(1050, 1050, 90, 234, 38.0, 18, 14, 34.0, 100, 228) + ostep(1050, 1102, 100, 228, 34.0, 16, 12, 30.0, 100, 214))
    rc = oloft('Receiver', st, crown=0.82, sh=0.5)
    through(rc, rrect(745, 92, 900, 226, 5), ch=1.0, hw=60)          # belt feed window (rounds show through)
    through(rc, rrect(606, 138, 704, 150, 3), ch=0.5, hw=60)         # charging-handle slot
    p.append(mat(rc, M['gm']))
    p.append(mat(bevel(gbox('tray', X(900), X(745), -30.0, 30.0, Z(226), Z(218)), 0.4, 1), M['blk']))   # feed-tray floor
    p.append(mat(gbox('tbk', X(904), X(742), -1.5, 1.5, Z(232), Z(86)), M['blk']))                            # centre divider (no see-through behind the belt)
    for sgn in (1, -1):
        d = 42.4
        p.append(PL([(740, 86), (905, 86), (905, 232), (740, 232), (740, 228), (900, 228), (900, 90), (744, 90), (744, 228), (740, 228)], sgn, d, M['grn'], 1.0, 0.3) if False else None)
        p.append(wire([(742, 88), (903, 88), (903, 230), (742, 230), (742, 88)], sgn * (d + 0.3), M['grn'], 1.2, 6))   # jade window frame
        p.append(PL([(912, 84), (1046, 96), (1046, 150), (912, 150)], sgn, d, M['gm'], 1.6, 0.6))                        # rear top-cover plate
        p.append(scr(930, 128, sgn, d, d + 2.6, 4.2, M['gm'], 14))
        p.append(PL(rrect(560, 112, 700, 132, 3), sgn, d, M['gm'], 1.4, 0.5))
        p.append(PL(rrect(930, 168, 1040, 200, 3), sgn, d - 0.6, M['blk'], 1.2, 0.4))
        p.append(text_plate('VILE LEAD  .308', 985, 184, 10, sgn, d + 0.75, M['gm'], 0.2))
        p.append(text_plate('HAMMERHEAD LMG-7', 640, 210, 8, sgn, d + 0.25, M['blk'], 0.2))
        p.append(PL([(560, 160), (735, 160), (735, 200), (560, 200)], sgn, d - 0.4, M['blk'], 0.8, 0.3))
        p.append(PL([(1052, 150), (1098, 150), (1098, 168), (1052, 168)], sgn, 31.0, M['blk'], 1.2, 0.4))                  # sling loop plate
        for (x, y) in ((580, 150), (722, 126), (916, 102), (1040, 112), (916, 222), (1030, 212), (566, 228), (730, 228)): p.append(scr(x, y, sgn, d - 1, d + 1.4))
    # top rail under the optic
    p.append(mat(bevel(gbox('tr', X(905), X(740), -11.0, 11.0, Z(70), Z(62)), 0.5, 1), M['blk']))
    for k in range(9): p.append(mat(gbox('tt', X(754 + k * 18) - 2.5, X(754 + k * 18) + 2.5, -11.6, 11.6, Z(64), Z(58)), M['gm']))
    for k in range(5): p.append(mat(bevel(cprism('cr', cp([(918 + k * 26, 74 + k * 3.6), (934 + k * 26, 76 + k * 3.6), (934 + k * 26, 82 + k * 3.6), (918 + k * 26, 80 + k * 3.6)], 1), 22.0, 2.0), 0.3, 1), M['blk']))   # top-cover grip ribs
    p.append(mat(bevel(cprism('hinge', cp(rrect(700, 66, 740, 76, 3), 1), 30.0, 3.0), 0.3, 1), M['gm']))
    for sgn in (1, -1): p.append(scr(720, 71, sgn, 30.0, 33.0, 3.0, M['gm'], 10))
    # rear sight block with flip drum + snake head
    p.append(mat(bevel(cprism('rsb', cp([(560, 98), (568, 70), (700, 64), (706, 98)], 4), 20.0, 4.0), 0.4, 1), M['gm']))
    p.append(mat(bevel(plathe('rsd', [(X(690), 0), (X(690), 13.0), (X(632), 13.0), (X(632), 0)], 18, Z(80)), 0.4, 1), M['blk']))
    for k in range(12):
        a = k * 2 * math.pi / 12; t = gbox('rk', X(686), X(636), -0.9, 0.9, Z(80) + 12.6, Z(80) + 14.0); p.append(mat(rotX(t, a, Z(80)), M['gm']))
    p.append(wire([(548, 96), (556, 78), (572, 70), (590, 74), (598, 86)], 0, M['grn'], 6.0, 8))
    p.append(mat(bevel(cprism('sh', cp([(584, 68), (606, 66), (614, 76), (598, 82)], 2), 9.0, 2.5), 0.3, 1), M['grn']))
    return J('Receiver', p)

def build_bolt():
    p = [mat(bevel(cprism('RecoilBolt', cp(rrect(612, 140, 640, 148, 2), 0.5), 6.0, 1.0, 42.0), 0.3, 1), M['gm'])]    # handle carrier
    p.append(mat(bevel(cyl('kn', P(626, 144), 6.0, 46.0, 56.0, 'Y', 14), 0.6, 1), M['blk']))                            # knob
    p.append(mat(bevel(cyl('kn2', P(626, 144), 4.0, 44.0, 48.0, 'Y', 12), 0.3, 1), M['gm']))
    return J('RecoilBolt', p)

def build_optic():
    p = []; zc = Z(32)
    p.append(mat(bevel(cprism('Optic', cp([(788, 56), (792, 18), (806, 12), (850, 12), (860, 22), (862, 56)], 4), 18.0, 4.0), 0.5, 1), M['blk']))
    through(p[-1], rrect(800, 20, 852, 46, 5), ch=1.0, hw=60) if False else None
    p.append(mat(bevel(gbox('om', X(872), X(780), -14.0, 14.0, Z(62), Z(54)), 0.5, 1), M['gm']))
    for sgn in (1, -1): p.append(scr(826, 58, sgn, 13.0, 15.6, 2.4, M['gm'], 10))
    p.append(mat(bevel(gbox('hood', X(856), X(794), -16.0, 16.0, Z(14), Z(9)), 0.4, 1), M['gm']))
    GL.append(mat(plathe('OpticLens', [(X(787), 0), (X(787), 12.0), (X(790), 12.0), (X(790), 0)], 24, zc), M['lens']))
    GL.append(mat(plathe('OpticLens2', [(X(861), 0), (X(861), 12.0), (X(863), 12.0), (X(863), 0)], 24, zc), M['lens']))
    return J('Optic', p)

# ------------------------------------------------------------------ lower: trigger guard + pistol grip (real size: 100 x 50 x 30 mm)
GRIP = [(988, 240), (1048, 240), (1056, 270), (1066, 300), (1078, 340), (1086, 378), (1078, 392), (1016, 393), (1008, 380), (1003, 352),
        (998, 330), (1004, 314), (994, 300), (990, 278)]
def build_lower():
    p = []
    tg = cprism('tg', cp([(918, 236), (992, 236), (992, 298), (928, 298), (918, 286)], 4), 9.0, 2.5)
    through(tg, rrect(928, 244, 984, 290, 8), ch=0.8, hw=30)
    p.append(mat(bevel(tg, 0.4, 1), M['gm']))
    p.append(mat(bevel(cprism('Lower', cp(spl(GRIP, 3), 0.3), 15.0, 7.0), 0.5, 1), M['rub']))
    p.append(mat(bevel(cprism('gc', cp([(986, 232), (1052, 232), (1056, 246), (986, 246)], 2), 17.0, 3.0), 0.4, 1), M['gm']))   # grip collar
    for sgn in (1, -1):
        p.append(PL([(1012, 290), (1060, 286), (1072, 330), (1076, 372), (1022, 376), (1012, 340)], sgn, 15.0, M['blk'], 1.2, 0.5))    # stippled panel
        for k in range(7):
            y = 298 + k * 11
            p.append(PL(rrect(1018 + k * 1.2, y, 1060 + k * 2.2, y + 3, 1), sgn, 16.0, M['rub'], 0.6, 0.2))
    p.append(mat(bevel(cprism('fs', cp([(996, 330), (1006, 324), (1010, 342), (1000, 348)], 2), 15.6, 4.0), 0.4, 1), M['rub']))   # finger swell
    p.append(mat(bevel(cyl('sel', P(1046, 228), 5.0, -22.0, 22.0, 'Y', 12), 0.4, 1), M['gm']))                                  # safety selector
    for sgn in (1, -1): p.append(mat(bevel(cprism('sl', cp([(1046, 222), (1066, 220), (1068, 228), (1046, 232)], 2), 1.5, 0.4, sgn * 22.5), 0.2, 1), M['gm']))
    return p
TRG = [(946, 244), (958, 244), (964, 262), (962, 284), (954, 286), (954, 266)]

# ------------------------------------------------------------------ twin carbon drums + feed neck + belt rounds (Mag) ; drum faces spin (SpinDrum)
def build_mag():
    p = []; zc = Z(DCV)
    for sgn in (1, -1):
        p.append(mat(bevel(cyl('dr', P(DCX, DCV), DR, *yy(sgn, DY0, DY1 - 3.0), 'Y', 40), 9.0, 1), M['cf']))
        p.append(mat(bevel(cyl('rim', P(DCX, DCV), DR + 1.4, *yy(sgn, DY1 - 6.0, DY1), 'Y', 40), 0.6, 1), M['brs']))     # brass outer rim
        p.append(mat(bevel(cyl('rim2', P(DCX, DCV), DR + 1.0, *yy(sgn, DY0, DY0 + 4.0), 'Y', 40), 0.5, 1), M['brs']))
        for k in range(4):                                                                                                  # band latches
            a = k * math.pi / 2 + math.pi / 4; cx, cv = DCX + (DR + 1.5) / MMPX * math.cos(a), DCV + (DR + 1.5) / MMPX * math.sin(a)
            b = gbox('lt', X(cx) - 4, X(cx) + 4, *sorted(yy(sgn, DY0 + 10, DY1 - 10)), Z(cv) - 3, Z(cv) + 3); p.append(mat(bevel(b, 0.4, 1), M['gm']))
        p.append(PL(rrect(842, 268, 852, 312, 3), sgn, DY1 - 2.0, M['vg'], 0.4, 0.1) if False else None)
        g = gbox('gw', X(DCX) + DR - 2.0, X(DCX) + DR + 1.2, *sorted(yy(sgn, DY0 + 12, DY1 - 14)), Z(DCV) - 16, Z(DCV) + 16)   # glow round-counter window on the drum's front rim
        p.append(mat(g, M['vg']))
        p.append(mat(bevel(gbox('gwb', X(DCX) + DR - 3.0, X(DCX) + DR + 0.8, *sorted(yy(sgn, DY0 + 8, DY1 - 10)), Z(DCV) - 20, Z(DCV) + 20), 0.5, 1), M['brs']))
    p.append(mat(bevel(cprism('nk', cp([(744, 232), (900, 232), (896, 268), (748, 268)], 4), 40.0, 10.0), 0.5, 1), M['gm']))       # feed neck / bridge
    for sgn in (1, -1): p.append(wire([(744, 252), (900, 252)], sgn * 40.2, M['brs'], 1.2, 6))
    # belt rounds visible in the feed window (green tips toward the muzzle) + links
    for v in (106, 130, 154, 178, 202):
        zc2 = Z(v)
        for yo in (-17.0, 0.0, 17.0):
            p.append(mat(plathe('rd', [(X(760), 0), (X(760), 1.2), (X(768), 4.6), (X(778), 6.4), (X(780), 6.4), (X(780), 0)], 16, zc2, yo), M['tip']))
            p.append(mat(plathe('cs', [(X(780), 0), (X(780), 6.6), (X(868), 6.6), (X(872), 5.6), (X(876), 7.2), (X(882), 7.2), (X(882), 0)], 16, zc2, yo), M['brs']))
        for x in (800, 846): p.append(mat(bevel(gbox('lk', X(x) - 5.0, X(x) + 5.0, -30.0, 30.0, zc2 - 7.4, zc2 + 7.4), 0.4, 1), M['gm']))
    return J('Mag', p)

def build_spin():
    p = []
    for sgn in (1, -1):
        f = cyl('SpinDrum', P(DCX, DCV), DR - 8.0, *yy(sgn, DY1 - 3.5, DY1 + 1.5), 'Y', 40); p.append(mat(bevel(f, 0.6, 1), M['grn']))
        y = sgn * (DY1 + 1.9); zc = Z(DCV); xc = X(DCX)
        pts = []
        for k in range(46):                                                                                    # coiled viper (spiral) on the face
            t = k / 45; r = 12 + 44 * t; a = 2 * math.pi * 1.85 * t
            pts.append(Vector((xc + r * math.cos(a), y, zc + r * math.sin(a))))
        p.append(mat(tube_path('cv', pts, 5.6, M['grn'], 8), M['grn']))
        hx, hz = pts[0].x, pts[0].z
        p.append(mat(bevel(gbox('hd', hx - 6, hx + 10, *sorted((y - 2.5, y + 2.5)), hz - 5, hz + 5), 0.8, 1), M['grn']))   # snake head
        for k in range(46):
            if k % 3: continue
            q = pts[k]; c = cyl('sd', P(PX0, PY0), 1.2, -0.6, 0.6, 'Y', 6); c.location = (q.x, q.y + sgn * 5.3, q.z); p.append(mat(c, M['blk']))
        p.append(mat(bevel(cyl('hub', P(DCX, DCV), 9.0, *yy(sgn, DY1, DY1 + 4.0), 'Y', 20), 0.5, 1), M['brs']))
    return J('SpinDrum', p)

# ------------------------------------------------------------------ skeleton stock + ribbed butt pad
def build_stock():
    p = []
    so = [(1098, 108), (1250, 108), (1262, 132), (1262, 285), (1222, 284), (1172, 214), (1098, 210)]
    s = cprism('Stock', cp(so, 6), 26.0, 11.0)
    through(s, [(1160, 158), (1240, 150), (1240, 262), (1218, 262)], ch=1.0, hw=60)          # thumbhole / skeleton window
    p.append(mat(bevel(s, 0.5, 1), M['blk']))
    p.append(mat(bevel(cprism('ct', cp([(1100, 100), (1248, 104), (1256, 116), (1100, 118)], 3), 18.0, 4.0), 0.4, 1), M['gm']))   # cheek riser
    bp = cprism('bp', cp([(1260, 130), (1336, 130), (1346, 140), (1346, 280), (1336, 288), (1260, 288)], 6), 28.0, 10.0)
    p.append(mat(bevel(bp, 0.5, 1), M['gm']))
    for k in range(10): p.append(mat(bevel(cprism('rb', cp(rrect(1300 + k * 4.4, 136, 1302.4 + k * 4.4, 282, 1), 0.4), 29.4, 1.0), 0.2, 1), M['rub']))
    p.append(mat(bevel(cprism('pad', cp([(1344, 136), (1352, 140), (1352, 280), (1344, 284)], 2), 24.0, 4.0), 0.4, 1), M['rub']))
    for sgn in (1, -1):
        p.append(PL([(1110, 128), (1240, 128), (1240, 140), (1160, 146), (1110, 196)], sgn, 26.0, M['gm'], 1.2, 0.5))
        p.append(PL(rrect(1268, 160, 1294, 260, 3), sgn, 28.0, M['blk'], 1.2, 0.4))
        p.append(PL(rrect(1120, 168, 1150, 180, 2), sgn, 26.0, M['gm'], 1.8, 0.5))                     # QD sling cup plate
        p.append(scr(1135, 174, sgn, 26.0, 29.0, 3.2, M['gm'], 12))
        for (x, y) in ((1270, 146), (1270, 272)): p.append(scr(x, y, sgn, 27.0, 29.4, 1.8))
    return J('Stock', p)

def build_all():
    materials()
    O = {}
    O['Barrels'] = build_barrels(); O['Handguard'] = build_handguard(); O['Receiver'] = build_receiver(); O['RecoilBolt'] = build_bolt()
    O['Optic'] = build_optic(); O['Lower'] = J('Lower', build_lower()); O['Mag'] = build_mag(); O['SpinDrum'] = build_spin(); O['Stock'] = build_stock()
    O['Trigger'] = mat(bevel(cprism('Trigger', cp(TRG, 1.0), 3.0, 0.8), 0.2, 1), M['gm'])
    O['GlowVents'] = join('GlowVents', GP); O['GlowLens'] = join('GlowLens', GL)
    tri_report(O)
    par = {n: 'Receiver' for n in O if n != 'Receiver'}
    return finish(O, 'Rifle', par, {'Trigger': P3(952, 246), 'Mag': P3(DCX, 250), 'SpinDrum': P3(DCX, DCV), 'RecoilBolt': P3(626, 144)})

run(build_all, 'vld')
