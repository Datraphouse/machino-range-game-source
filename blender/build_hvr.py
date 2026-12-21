# HV-50 heavy revolver (series 3, #17). Design + colours: refs/series3/18.jpg. Built from scratch as a working double-action revolver
# (the Mos Ultima II was only a general reference for revolver construction; no shapes traced from it):
# underlug shroud with ejector rod, solid top strap, recoil shield + firing pin, swing-out crane, cylinder latch, 6-shot cylinder whose
# top chamber lines up with the bore (flutes, stop notches, ratchet, ejector star), pinned hammer + trigger, sights, lofted grip.
# Units mm: px = distance behind the muzzle face, py = distance below the bore (X = -px, Z = -py).
# Run: blender -b --python build_hvr.py -- [render] [bake] [quick]
import os
GID, ASSETS, GLB = 'hvr', 'assets_hv', 'hvr.glb'
_here = os.path.dirname(os.path.abspath(__file__))
exec(open(os.path.join(_here, 'gun2_common.py'), encoding='utf8').read())
_o = open(os.path.join(_here, 'build_omn.py'), encoding='utf8').read()
exec(_o[_o.index('def helix('):_o.index('def build_muzzle')])
SEAMS = False

PX0, PY0, MMPX = 0, 0, 1.0
C0 = (-0.38, 0, -0.07)
def rel(dx, dy, dz): return (C0[0] + dx, dy, C0[2] + dz)
SHOTS = {'hero': (rel(0.9, 1.2, 0.34), C0), 'side': (rel(0.0, 1.95, 0.0), C0), 'rear': (rel(-0.85, 1.0, 0.32), C0),
         'right': (rel(0.9, -1.25, 0.3), C0), 'detail': (rel(-0.05, 0.55, 0.08), (-0.54, 0, -0.01))}
GROUPS = {'upper': ['Shroud', 'Frame'], 'lower': ['Grip', 'Crane'], 'attach': ['Muzzle', 'Cylinder', 'Hammer', 'Trigger', 'Latch']}
def X(px): return P(px, 0)[0]
def Z(py): return P(0, py)[1]

SH0, SH1 = 96.0, 452.0        # shroud front / rear
CY0, CY1 = 474.0, 598.0       # cylinder front / rear face
CYP = 20.0                    # cylinder axis below bore = chamber pitch radius -> top chamber on the bore
CR = 38.0                     # cylinder radius
FR1 = 650.0                   # frame rear
HWS, HWF = 21.0, 22.5         # half widths: shroud, frame

def materials():
    base_materials()
    M['gm'] = worn('hvr_gm', '#55575a', '#47494c', metal=0.85, rough=0.42, wear='#b9bbbd', wear_rough=0.25, edge=2.0, patch=1.0, scratch=1.1, dirt=1.3, pits=0.25, seed=181)
    M['dk'] = worn('hvr_dk', '#2a2c2e', '#232527', metal=0.7, rough=0.5, wear='#77797b', edge=1.4, patch=0.6, scratch=0.8, dirt=1.0, seed=187)
    M['bronze'] = worn('hvr_bronze', '#8a5a36', '#6c452a', metal=1.0, rough=0.33, wear='#d39a6a', edge=1.6, patch=0.6, scratch=0.8, dirt=0.9, seed=183)
    M['olive'] = worn('hvr_olive', '#545241', '#474535', rough=0.7, wear='#8c8a78', wear_metal=0.1, edge=1.0, patch=0.6, scratch=0.4, dirt=1.1, grain=0.2, seed=185)
    M['cyl'] = worn('hvr_cyl', '#4b4d50', '#3e4043', metal=0.95, rough=0.3, wear='#c9cbcd', wear_rough=0.2, edge=2.6, patch=0.8, scratch=1.0, dirt=0.9, seed=189)
    M['amber'] = simple('AMBER', '#ffa030', rough=0.4, emit='#ff8a10')
    M['amber'].node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value = 9.0

def roty(ob, ang, px, py):
    cx, cz = P(px, py); c, s = cos(ang), sin(ang)
    for v in ob.data.vertices:
        x, z = v.co.x - cx, v.co.z - cz
        v.co.x, v.co.z = cx + x * c - z * s, cz + x * s + z * c
    return ob

