# FOUNDRY UTILITARIAN UT-99834-B, v2 remodel: built with the HARROW method from the Weapon DNA hand-cannon numbers
# (no reference geometry). Keeps the gun's identity: olive foundry paint, oversized fluted cylinder, under-barrel tube.
# Run: blender -b --python build_utr_v2.py -- [render] [bake] [quick]
#
# SPEC (mm, x forward along the bore, z up, y across; origin = grip socket, as in the audited weapon space)
#   archetype sidearm/hand cannon: L ~0.49 m | H/L ~0.53 | W/L ~0.13 | ~0.86 of L ahead of the grip
#   trigger (70, 84) | hammer pivot (0, 128) | bore z 140 | cylinder axis z 122, R 31 | sight line z ~176
import os
GID, ASSETS, GLB = 'utr_v2', 'assets_ut', 'utr.glb'
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'gun2_common.py'), encoding='utf8').read())

BZ, CYZ, CR = 140.0, 122.0, 31.0
C0 = (0.17, 0, 0.05)
def rel(dx, dy, dz): return (C0[0] + dx, dy, C0[2] + dz)
SHOTS = {'hero': (rel(0.55, 0.72, 0.2), C0), 'side': (rel(0.0, 1.05, 0.0), C0), 'rear': (rel(-0.55, 0.66, 0.26), C0),
         'right': (rel(0.6, -0.86, 0.2), C0), 'detail': (rel(0.12, 0.36, 0.08), (0.08, 0, 0.12))}
GROUPS = {'upper': ['Frame', 'Shroud', 'Decals'], 'lower': ['Lower', 'Grip', 'Tube'], 'attach': ['Cylinder', 'Hammer', 'Trigger']}

def materials():
    base_materials()
    M['od'] = worn('utr_od', '#5a5f45', '#4c5039', metal=0.35, rough=0.5, wear='#aaa9a0', edge=2.4, patch=0.85, scratch=1.0, dirt=0.9, pits=0.25, seed=51)
    M['od2'] = worn('utr_od2', '#646a4f', '#555a42', metal=0.3, rough=0.52, wear='#b0afa6', edge=2.0, patch=0.8, scratch=0.9, dirt=0.8, seed=53)

# ------------------------------------------------------------------ Frame (receiver around the cylinder window)
def build_frame():
    F = [(-26, 132), (-16, 156, 1), (8, 166, 1), (164, 166, 1), (174, 160), (174, 100), (160, 88, 1), (60, 82, 1), (24, 88), (-2, 96), (-20, 110)]
    f = prism('Frame', smooth(F, 2), 'Y', -15.5, 15.5)
    cut(f, box('c', 60, 152, -40, 40, 89, 156),                              # cylinder window
        prism('c', [(-12, 150), (14, 150), (14, 170), (-12, 170)], 'Y', -5, 5),  # hammer slot in the top strap
        prism('c', [(-30, 138), (-6, 160), (-30, 160)], 'Y', -20, 20))
    parts = [mat(bevel(f, 2.2, 3), M['od'])]
    for sgn in (1, -1):
        parts.append(mat(bevel(prism('sp', [(4, 100), (56, 98), (58, 150), (16, 152), (2, 136)], 'Y', *yy(sgn, 15.2, 16.6)), 0.5, 2), M['od2']))   # side plate
        parts.append(mat(bevel(prism('rp', [(154, 96), (172, 102), (172, 156), (154, 158)], 'Y', *yy(sgn, 15.2, 16.6)), 0.5, 2), M['od2']))
        for c in ((12, 108), (12, 142), (48, 106), (164, 108), (164, 148)):
            parts.append(screw('fs', c, 2.4, *yy(sgn, 16.2, 17.6), M['dark']))
    # top strap rear sight (square notch) and recoil shield ring behind the cylinder
    rs = box('rs', -4, 22, -9, 9, 164, 177)
    cut(rs, box('c', -8, 26, -2.2, 2.2, 171, 180))
    parts.append(mat(bevel(rs, 0.6, 2), M['dark']))
    parts.append(mat(bevel(box('strap', 22, 160, -8, 8, 164, 168), 0.8, 2), M['dark']))
    parts.append(mat(lathe('shield', [(52, 0), (52, 34), (60, 34), (60, 0)], 40, (0, CYZ)), M['dark']))
    # cylinder release latch (left) and crane hinge knuckle under the window
    parts.append(mat(bevel(prism('latch', smooth([(20, 118), (46, 116), (48, 126), (22, 128)], 1), 'Y', -19.5, -15.5), 0.6, 2), M['steel']))
    parts.append(mat(cyl('crane', (-9, 94), 6, 58, 156, 'X', 20), M['dark']))
    return join('Frame', parts)

