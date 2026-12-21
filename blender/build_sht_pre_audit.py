# SHOT IT bullpup rifle (Rare Grade). Ref: Rare Grade/Shot It.jpg, crop 85,180,1310,600, flipped, x0.88 (refs/rare/sht_grid.png).
# Muzzle px 5, bore y 112, ~1065 px -> ~960 mm.
# Identity: slotted brake on a thin exposed barrel, top rail with windowed upper handguard, open bay with twisted copper
# braids and a cartridge strip, tapered lower handguard, big skeletal frame with a thumbhole and a loop grip, bullpup
# body with a side latch and tall butt, teal mini red-dot. Third-party text replaced with original decals.
import os
GID, ASSETS, GLB = 'sht', 'assets_rare_sht', 'sht.glb'
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'rare_common.py'), encoding='utf8').read())

PX0, PY0, MMPX = 5, 112, 0.9
C0 = (-0.48, 0, -0.08)
def rel(dx, dy, dz): return (C0[0] + dx, C0[1] + dy, C0[2] + dz)
SHOTS = {'side': (rel(0.0, 2.3, 0.0), C0), 'hero': (rel(1.2, 1.5, 0.4), C0),
         'q_front_hi': (rel(1.2, 1.1, 0.9), C0), 'q_rear_hi': (rel(-1.25, 1.0, 0.9), C0),
         'q_front_low': (rel(1.2, -1.25, -0.5), C0), 'q_rear_right': (rel(-1.2, -1.35, 0.4), C0),
         'front': (rel(2.3, 0.0, 0.0), C0), 'rear': (rel(-2.3, 0.0, 0.0), C0),
         'top': (rel(0.0, 0.002, 2.3), C0), 'under': (rel(0.0, 0.002, -2.3), C0)}
GROUPS = {'upper': ['Barrel', 'Upper', 'Sight', 'Decals'], 'lower': ['Lower', 'Frame', 'Body', 'Grip', 'Trigger'],
          'attach': ['Cables', 'Strip', 'SightGlass']}

def materials():
    base_materials()
    metals('sht', body='#4f5d6c', dark='#2e3135', seed=7900)
    M['steel'] = worn('sht_steel', '#6b7077', '#5c6168', metal=1.0, rough=0.33, wear='#bec3c8', wear_rough=0.15, edge=1.0, patch=0.35, scratch=0.6, dirt=0.5, seed=7908)
    M['teal'] = simple('sht_teal', '#2fa6a8', metal=0.6, rough=0.3)

def plathe(name, prof, seg, z, y=0.0):
    t = lathe(name, prof, seg, (0, 0)); t.rotation_euler = (pi / seg, 0, 0); t.location.z = z; t.location.y = y
    bpy.context.view_layer.update(); bpy.ops.object.select_all(action='DESELECT'); t.select_set(True)
    bpy.context.view_layer.objects.active = t; bpy.ops.object.transform_apply(location=True, rotation=True); return t

def build_barrel():
    zb = Z(112)
    b = plathe('Barrel', [(X(5), 0), (X(5), 13), (X(10), 15), (X(70), 15), (X(78), 13), (X(90), 16), (X(128), 16), (X(132), 9),
                          (X(320), 9), (X(320), 0)], 12, zb)
    cut(b, plathe('bbore', [(X(-5), 0), (X(-5), 6), (X(60), 6), (X(60), 0)], 12, zb))
    for x in (18, 42):
        for sgn in (1, -1):
            cut(b, box('bslot', X(x + 14), X(x), *sorted((sgn * 4, sgn * 20)), zb + 6, zb - 6))
    parts = [mat(bevel(b, 0.4, 1), M['steel'])]
    for x in range(140, 300, 40):
        parts.append(mat(bevel(plathe('bclamp', [(X(x), 0), (X(x), 12.5), (X(x + 8), 12.5), (X(x + 8), 0)], 12, zb), 0.3, 1), M['an']))
    for x in (95, 110):
        parts.append(mat(bevel(plathe('bk', [(X(x), 0), (X(x), 17.5), (X(x + 6), 17.5), (X(x + 6), 0)], 12, zb), 0.3, 1), M['an']))
    return join('Barrel', parts)