def build_muzzle():
    m = lathe('Muzzle', [(X(0), 0), (X(0), 21), (X(96), 21), (X(96), 0)], 6)
    spin(m, pi / 6, 0)
    cut(m, cyl('c', (0, 0), 8.2, X(110), X(-10), 'X', 28))
    for sgn in (1, -1):
        for j in range(2):
            cut(m, prism('c', smooth(PP([(14 + j * 34, -12), (38 + j * 34, -12), (41 + j * 34, 12), (11 + j * 34, 12)]), 1), 'Y', *yy(sgn, 5, 30)))
    for j in range(3): cut(m, box('c', X(24 + j * 26), X(18 + j * 26), -3, 3, 8, 30))
    parts = [mat(bevel(m, 1.6, 2), M['dk'])]
    kn = lathe('kn', [(X(-4), 0), (X(-4), 21.5)] + [(X(-4 + k * 1.6 + (0.8 if k % 2 else 0)), 21.5 + (1.0 if k % 2 else 0)) for k in range(9)] + [(X(12), 21.5), (X(12), 0)], 40)
    cut(kn, cyl('c', (0, 0), 9.5, X(30), X(-12), 'X', 28))
    parts.append(mat(kn, M['dk']))
    parts.append(mat(lathe('bt', [(X(90), 0), (X(90), 15), (X(110), 15), (X(110), 0)], 32), M['dk']))
    return join('Muzzle', parts)

def build_shroud():
    top = [(SH0, -36), (SH0 + 8, -44), (SH1, -44)]
    bot = [(SH0, 40), (SH0 + 10, 48), (SH1 - 30, 48), (SH1, 46)]
    s = plof('Shroud', top, bot, [(SH0, HWS - 2.5), (SH0 + 10, HWS), (SH1, HWS)], SH0, SH1, 40, 44, 0.42)
    cut(s, cyl('c', (0, 0), 9.0, X(SH0 + 40), X(SH0 - 10), 'X', 32))
    cut(s, cyl('c', (0, Z(34)), 5.0, X(SH0 + 26), X(SH0 - 10), 'X', 24))
    for k in range(4):
        cx = 180 + k * 64
        cut(s, prism('c', PP([(cx - 21, -32), (cx - 12, -41), (cx + 12, -41), (cx + 21, -32), (cx + 12, -23), (cx - 12, -23)]), 'Y', -40, 40))
    for sgn in (1, -1):
        kgroove(s, [(SH0 + 14, -18), (SH1, -18)], sgn, HWS, 1.4, 1.0)
        kgroove(s, [(SH0 + 14, -18), (SH0 + 14, 44)], sgn, HWS, 1.2, 0.8)
    rib = plof('rib', [(SH0 + 14, -50), (SH0 + 22, -53), (SH1 - 6, -53), (SH1, -50)], [(SH0 + 14, -43), (SH1, -43)], 13.5, SH0 + 14, SH1, 24, 28, 0.35)
    for k in range(4):
        cx = 180 + k * 64
        cut(rib, box('c', X(cx + 14), X(cx - 14), -4, 4, Z(-60), Z(-40)))
    parts = [mat(s, M['gm']), mat(bevel(rib, 1.2, 2), M['gm'])]
    for sgn in (1, -1):                                                     # dark inset on the bronze plate + bronze strip on the frame step
        pass
    b = lathe('bbl', [(X(SH0 - 4), 0), (X(SH0 - 4), 12), (X(SH1 + 22), 12), (X(SH1 + 22), 0)], 32)
    cut(b, cyl('c', (0, 0), 6.0, X(SH1 + 40), X(SH0 - 20), 'X', 24))
    parts.append(mat(b, M['dk']))
    for sgn in (1, -1):
        pn = rshell('pan', smooth(PP([(150, -4), (392, -4), (404, 8), (404, 40), (392, 52), (166, 52), (150, 36)]), 3), 'Y', *yy(sgn, HWS - 1.6, HWS + 2.8), R=2.4, crown=1.0, K=4)
        parts.append(mat(pn, M['dk']))
        for x in (200, 330):
            parts.append(mat(bevel(box('tab', X(x + 10), X(x + 2), *yy(sgn, HWS + 2.4, HWS + 4.4), Z(6), Z(-2)), 0.4, 1), M['gm']))
        parts.append(mat(bevel(box('slot', X(SH0 + 52), X(SH0 + 30), *yy(sgn, HWS - 0.6, HWS + 0.5), Z(-8), Z(-12)), 0.3, 1), M['steel']))
        for kk, x in enumerate((156, 270, 362)):
            w = 34 if kk == 0 else 24
            parts.append(mat(bevel(box('am', X(x + w), X(x), *yy(sgn, HWS - 0.7, HWS + 0.5), Z(-14.5), Z(-17)), 0.3, 1), M['amber']))
        parts.append(mat(rshell('sq', smooth(PP([(418, 10), (440, 10), (440, 32), (418, 32)]), 1), 'Y', *yy(sgn, HWS - 0.4, HWS + 1.6), R=1.0, K=3), M['gm']))
    fs = prism('fs', smooth(PP([(SH0 + 18, -44), (SH0 + 22, -58), (SH0 + 34, -58), (SH0 + 40, -44)]), 1), 'Y', -2.2, 2.2)
    parts.append(mat(bevel(fs, 0.5, 2), M['dk']))
    parts.append(mat(bevel(box('fsi', X(SH0 + 26), X(SH0 + 22), -2.4, 2.4, Z(-52), Z(-56)), 0.2, 1), M['amber']))
    return join('Shroud', parts)