# ------------------------------------------------------------------ Shroud (full-length barrel shroud with vent rib + underlug)
def build_shroud():
    S = [(164, 166, 1), (412, 164, 1), (422, 158), (422, 112), (404, 102), (200, 98, 1), (164, 100)]
    s = prism('Shroud', smooth(S, 2), 'Y', -14, 14)
    cutters = [cyl('c', (0, BZ), 9, 150, 440, 'X', 32)]
    for i in range(7): cutters.append(box('c', 200 + 30 * i, 218 + 30 * i, -40, 40, 147, 157))   # through vents (side windows)
    cut(s, *cutters)
    for v in s.data.vertices:                                   # slimmer toward the muzzle
        k = 1.0 - 0.12 * max(0.0, (v.co.x - 200) / 222); v.co.y *= k
    parts = [mat(bevel(s, 1.8, 3, 40), M['od'])]
    rib = box('rib', 166, 414, -6.5, 6.5, 164, 169)
    cut(rib, *[box('c', 172 + 12 * i, 178 + 12 * i, -8, 8, 167, 172) for i in range(20)])
    parts.append(mat(bevel(rib, 0.4, 1), M['dark']))
    fs = prism('front', smooth([(392, 168), (414, 168), (414, 180, 1), (404, 182, 1)], 1), 'Y', -2.0, 2.0)
    parts.append(mat(bevel(fs, 0.4, 2), M['dark']))
    parts.append(mat(cyl('fsi', (406, 177), 1.2, -2.2, 2.2, 'Y', 12), M['red']))
    for sgn in (1, -1):
        parts.append(mat(bevel(prism('sk', [(212, 104), (400, 106), (412, 116), (412, 124), (212, 124)], 'Y', *yy(sgn, 12.6, 14.4)), 0.5, 2), M['od2']))
        for c in ((178, 112), (402, 140)):
            parts.append(screw('ss', c, 2.2, *yy(sgn, 13.0, 15.0), M['dark']))
    return join('Shroud', parts)

# ------------------------------------------------------------------ under-barrel tube (identity feature), lower guard
def build_tube():
    t = lathe('Tube', [(176, 0), (176, 10), (182, 11.5), (374, 11.5), (380, 10), (380, 0)], 32, (0, 86))
    cut(t, *[box('c', 210 + 26 * i, 224 + 26 * i, -20, 20, 92, 100) for i in range(6)])
    parts = [mat(bevel(t, 0.5, 2), M['gun'])]
    parts.append(mat(lathe('cap', [(378, 0), (378, 12.5), (392, 12.5), (396, 9), (396, 0)], 32, (0, 86)), M['dark']))
    for x in (196, 356):
        parts.append(mat(bevel(box('band', x, x + 10, -12, 12, 74, 104), 1.0, 2), M['dark']))
    return join('Tube', parts)

def build_lower():
    go = smooth([(130, 86, 1), (50, 86, 1), (38, 74), (42, 52), (58, 42), (114, 42), (128, 54), (134, 72)], 2)
    g = prism('Lower', go, 'Y', -5.5, 5.5)
    cut(g, prism('c', smooth([(122, 87), (56, 87), (46, 74), (49, 56), (62, 49), (110, 49), (120, 58), (125, 74)], 2), 'Y', -8, 8))
    return mat(bevel(g, 1.4, 3), M['od'])