UPPER = [(290, 72), (305, 62), (790, 62), (800, 75), (800, 98), (290, 98)]
def build_upper():
    u = tprism('Upper', cp(UPPER, 5), 30.0, top=10, bot=0, ends=6)
    for k in range(6):
        through(u, [(350 + 33 * k, 77), (372 + 33 * k, 77), (372 + 33 * k, 88), (350 + 33 * k, 88)], ch=3)
    parts = [mat(bevel(u, 0.5, 1), M['an'])]
    for k in range(26):
        x = 305 + 18 * k
        parts.append(mat(bevel(box('rt', X(x + 10), X(x), -14, 14, Z(56), Z(64)), 2.0, 1), M['an']))
    for sgn in (1, -1):                                                                          # bay side rails
        parts.append(mat(bevel(box('urail', X(800), X(295), *sorted((sgn * 26, sgn * 30)), Z(96), Z(102)), 1.0, 1), M['gm']))
        parts.append(mat(bevel(box('lrail', X(800), X(295), *sorted((sgn * 26, sgn * 30)), Z(134), Z(140)), 1.0, 1), M['gm']))
        for x in (300, 590, 790):
            parts.append(mat(bevel(box('post', X(x + 10), X(x), *sorted((sgn * 22, sgn * 30)), Z(96), Z(140)), 1.0, 1), M['steel']))
    return belt(join('Upper', parts), Z(80), Z(82), 1.0)

def build_cables():
    out = []
    for k in range(3):
        y = -10 + 10 * k
        pts = []
        for i in range(9):
            x = 330 + 32 * i
            ph = i * 0.9 + k * 2.1
            pts.append((X(x), y + 9 * sin(ph), Z(116 + 8 * cos(ph))))
        for a, b in zip(pts, pts[1:]):
            out.append(rod(Vector(a), Vector(b), 4.0, M['copper'], 8))
    for x in (320, 600):
        out.append(mat(bevel(box('cterm', X(x + 14), X(x), -20, 20, Z(102), Z(132)), 1.5, 1), M['steel']))
    out.append(mat(box('GlowTag', X(330), X(320), -20.6, 20.6, Z(110), Z(118)), M['cyan']))
    return join('Cables', out)

def build_strip():
    s = mat(bevel(box('Strip', X(785), X(610), -22, 22, Z(100), Z(134)), 1.5, 1), M['an'])
    parts = [s]
    for k in range(12):
        x = 620 + 13 * k
        parts.append(mat(cyl('rnd', (0, Z(117)), 5.0, X(x + 9), X(x), 'X', 10) if False else bevel(box('rnd', X(x + 9), X(x), -23.5, 23.5, Z(104), Z(130)), 1.5, 1), M['bronze'] if 'bronze' in M else M['copper']))
    return join('Strip', parts)

LOWER = [(290, 138), (800, 138), (800, 160), (560, 168), (420, 175), (310, 205), (295, 200)]
def build_lower():
    l = tprism('Lower', cp(LOWER, 6), 25.0, top=4, bot=12, ends=6)
    pocket(l, [(330, 148), (520, 146), (520, 162), (340, 165)], 28.0, depth=2.5, ch=2)
    parts = [mat(bevel(l, 0.5, 1), M['body'])]
    for sgn in (1, -1):
        for x in range(320, 790, 38):
            parts.append(kplate([(x, 140), (x + 6, 140), (x + 6, 155), (x, 155)], sgn, 25.0, 2.6, M['gm'], ch=1))
        for x, y in ((300, 150), (640, 155)):
            parts.append(kpin((x, y), sgn, 25.0, 2.6, M['bare']))
    return join('Lower', parts)

FRAME = [(540, 160), (800, 160), (900, 225), (800, 290), (735, 330), (610, 332), (595, 300), (630, 240), (590, 215), (545, 205)]
def build_frame():
    f = tprism('Frame', cp(FRAME, 10), 19.0, top=6, bot=8, ends=8)
    through(f, [(560, 175), (625, 172), (645, 195), (615, 210), (565, 200)], ch=5)               # thumbhole
    through(f, [(640, 215), (690, 205), (760, 235), (720, 300), (625, 312)], ch=5)               # grip loop
    parts = [mat(bevel(f, 0.5, 1), M['body'])]
    for sgn in (1, -1):
        parts.append(kplate([(760, 245), (870, 225), (800, 285), (745, 300)], sgn, 19.0, 3.0, M['gm'], ch=3))
        parts.append(kplate([(615, 318), (730, 318), (725, 328), (615, 328)], sgn, 19.0, 2.0, M['an'], ch=1))
        for x in range(560, 900, 30):
            parts.append(kplate([(x, 162), (x + 5, 162), (x + 5, 172), (x, 172)], sgn, 19.0, 2.6, M['gm'], ch=1))
        for x, y in ((600, 175), (790, 175), (880, 225)):
            parts.append(kpin((x, y), sgn, 19.0, 2.4, M['bare']))
    return belt(join('Frame', parts), Z(250), Z(253), 1.5)