def build_frame():
    top = [(SH1 - 2, -44), (CY0, -46), (560, -50), (612, -50), (632, -40), (FR1, -22)]
    bot = [(SH1 - 2, 48), (CY0, 58), (520, 66), (600, 70), (630, 74), (FR1, 70)]
    f = plof('Frame', top, bot, [(SH1, HWS), (CY0, HWF), (FR1, HWF - 2)], SH1 - 2, FR1, 36, 40, 0.45)
    cut(f, prism('c', smooth(PP([(CY0 - 3, -30), (CY1 + 2, -30), (CY1 + 2, 62), (CY0 - 3, 62)]), 2), 'Y', -40, 40))
    cut(f, prism('c', smooth(PP([(612, -28), (640, -28), (650, -14), (650, 40), (612, 40)]), 2), 'Y', -5.5, 5.5))
    cut(f, box('c', X(600), X(540), -4.5, 4.5, Z(90), Z(60)))
    parts = [mat(f, M['gm'])]
    rs = rshell('shield', smooth(PP([(CY1 + 1, -30), (CY1 + 14, -30), (CY1 + 14, 60), (CY1 + 1, 60)]), 2), 'Y', -HWF + 2, HWF - 2, R=2.0, K=3)
    parts.append(mat(rs, M['gm']))
    parts.append(mat(bevel(cyl('fp', (0, 0), 3.0, X(CY1 + 2), X(CY1 - 0.4), 'X', 16), 0.3, 1), M['steel']))
    parts.append(mat(lathe('fc', [(X(CY0 - 4), 0), (X(CY0 - 4), 14), (X(CY0 + 1), 12.5), (X(CY0 + 1), 0)], 32), M['dk']))
    g = prism('guard', smooth(PP([(520, 64), (526, 104), (552, 128), (600, 128), (630, 112), (636, 72)]), 3), 'Y', -6.5, 6.5)
    cut(g, prism('c', smooth(PP([(536, 64), (540, 98), (560, 116), (596, 116), (618, 102), (622, 70)]), 3), 'Y', -9, 9))
    parts.append(mat(bevel(g, 2.6, 3), M['gm']))
    for sgn in (1, -1):
        bz = rshell('brz', smooth(PP([(424, -30), (476, -30), (480, -8), (470, 20), (470, 58), (506, 60), (512, 86), (436, 88), (424, 66)]), 2), 'Y', *yy(sgn, HWF - 1.2, HWF + 3.6), R=1.8, crown=1.0, K=4)
        parts.append(mat(bz, M['bronze']))
        parts.append(mat(rshell('bzi', smooth(PP([(434, 64), (500, 66), (504, 80), (440, 82)]), 1), 'Y', *yy(sgn, HWF + 3.0, HWF + 4.4), R=0.8, K=3), M['dk']))
        parts.append(mat(bevel(box('bza', X(468), X(462), *yy(sgn, HWF + 3.2, HWF + 4.2), Z(16), Z(-20)), 0.3, 1), M['amber']))
        parts.append(kpin((452, 4), sgn, HWF + 2.2, 2.4, M['dk']))
        parts.append(kpin((452, 70), sgn, HWF + 2.2, 2.4, M['dk']))
        parts.append(mat(bevel(cyl('scr', P(622, -36), 4.6, *yy(sgn, HWF - 2.6, HWF - 0.2), 'Y', 20), 0.4, 1), M['steel']))
        parts.append(mat(bevel(cyl('hp', P(640, 2), 3.6, *yy(sgn, HWF - 2.2, HWF), 'Y', 18), 0.4, 1), M['steel']))
        parts.append(mat(bevel(cyl('tp', P(572, 64), 3.0, *yy(sgn, HWF - 0.4, HWF + 1.2), 'Y', 18), 0.3, 1), M['steel']))
        parts.append(mat(bevel(box('amf', X(CY1 + 12), X(CY1 + 9), *yy(sgn, HWF - 2.6, HWF - 1.4), Z(46), Z(-20)), 0.3, 1), M['amber']))
        parts.append(mat(rshell('side', smooth(PP([(606, 8), (632, 8), (640, 30), (636, 60), (606, 60)]), 2), 'Y', *yy(sgn, HWF - 2.4, HWF - 1.0), R=1.0, K=3), M['dk']))
    rsb = prism('rsb', smooth(PP([(590, -50), (594, -62), (622, -62), (626, -50)]), 1), 'Y', -9, 9)
    cut(rsb, box('c', X(630), X(586), -2.6, 2.6, Z(-56), Z(-70)))
    parts.append(mat(bevel(rsb, 0.6, 2), M['dk']))
    for sgn in (1, -1): parts.append(mat(bevel(box('rsd', X(596), X(593), *yy(sgn, 4.5, 6.5), Z(-57), Z(-60)), 0.2, 1), M['amber']))
    gt = prism('tang', smooth(PP([(FR1 - 14, 60), (FR1 + 10, 40), (FR1 + 34, 110), (FR1 + 52, 170), (FR1 + 24, 176), (FR1 - 4, 110)]), 3), 'Y', -12, 12)
    parts.append(mat(bevel(gt, 3.0, 3), M['gm']))
    return join('Frame', parts)