# ------------------------------------------------------------------ Grip (lofted, raked back ~21 deg)
G0, GD, GF = (-2.0, 98.0), (-0.407, -0.914), (0.914, -0.407)
def gmap(t, s): return (G0[0] + t * GD[0] + s * GF[0], G0[1] + t * GD[1] + s * GF[1])
def build_grip():
    st = []
    for i in range(16):
        t = 132 * i / 15; k = t / 132
        st.append((t, 24 + 4 * sin(pi * k) + 2 * k, -22 - 5 * k - 3 * sin(pi * k), 16.5 + 1.8 * sin(pi * k)))
    g = loft('Grip', st, 26, 0.68)
    for v in g.data.vertices:
        x, z = gmap(v.co.x, v.co.z); v.co.x, v.co.z = x, z
    parts = [mat(g, M['rubber'])]
    for sgn in (1, -1):                                         # olive side panels with a finger-groove front edge
        pts = [gmap(t, s) for t, s in ((12, -17), (12, 22), (46, 26), (80, 26), (112, 26), (118, -24), (80, -28), (34, -24))]
        parts.append(mat(bevel(prism('gp', pts, 'Y', *yy(sgn, 17.4, 19.2)), 0.8, 2), M['od2']))
        parts.append(screw('gs', gmap(66, -2), 2.8, *yy(sgn, 18.8, 20.4), M['dark']))
    cap = prism('gcap', smooth([gmap(128, -32), gmap(128, 32), gmap(142, 30), gmap(144, -30)], 1), 'Y', -18, 18)
    parts.append(mat(bevel(cap, 1.6, 3), M['od']))
    parts.append(mat(bevel(box('lanyard', -66, -56, -4, 4, -38, -26), 0.8, 2), M['steel']))
    return join('Grip', parts)

# ------------------------------------------------------------------ Cylinder (6-shot, fluted, chambers visible from the front)
def build_cylinder():
    c = cyl('Cylinder', (0, CYZ), CR, 64, 150, 'X', 48)
    cs = []
    for i in range(6):
        a = pi / 6 + i * pi / 3
        cs.append(cyl('c', (CR * 1.02 * cos(a), CYZ + CR * 1.02 * sin(a)), 7.0, 76, 138, 'X', 20))      # flutes
        cs.append(cyl('c', (18 * cos(a - pi / 6), CYZ + 18 * sin(a - pi / 6)), 6.6, 136, 156, 'X', 20))  # chamber mouths
    cut(c, *cs)
    parts = [mat(bevel(c, 0.9, 2), M['steel'])]
    parts.append(mat(cyl('ejector', (0, CYZ), 6, 46, 66, 'X', 20), M['dark']))
    return join('Cylinder', parts)

def build_all():
    materials()
    O = {}
    O['Frame'] = build_frame(); O['Shroud'] = build_shroud(); log('upper')
    O['Tube'] = build_tube(); O['Lower'] = build_lower(); O['Grip'] = build_grip(); O['Cylinder'] = build_cylinder(); log('lower')
    O['Hammer'] = mat(bevel(prism('Hammer', smooth([(-6, 122), (8, 132), (4, 150), (-20, 166), (-40, 168), (-38, 160), (-18, 154), (-8, 140)], 1), 'Y', -4.2, 4.2), 0.6, 2), M['steel'])
    O['Trigger'] = mat(bevel(prism('Trigger', smooth([(66, 86), (64, 72), (62, 56), (68, 52), (73, 58), (76, 74), (78, 86)], 2), 'Y', -3.0, 3.0), 0.8, 3), M['steel'])
    yS = 16.6 + 0.15
    def both(txt, w, cx, z, y=yS):
        return [place(text_mesh(txt, w), lambda u, v: (cx - u, y, z + v)), place(text_mesh(txt, w), lambda u, v: (cx + u, -y, z + v))]
    yR = 14.55
    lg = lambda: strip_mesh([gear((0, 0), 7, 5.6, 4.0, 10), gear((0, 0), 2.6, 2.0, 1.2, 6)])
    yG = 19.2 + 0.15
    d = (both('SN: UT-99834-B', 34, 54, 140) + both('FOUNDRY UTILITARIAN', 100, 340, 116, yR) + both('CAL: 12.7mm', 28, 52, 112)
         + both('CAUTION: OVERSIZED CYLINDER', 86, 300, 107, yR)
         + [place(lg(), lambda u, v: (gmap(86, 0)[0] - u, yG, gmap(86, 0)[1] + v)), place(lg(), lambda u, v: (gmap(86, 0)[0] + u, -yG, gmap(86, 0)[1] + v))])
    O['Decals'] = mat(join('Decals', d), M['decal'])
    return finish(O, 'FoundryUtilitarian', dict(Decals='Frame'),
                  {'Cylinder': Vector((0, 0, CYZ)), 'Hammer': Vector((0, 0, 128)), 'Trigger': Vector((70, 0, 84))})

run(build_all, 'utr_v2')