GRIP = [(634, 212), (692, 202), (718, 228), (692, 316), (620, 318)]
def build_grip():
    g = tprism('Grip', cp(GRIP, 6), 15.0, top=5, bot=5, ends=5)
    parts = [mat(bevel(g, 0.5, 1), M['rub'])]
    for sgn in (1, -1):
        for k in range(3):
            parts.append(kpin((665 + 8 * k, 240 + 20 * k), sgn, 15.0, 3.0, M['an']))
    return join('Grip', parts)

BODY = [(790, 85), (1030, 82), (1060, 90), (1065, 260), (1020, 262), (920, 245), (870, 205), (790, 180)]
def build_body():
    b = tprism('Body', cp(BODY, 8), 37.0, top=17, bot=14, ends=8)
    pocket(b, [(810, 105), (930, 105), (930, 135), (810, 135)], 32.0, depth=3.0, ch=2)
    through(b, [(985, 238), (1010, 238), (1010, 252), (985, 252)], ch=2)
    parts = [mat(bevel(b, 0.5, 1), M['body'])]
    parts.append(mat(bevel(tprism('pad', cp([(1045, 88), (1068, 92), (1070, 262), (1045, 262)], 4), 34.0, top=7, bot=7, ends=4), 0.4, 1), M['rub']))
    parts.append(mat(bevel(tprism('riser', cp([(800, 76), (940, 74), (940, 88), (800, 90)], 3), 20.0, top=5, bot=0, ends=3), 0.4, 1), M['gm']))
    for sgn in (1, -1):
        parts.append(kplate([(890, 112), (915, 110), (915, 135), (890, 135)], sgn, 37.0, 6.0, M['gm'], ch=2))
        parts.append(kplate([(940, 190), (1020, 188), (1020, 230), (950, 225)], sgn, 37.0, 2.6, M['gm'], ch=3))
        for x in range(800, 1040, 34):
            parts.append(kplate([(x, 150), (x + 6, 150), (x + 6, 172), (x, 172)], sgn, 37.0, 2.6, M['an'], ch=1))
        for x, y in ((805, 160), (1030, 110), (1030, 200)):
            parts.append(kpin((x, y), sgn, 37.0, 2.4, M['bare']))
    for x in range(810, 1030, 36):
        parts.append(mat(bevel(box('bcap', X(x + 22), X(x), -18, 18, Z(78), Z(86)), 2.0, 1), M['an']))
    return belt(join('Body', parts), Z(140), Z(143), 1.5)

def build_sight():
    s = tprism('Sight', cp([(545, 30), (555, 8), (595, 8), (605, 30), (605, 50), (545, 50)], 3), 15.0, top=4, bot=0, ends=3)
    cut(s, box('swin', X(598), X(552), -20, 20, Z(14), Z(36)))
    parts = [mat(bevel(s, 0.4, 1), M['teal'])]
    parts.append(mat(bevel(box('smount', X(650), X(540), -14, 14, Z(48), Z(56)), 1.5, 1), M['an']))
    parts.append(mat(bevel(box('sbox', X(650), X(605), -12, 12, Z(36), Z(50)), 1.5, 1), M['gm']))
    glass = mat(box('SightGlass', X(577), X(574), -15, 15, Z(14), Z(36)), M['glass'])
    glow = mat(box('GlowDot', X(575), X(574.5), -2, 2, Z(24), Z(27)), M['cyan'])
    return join('Sight', parts), glass, glow

def build_all():
    materials()
    O = {}
    O['Barrel'] = build_barrel(); O['Upper'] = build_upper(); O['Cables'] = build_cables(); O['Strip'] = build_strip(); log('front')
    O['Lower'] = build_lower(); O['Frame'] = build_frame(); O['Grip'] = build_grip(); O['Body'] = build_body()
    O['Sight'], O['SightGlass'], O['GlowDot'] = build_sight()
    O['Trigger'] = mat(bevel(_flat_prism('Trigger', smooth(PP([(600, 195), (610, 195), (614, 212), (607, 224), (601, 222), (604, 210)]), 1), 'Y', -2.4, 2.4), 0.3, 1), M['bare'])
    d = []
    for sgn in (1, -1):
        d.append(place(text_mesh('SH-44 // SHOT IT', 28), lambda u, v, s=sgn: ((X(840) if s > 0 else X(1010)) - s * u, s * 37.2, Z(178) + v)))
    for o in d: mat(o, M['decal'])
    O['Decals'] = join('Decals', d)
    return finish(O, 'ShotIt', dict(Decals='Body', Barrel='Upper', Upper='Body', Cables='Upper', Strip='Upper', Lower='Body', Frame='Body',
                                    Grip='Frame', Sight='Upper', SightGlass='Sight', GlowDot='Upper'),
                  {'Trigger': P3(604, 195)})

run(build_all, 'sht')