def build_crane():
    cz = Z(CYP)
    c = rshell('Crane', smooth(PP([(CY0 - 22, 30), (CY0 - 2, 30), (CY0 - 2, 62), (CY0 - 22, 62)]), 2), 'Y', -HWS + 3, HWS - 3, R=2, K=3)
    parts = [mat(c, M['dk'])]
    parts.append(mat(lathe('ej', [(X(SH0 + 12), 0), (X(SH0 + 12), 4.5), (X(CY0), 4.5), (X(CY0), 0)], 20, (0, Z(34))), M['steel']))
    parts.append(mat(lathe('ejh', [(X(SH0 + 2), 0), (X(SH0 + 2), 5.5)] + [(X(SH0 + 3 + k), 5.5 + (0.6 if k % 2 else 0)) for k in range(8)] + [(X(SH0 + 12), 5.5), (X(SH0 + 12), 0)], 24, (0, Z(34))), M['steel']))
    parts.append(mat(lathe('cax', [(X(CY0 - 4), 0), (X(CY0 - 4), 7.5), (X(CY0 + 2), 7.5), (X(CY0 + 2), 0)], 24, (0, cz)), M['steel']))
    return join('Crane', parts)

def build_latch():
    l = rshell('Latch', smooth(PP([(CY1 + 18, 8), (CY1 + 40, 8), (CY1 + 44, 18), (CY1 + 40, 26), (CY1 + 18, 26)]), 2), 'Y', HWF - 0.8, HWF + 3.4, R=1.2, crown=0.6, K=3)
    for k in range(5): cut(l, box('c', X(CY1 + 22 + k * 4 + 1.2), X(CY1 + 22 + k * 4), HWF + 2.4, HWF + 6, Z(28), Z(6)))
    return mat(l, M['steel'])

def build_cylinder():
    cz = Z(CYP)
    c = lathe('Cylinder', [(X(CY1), 0), (X(CY1), CR - 7), (X(CY1 - 5), CR), (X(CY0 + 8), CR), (X(CY0), CR - 9), (X(CY0), 0)], 72, (0, cz))
    cs = []
    for k in range(6):
        a = k * pi / 3 + pi / 6
        fl = cyl('fl', (0, 0), 8.5, X(CY1 - 14), X(CY0 + 16), 'X', 20)
        for v in fl.data.vertices: v.co.z += CR + 2.5
        spin(fl, a, 0)
        for v in fl.data.vertices: v.co.z += cz
        cs.append(fl)
    for k in range(6):
        a = k * pi / 3 + pi / 2
        cs.append(cyl('ch', (CYP * cos(a), cz + CYP * sin(a)), 6.4, X(CY1 - 8), X(CY0 - 10), 'X', 24))
    for k in range(6):
        a = k * pi / 3 + pi / 2
        nt = box('c', X(CY1 - 12), X(CY1 - 24), -2.6, 2.6, CR - 2.2, CR + 4)
        spin(nt, a - pi / 2, 0)
        for v in nt.data.vertices: v.co.z += cz
        cs.append(nt)
    cut(c, *cs)
    parts = [mat(bevel(c, 0.9, 2), M['cyl'])]
    for k in range(6):
        a = k * pi / 3 + pi / 2
        cy, czz = CYP * cos(a), cz + CYP * sin(a)
        parts.append(mat(cyl('case', (cy, czz), 6.2, X(CY1 - 6), X(CY0 - 6), 'X', 24), M['bronze']))
        parts.append(mat(cyl('pr', (cy, czz), 2.2, X(CY1 + 0.4), X(CY1 - 1), 'X', 16), M['steel']))
    st = lathe('star', [(X(CY1 + 1.4), 0), (X(CY1 + 1.4), 13), (X(CY1 - 0.5), 13), (X(CY1 - 0.5), 0)], 6, (0, cz))
    spin(st, pi / 6, cz)
    parts.append(mat(bevel(st, 0.4, 1), M['steel']))
    parts.append(mat(lathe('axf', [(X(CY0 + 1), 0), (X(CY0 + 1), 8), (X(CY0 - 3), 8), (X(CY0 - 3), 0)], 24, (0, cz)), M['steel']))
    parts.append(mat(lathe('glow', [(X(CY0 + 3), CR - 9.4), (X(CY0 + 3), CR - 8.6), (X(CY0 + 2), CR - 8.6), (X(CY0 + 2), CR - 9.4)], 72, (0, cz)), M['amber']))
    return join('Cylinder', parts)

def build_hammer():
    h = prism('Hammer', smooth(PP([(618, 30), (618, -4), (622, -26), (632, -50), (648, -68), (664, -74), (668, -64), (654, -52), (646, -30), (650, -4), (646, 30)]), 2), 'Y', -5, 5)
    for k in range(5): cut(h, box('c', X(668 - k * 4), X(666.6 - k * 4), -8, 8, Z(-60 + k * 2.6), Z(-80)))
    parts = [mat(bevel(h, 0.9, 2), M['steel'])]
    parts.append(mat(bevel(box('nose', X(624), X(614), -2, 2, Z(4), Z(-4)), 0.4, 1), M['steel']))
    return join('Hammer', parts)

def build_trigger():
    t = prism('Trigger', smooth(PP([(566, 60), (580, 58), (588, 74), (586, 92), (576, 112), (566, 118), (560, 112), (570, 92), (570, 74)]), 2), 'Y', -3.8, 3.8)
    for k in range(4): cut(t, box('c', X(574 - k * 2), X(560 - k * 2), -6, 6, Z(84 + k * 7 + 1.2), Z(84 + k * 7)))
    return mat(bevel(t, 0.8, 2), M['steel'])

GA = radians(72)
def build_grip():
    L = 210.0
    front = [(0, -22), (30, -26), (52, -20), (66, -27), (90, -20), (106, -28), (130, -22), (150, -29), (180, -28), (210, -30)]
    back = [(0, 30), (40, 34), (100, 38), (160, 36), (210, 34)]
    hw = [(0, 15), (40, 18), (110, 19.5), (170, 18.5), (210, 17)]
    g = plof('Grip', front, back, hw, 0, L, 48, 40, 0.5)
    swell(g, 105, 6, 70, 40, 0.85, 0.2)
    parts = [mat(g, M['olive'])]
    for sgn in (1, -1):
        pd = rshell('chk', smooth(PP([(40, -10), (190, -14), (196, 22), (44, 20)]), 3), 'Y', *yy(sgn, 15.5, 20.6), R=2.4, crown=1.6, K=4)
        cs = [prism('c', PP([(36 + k * 10, -20), (38 + k * 10, -20), (26 + k * 10, 30), (24 + k * 10, 30)]), 'Y', *yy(sgn, 19.6, 26)) for k in range(16)]
        cs += [prism('c', PP([(24 + k * 10, -20), (26 + k * 10, -20), (38 + k * 10, 30), (36 + k * 10, 30)]), 'Y', *yy(sgn, 19.6, 26)) for k in range(16)]
        cut(pd, *cs)
        parts.append(mat(pd, M['rubber']))
        parts.append(mat(bevel(cyl('med', P(112, 4), 7.5, *yy(sgn, 19.8, 22.2), 'Y', 28), 0.6, 2), M['dk']))
        parts.append(mat(bevel(box('amg', X(186), X(166), *yy(sgn, 17.2, 18.6), Z(-24), Z(-28)), 0.3, 1), M['amber']))
    parts.append(mat(rshell('cap', smooth(PP([(206, -33), (226, -36), (228, 38), (206, 37)]), 2), 'Y', -19, 19, R=3, crown=1.4, K=4), M['bronze']))
    ln = bevel(cyl('lan', P(226, 30), 5, -4, 4, 'Y', 20), 0.6, 2)
    cut(ln, cyl('c', P(226, 30), 2.6, -8, 8, 'Y', 16))
    parts.append(mat(ln, M['steel']))
    for sgn in (1, -1): parts.append(kpin((216, -10), sgn, 19.0, 2.2, M['dk']))
    gr = join('Grip', parts)
    import bmesh                       # mirror so the finger grooves face forward after the rake
    for v in gr.data.vertices: v.co.z = -v.co.z * 1.12; v.co.x *= 0.68; v.co.y *= 1.2      # chunkier, shorter grip (ref 18)
    bm = bmesh.new(); bm.from_mesh(gr.data); bmesh.ops.reverse_faces(bm, faces=bm.faces[:]); bm.to_mesh(gr.data); bm.free()
    for v in gr.data.vertices: v.co.x += X(FR1 + 4) - X(0); v.co.z += Z(58) - Z(0)
    return roty(gr, GA, FR1 + 4, 58)

def build_all():
    materials()
    O = {}
    O['Muzzle'] = build_muzzle(); O['Shroud'] = build_shroud(); O['Frame'] = build_frame(); log('upper')
    O['Crane'] = build_crane(); O['Latch'] = build_latch(); O['Cylinder'] = build_cylinder(); log('cylinder')
    O['Hammer'] = build_hammer(); O['Trigger'] = build_trigger(); O['Grip'] = build_grip(); log('lower')
    def both(txt, w, cpx, py, y):
        return [place(text_mesh(txt, w), lambda u, v: (X(cpx) - u, y, Z(py) + v)), place(text_mesh(txt, w), lambda u, v: (X(cpx) + u, -y, Z(py) + v))]
    d = both('HV-50  .50 HEAVY', 84, 276, 30, HWS + 2.95)
    O['Decals'] = mat(join('Decals', d), M['decal'])
    return finish(O, 'HeavyRevolverHV', dict(Decals='Shroud'),
                  {'Cylinder': Vector((0, 0, Z(CYP))), 'Crane': P3(CY0 - 12, 46), 'Hammer': P3(640, 2), 'Trigger': P3(572, 64), 'Latch': P3(CY1 + 30, 17)})

run(build_all, 'hvr')
