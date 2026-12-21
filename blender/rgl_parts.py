# RO9UEL1KE v2 parts (exec'd by build_rgl.py). Traced on the user's sheet "RO9UEL1KE (Rougelike) .jpg": raw side-view px everywhere, P()/V3()
# level it (5% shear); widths and the deck layout come from the top view (tp px -> um()), the rear from the ADS view. Near side = +Y.
# Four square barrels in two brushed boxes with orange circuit inlays; circuit board gallery; twin plasma tubes; cartridge deck with slot,
# cartridge, bottle pocket and hologram projectors; iridescent flame shell: crests, skin, three flames, keel with three talons; ribbed rear
# cylinder; knight-mask armour with side horns and dome screen; raked pad grip with buttons, spur and tail pin.
# Moving: Trigger (claw), Mag (cartridge), RecoilBolt (bottle carrier). SunCore = painted plasma trough, GlassTubes = tube glass.
exec(open(os.path.join(_d, 'sgn_parts.py'), encoding='utf8').read().split('\ndef build_muzzle')[0].replace("'BV = 289'", "'BV = 583'"))
def lv(u, v): return v + 0.05 * (u - 100)
GP, GP2, HG = [], [], []
HB, YT, VT, TR = 47.0, 29.0, 560.0, 15.6                           # box half-width, tube centre y / level v / glass radius
_UT = [(64, 100), (195, 285), (232, 330), (312, 423), (420, 535), (600, 745), (692, 832), (745, 920), (862, 1000), (1047, 1190)]
def um(t):
    for (a, A), (b, B) in zip(_UT, _UT[1:]):
        if t <= b or b == 1047: return A + (B - A) * (t - a) / (b - a)
def ty(v): return (v - 201) * 0.64
def ZL(v): return _P0(0, v)[1]
def bx(u0, u1, y0, y1, v0, v1, m, b=0.5):                          # level-v block
    o = gbox('bx', X(u1), X(u0), y0, y1, ZL(v1), ZL(v0)); return mat(bevel(o, b, 1) if b else o, m)
def tpl(pts, v, t, m, b=0.15):                                     # plate on the deck, outline in top-view px
    o = _flat_prism('tp', [(X(um(a)), ty(c)) for a, c in pts], 'Z', ZL(v) - 0.6, ZL(v) + t)
    return mat(bevel(o, b, 1) if b else o, m)
def stroke(path, w):
    L, R = [], []
    for i, (u, v) in enumerate(path):
        a, b = path[max(i - 1, 0)], path[min(i + 1, len(path) - 1)]; d = math.hypot(b[0] - a[0], b[1] - a[1]) or 1; nx, ny = -(b[1] - a[1]) / d, (b[0] - a[0]) / d; k = 1.0
        if 0 < i < len(path) - 1:
            e = math.hypot(u - a[0], v - a[1]) or 1; k = min(1.5, 1 / max(0.5, abs(((u - a[0]) * (b[0] - a[0]) + (v - a[1]) * (b[1] - a[1])) / e / d)))
        L.append((u + nx * w * k, v + ny * w * k)); R.append((u - nx * w * k, v - ny * w * k))
    return L + R[::-1]
def tst(path, w, v, m, t=0.5): return tpl(stroke(path, w), v, t, m, 0)
def plt(pts, s, y, m, t=0.6): return mat(_flat_prism('pl', PP(pts), 'Y', min(s * (y - 0.8), s * (y + t)), max(s * (y - 0.8), s * (y + t))), m)
def inlay(path, w, s, y, m): return [plt(stroke(path, w + 1.0), s, y, M['blk'], 0.25), plt(stroke(path, w), s, y, m, 0.55)]
def cm3(P_, sub):                                                  # catmull through tuples of any length
    out = []
    for i in range(len(P_) - 1):
        a, b, c, d = P_[max(i - 1, 0)], P_[i], P_[i + 1], P_[min(i + 2, len(P_) - 1)]
        for k in range(sub): t = k / sub; out.append(tuple(0.5 * (2 * b[j] + (c[j] - a[j]) * t + (2 * a[j] - 5 * b[j] + 4 * c[j] - d[j]) * t * t + (3 * b[j] - a[j] - 3 * c[j] + d[j]) * t ** 3) for j in range(len(b))))
    out.append(tuple(P_[-1])); return out
def rs(P_, n):                                                     # resample a smoothed (u, v, y) curve to n points by length
    C = [V3(u, v, y) for u, v, y in cm3(P_, 8)]; L = [0]
    for a, b in zip(C, C[1:]): L.append(L[-1] + (b - a).length)
    out = []; j = 0
    for k in range(n):
        d = L[-1] * k / (n - 1)
        while j < len(L) - 2 and L[j + 1] < d: j += 1
        f = (d - L[j]) / max(1e-6, L[j + 1] - L[j]); out.append(C[j].lerp(C[j + 1], min(1, f)))
    return out
def blade(A, B, m, s=1, out=3.0, inn=1.5, n=6, N=22, up=0.6, pw=0.75):   # curved plate between two edge curves (u, v, y), swelling outward
    A = [Vector((p.x, p.y * s, p.z)) for p in rs(A, N)]; B = [Vector((p.x, p.y * s, p.z)) for p in rs(B, N)]; bm = bmesh.new(); R = []
    W = max((a - b).length for a, b in zip(A, B))
    for i in range(N):
        a, b = A[i], B[i]; t = (A[min(i + 1, N - 1)] + B[min(i + 1, N - 1)] - A[max(i - 1, 0)] - B[max(i - 1, 0)]); nr = t.cross(b - a)
        ref = Vector((0, s, up)); nr = nr.normalized() if nr.length > 1e-6 else ref.normalized(); nr = nr if nr.dot(ref) > 0 else -nr
        k = min(1.0, 0.25 + (a - b).length / W); rg = []
        for j in range(n + 1): q = j / n; rg.append(a.lerp(b, q) + nr * out * k * max(0, math.sin(math.pi * q)) ** pw)
        for j in range(n - 1, 0, -1): q = j / n; rg.append(a.lerp(b, q) - nr * inn * k * max(0, math.sin(math.pi * q)) ** pw)
        R.append([bm.verts.new(p) for p in rg])
    c = len(R[0])
    for X0, X1 in zip(R, R[1:]):
        for j in range(c): bm.faces.new((X0[j], X0[(j + 1) % c], X1[(j + 1) % c], X1[j]))
    bm.faces.new(R[0][::-1]); bm.faces.new(R[-1]); bmesh.ops.remove_doubles(bm, verts=bm.verts, dist=0.02); bmesh.ops.dissolve_degenerate(bm, edges=bm.edges, dist=0.01)
    o = mat(mk('bl', bm), m)
    for f in o.data.polygons: f.use_smooth = True
    return o
def xloft(name, S_, m, sub=4):                                     # mirrored cross-sections [(half-width, v)...] top->bottom lofted along the bore
    F = [(u,) + tuple(x for w, v in prof for x in (w, v)) for u, prof in S_]; bm = bmesh.new(); R = []
    for e in cm3(F, sub):
        u = e[0]; h = [(max(0.0, e[i]), Z(lv(u, e[i + 1]))) for i in range(1, len(e), 2)]
        R.append([bm.verts.new((X(u), w, z)) for w, z in h] + [bm.verts.new((X(u), -w, z)) for w, z in h[::-1]])
    c = len(R[0])
    for A, B in zip(R, R[1:]):
        for j in range(c): bm.faces.new((A[j], A[(j + 1) % c], B[(j + 1) % c], B[j]))
    bm.faces.new(R[0][::-1]); bm.faces.new(R[-1]); bmesh.ops.remove_doubles(bm, verts=bm.verts, dist=0.01); o = mat(mk(name, bm), m)
    for f in o.data.polygons: f.use_smooth = len(f.vertices) == 4
    return o
def edge(P_, s, r, m): return mat(tube_path('ed', [Vector((p.x, p.y * s, p.z)) for p in rs(P_, max(6, len(P_) * 4))], r, m, 4), m)
def pcut(ob, pts, y0=-70, y1=70):
    bm = bmesh.new(); H = [P(*q) for q in pts]; A = [bm.verts.new((x, y0, z)) for x, z in H]; B = [bm.verts.new((x, y1, z)) for x, z in H]; n = len(H)
    for k in range(n): bm.faces.new((A[k], A[(k + 1) % n], B[(k + 1) % n], B[k]))
    bm.faces.new(A[::-1]); bm.faces.new(B); bmesh.ops.recalc_face_normals(bm, faces=bm.faces); cut(ob, mk('pc', bm)); return ob
def irid(m, stops, dn):                                            # oil-slick metal: upward faces turn mauve, undersides fall to navy
    nt = m.node_tree; b = next(n for n in nt.nodes if n.type == 'BSDF_PRINCIPLED'); g = nt.nodes.new('ShaderNodeNewGeometry'); sp = nt.nodes.new('ShaderNodeSeparateXYZ'); nt.links.new(g.outputs['Normal'], sp.inputs[0])
    nz = nt.nodes.new('ShaderNodeTexNoise'); nz.inputs['Scale'].default_value = 9.0; nz.inputs['Detail'].default_value = 1.0; nt.links.new(g.outputs['Position'], nz.inputs['Vector'])
    ad = nt.nodes.new('ShaderNodeMath'); ad.operation = 'MULTIPLY_ADD'; ad.inputs[1].default_value = 0.9; nt.links.new(nz.outputs[0], ad.inputs[0]); nt.links.new(sp.outputs['Z'], ad.inputs[2])
    mr = nt.nodes.new('ShaderNodeMapRange'); mr.inputs['From Min'].default_value = -0.5; mr.inputs['From Max'].default_value = 1.5; nt.links.new(ad.outputs[0], mr.inputs['Value'])
    rp = nt.nodes.new('ShaderNodeValToRGB'); nt.links.new(mr.outputs[0], rp.inputs[0]); e = rp.color_ramp.elements; e[0].position = 0.0; e[1].position = 1.0
    hx = lambda h: tuple((int(h[i:i + 2], 16) / 255) ** 2.2 for i in (1, 3, 5)) + (1,)
    e[0].color = hx(dn); e[1].color = hx(stops[-1]); n = len(stops)
    for k, c in enumerate(stops[:-1]): x = e.new(0.32 + 0.42 * k / max(1, n - 2)); x.color = hx(c)
    i = b.inputs['Base Color']
    for l in list(i.links): nt.links.remove(l)
    nt.links.new(rp.outputs[0], i)
    BAKE[m.name]['color'] = rp.outputs[0]                          # the colour bake reads this socket, not the shader input
def neb_mat():                                                     # plasma backdrop: violet / blue clouds streaked along the tube, gold haze
    m = simple('rgl_neb', '#203080', rough=0.8); nt = m.node_tree; b = next(n for n in nt.nodes if n.type == 'BSDF_PRINCIPLED'); g = nt.nodes.new('ShaderNodeNewGeometry'); mp = nt.nodes.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value = (22, 80, 80)
    z = nt.nodes.new('ShaderNodeTexNoise'); z.inputs['Scale'].default_value = 1.0; z.inputs['Detail'].default_value = 5; z.inputs['Distortion'].default_value = 1.6; r = nt.nodes.new('ShaderNodeValToRGB'); e = r.color_ramp.elements
    e[0].position = 0.28; e[0].color = (0.012, 0.012, 0.07, 1); e[1].position = 0.70; e[1].color = (0.9, 0.62, 0.2, 1)
    for pos, c in ((0.38, (0.03, 0.05, 0.32, 1)), (0.48, (0.08, 0.17, 0.8, 1)), (0.59, (0.30, 0.26, 0.62, 1))): x = e.new(pos); x.color = c
    nt.links.new(g.outputs['Position'], mp.inputs['Vector']); nt.links.new(mp.outputs['Vector'], z.inputs['Vector']); nt.links.new(z.outputs[0], r.inputs[0]); nt.links.new(r.outputs[0], b.inputs['Base Color']); nt.links.new(r.outputs[0], b.inputs['Emission Color']); b.inputs['Emission Strength'].default_value = 1.0
    return m
def xtube(name, pr, y, v, m, seg=32, a0=0, a1=360):                # lathe round an axis at (y, level v); partial sweep for the trough
    bm = bmesh.new(); R = []; full = a1 - a0 >= 360; n = seg if full else seg + 1
    for k in range(n): a = math.radians(a0 + (a1 - a0) * k / seg); R.append([bm.verts.new((X(u), y + r * math.cos(a), ZL(v) + r * math.sin(a))) for u, r in pr])
    for k in range(n if full else n - 1):
        A, B = R[k], R[(k + 1) % n]
        for i in range(len(pr) - 1): bm.faces.new((A[i], A[i + 1], B[i + 1], B[i]))
    bmesh.ops.remove_doubles(bm, verts=bm.verts, dist=0.01); bmesh.ops.dissolve_degenerate(bm, edges=bm.edges, dist=0.005); o = mat(mk(name, bm), m)
    for f in o.data.polygons: f.use_smooth = True
    return o
def add(o): (GP2 if o.data.materials[0] == M['tp'] else GP).append(o)
def tb3(pts, r, m, n=4): return mat(tube_path('t3', [Vector(p) for p in pts], r, m, n), m)
def bm_arc(u0, u1, r, th, hf, s, zc, m, n=4):                      # thin curved tile on the rear cylinder
    bm = bmesh.new(); A = []
    for k in range(n + 1): a = th - hf + 2 * hf * k / n; A.append([bm.verts.new((X(u), s * q * math.cos(a), zc + q * math.sin(a))) for u in (u0, u1) for q in (r, r - 1.6)])
    for p, q in zip(A, A[1:]):
        for i, j in ((0, 2), (2, 3), (3, 1), (1, 0)): bm.faces.new((p[i], p[j], q[j], q[i]))
    bm.faces.new([A[0][i] for i in (0, 1, 3, 2)]); bm.faces.new([A[-1][i] for i in (0, 2, 3, 1)]); return mat(mk('ar', bm), m)

def bp(q, hw, w, m, y): return mat(bevel(_flat_prism('bp', PP(q), 'Y', y - hw, y + hw), w, 1), m)   # true-planar bevelled plate
def build_front(s):                                                # one side: two barrel boxes, gallery, plasma tube
    p = []; D = M['dk']; BL = M['blk']; OR = M['org']; g = lambda a, b: (min(s * a, s * b), max(s * a, s * b))
    p.append(bp([(104, 522), (328, 515), (328, 559), (104, 571)], 18.0, 4.4, M['stl'], s * YT))
    p.append(bp([(104, 597), (290, 587), (490, 576), (535, 573), (650, 562), (760, 556), (800, 560), (800, 600), (560, 616), (104, 643)], 18.0, 4.8, M['stl'], s * YT))
    for v0, v1 in ((523, 570), (599, 642)):                        # black stepped end caps, two square bores each, orange + blue outlines
        top = v0 < 560; y0, y1 = g(8, 46); cap = bx(95, 106, y0, y1, v0, v1, BL, 4.2); cut(cap, gbox('n', X(101), X(90), *g(41, 60), ZL(v0 + 14 if top else v1 + 4), ZL(v0 - 4 if top else v1 - 14))); p.append(cap); vm = (v0 + v1) / 2
        for yy_ in (18.5, 33.5):
            a, b = g(yy_ - 5.6, yy_ + 5.6); cut(cap, gbox('b', X(140), X(80), a, b, ZL(vm + 10), ZL(vm - 10)))
            fr = bx(92.5, 97, a - 1.3, b + 1.3, vm - 12.3, vm + 12.3, D, 0.5); cut(fr, gbox('b', X(140), X(80), a, b, ZL(vm + 10), ZL(vm - 10))); p.append(fr); p.append(bx(104.5, 106.5, a, b, vm - 10, vm + 10, BL, 0))
            add(bx(103.2, 105.2, a + 2.4, b - 2.4, vm - 5.5, vm + 5.5, M['cy'] if yy_ < 25 else M['vg'], 0))
        Q = [(9.5, v0 + 2), (39, v0 + 2), (39, v0 + 16), (44.5, v0 + 16), (44.5, v1 - 2)] if top else [(9.5, v1 - 2), (39, v1 - 2), (39, v1 - 16), (44.5, v1 - 16), (44.5, v0 + 2)]
        p.append(tb3([(X(94.8), s * a, ZL(b)) for a, b in Q], 0.55, OR)); add(tb3([(X(94.8), s * a, ZL(b)) for a, b in ((24.6, v0 + 5), (9.5, v0 + 5), (9.5, v1 - 6), (24.6, v1 - 6))], 0.5, M['vg']))
    # gallery between the boxes: dark spine, ribbed blocks, circuit board with chips
    p.append(bx(100, 800, *g(9, 36), 566, 602, BL, 0.4))
    for a, b in ((118, 131), (133, 146), (148, 160), (162, 175)): p.append(bx(a, b, *g(34, 41 if a < 140 else 39.5), 571, 598 if a < 146 else 592, D, 0.6))
    p.append(plt([(164.5, 566.5), (172, 566), (172, 571.5), (164.5, 572)], s, 40.0, OR, 0.8)); p.append(bx(176, 326, *g(34, 38), 568, 598, M['pcb'], 0.2)); random.seed(5)
    for u, v, w, h in ((188, 580, 26, 7), (224, 569, 14, 8), (254, 570, 26, 9), (286, 566, 20, 15), (238, 580, 9, 6)):
        p.append(plt([(u, v), (u + w, v - .5), (u + w, v + h - .5), (u, v + h)], s, 38.2, BL, 1.3))
        for k in range(int(w / 3)):
            for q in ((v - 1.8, v), (v + h - .5, v + h + 1.4)): p.append(plt([(u + 1 + k * 3, q[0]), (u + 2.4 + k * 3, q[0]), (u + 2.4 + k * 3, q[1]), (u + 1 + k * 3, q[1])], s, 38.1, M['sol'], 0.5))
    for k in range(46): u, v = random.uniform(181, 320), random.uniform(562, 586); w, h = random.choice(((1.6, 1.0), (1.0, 1.8), (2.6, 1.2))); p.append(plt([(u, v), (u + w, v), (u + w, v + h), (u, v + h)], s, 38.1, random.choice((M['sol'], M['sol'], M['grn'], BL)), 0.6))
    for k in range(9): v = 566 + k * 2.4; a = random.uniform(180, 230); b = a + random.uniform(25, 80); p.append(tube([(a, v), (a + 4, v - 2), (b, v - 2 - (b - a) * .05)], s * 38.0, M['grn'], 0.28))
    p.append(bx(320, 327, *g(34, 43), 567, 602, D, 0.5))
    # circuit inlays, seams, vents and the sight clip on the upper box
    p += inlay([(111, 537), (111, 552), (113, 556.5), (119, 558), (160, 556), (250, 551), (270, 550), (280, 546), (284.5, 538), (284.5, 515)], 2.7, s, HB, OR); p.append(plt([(246, 552), (276, 550), (266, 555), (263, 562), (257, 562.5), (253, 556)], s, HB, OR, 0.55))
    p.append(line([(107.5, 524), (107.5, 568)], s * HB, BL, 0.45))
    for k in range(3): p.append(plt([(312, 543 + k * 3.4), (323, 542.5 + k * 3.4), (323, 544.4 + k * 3.4), (312, 544.9 + k * 3.4)], s, HB, BL, 0.35))
    p.append(bx(108, 127.5, *g(38, 49.2), 505, 537, M['stl'], 0.8)); p.append(plt([(109.8, 507), (125.5, 506), (125.5, 534), (109.8, 535)], s, 49.2, D, 0.5))
    # lower box markings
    for k in range(4): p.append(plt([(207, 599 + k * 5.2), (232, 597.6 + k * 5.2), (232, 599.8 + k * 5.2), (207, 601.2 + k * 5.2)], s, HB, BL, 0.35))
    for q, r in (([(240, 591), (240, 634)], .9), ([(240, 625), (252, 624.4), (252, 634)], .7), (cr2([(265, 590), (265, 603), (269, 612), (278, 618.5), (292, 618.5)], 4) + cr2([(355, 614), (362, 609), (368, 603.5), (374, 605), (376, 612), (376, 622)], 4), .75)): p.append(line(q, s * HB, BL, r))
    p += [plt([(265, 594), (282, 593), (282, 604), (265, 605)], s, HB, BL, .25), plt([(266.5, 595), (281, 594.2), (281, 602.8), (266.5, 603.6)], s, HB, OR, .6)]
    o_ = [(287, 587.5), (345, 583.5), (420, 579), (490, 574.5), (490, 581), (483.5, 581.5), (483.5, 589), (448, 591.5), (417, 584.5), (345, 589.5), (291, 593.5), (287, 591)]
    p.append(plt([(u + (1 if u > 480 else -1 if u < 300 else 0), v + (1.1 if v > 584 else -1.0)) for u, v in o_], s, HB - 0.1, BL, .3)); p.append(plt(o_, s, HB, OR, .6))
    for k in range(3): p.append(plt([(556, 577.5 + k * 4.6), (638, 571 + k * 4.6), (638, 572.8 + k * 4.6), (556, 579.3 + k * 4.6)], s, HB, BL, .35))
    # receiver side: steel panel, ribbed strip with lights
    p.append(bp([(537, 505), (640, 513), (700, 531), (740, 544), (640, 541.5), (537, 547)], 3.0, 0.8, M['stl'], s * 42.5)); p.append(bx(536, 760, *g(20, 41), 528, 596, BL, .4))
    p += [plt([(541, 517), (557, 516.4), (557, 526.5), (541, 527.5)], s, 45.5, BL, .3), plt([(542.4, 518.2), (555.6, 517.6), (555.6, 525.4), (542.4, 526.2)], s, 45.5, OR, .7), line([(648, 528), (648, 540)], s * 45.5, BL, .5)]
    for k in range(8): u = 549 + k * 14.2; p.append(bx(u, u + 12.6, *g(38, 43.6), 570.2, 592, D, 0.5))
    for k in range(6): p.append(line([(535.5, 550 + k * 3.1), (546, 549.6 + k * 3.1)], s * 41.2, M['stl'], .45))
    for u in (592, 606.5): p.append(plt([(u, 544.8), (u + 10, 544.3), (u + 10, 550.3), (u, 551)], s, 43.6, OR, .8))
    p.append(bx(662, 760, *g(34, 43), 570, 592, D, .6))
    # tube housings
    p.append(xtube('h1', [(322, 0), (322, 19.0), (338, 19.4), (339, 18.6), (341, 18.6), (342, 19.4), (350, 18.8), (357, 16.6), (357, 13.5), (352, 0)], s * YT, VT, M['gun2']))
    p.append(xtube('h2', [(495, 0), (489, 13.6), (489, 16.4), (497, 17.6), (505, 18.6), (507, 17.8), (509, 17.8), (510, 19.0), (519, 19.4), (521, 18.4), (523, 19.4), (536, 19.0), (536, 0)], s * YT, VT, M['gun2']))
    # plasma strands flaring round the orb, crossing, flaring again at the cyan ring
    En = cm3([(357, 7), (372, 5), (388, 2.5), (400, 8), (411, 12), (424, 13.2), (437, 11.5), (448, 6), (459, 1.8), (470, 6), (480, 10), (491, 13)], 4)
    for k in range(7):
        f = lambda u: k * 2 * math.pi / 7 + 0.5 * math.sin(u * .05 + k); add(tb3([(X(u), s * YT + r * math.cos(f(u)), ZL(VT) + r * math.sin(f(u))) for u, r in En], 0.55 if k % 2 else 0.8, M['tp']))
    add(xtube('orb', [(409, 0), (411, 4), (416, 7), (423, 8.2), (430, 7), (435, 4), (437, 0)], s * YT, VT, M['cy'], 20)); add(tb3([(X(484), s * YT + 13.6 * math.cos(k * math.pi / 14), ZL(VT) + 13.6 * math.sin(k * math.pi / 14)) for k in range(29)], .8, M['vg'], 5))
    return p

def build_body():
    D = M['dk']; BL = M['blk']; OR = M['org']; S = M['stl']; p = build_front(1) + build_front(-1)
    dk = lambda a, b, c, d, v0, v1, m, bb=.5: bx(um(a), um(b), ty(c), ty(d), v0, v1, m, bb)
    for s in (1, -1):
        T_ = lambda q: [(a, 201 + s * (c - 201)) for a, c in q]; r_ = lambda a, b: sorted((201 + s * a, 201 + s * b))
        p.append(dk(64, 359, *r_(11, 27), 525.5, 600, D)); p += [dk(a, b, *r_(13, 22), 519.5 + k, 530, D, 1.0) for a, b, k in ((112, 133, 0), (200, 222, 2.5), (300, 352, 1))]; p.append(dk(184, 359, *r_(7, 12), 530, 600, BL))
        p.append(mat(bevel(_flat_prism('wg', [(X(um(a)), ty(c)) for a, c in T_([(225, 245), (236, 242), (247, 239), (262, 237), (359, 237), (359, 226), (225, 226)])], 'Z', ZL(530), ZL(521.5)), .4, 1), S))
        for w, m, t in ((3.6, BL, .3), (2.4, OR, .6)): p.append(tst(T_([(195, 274), (195, 242), (193, 235), (187, 230.5), (144, 230.5), (138, 233), (135.5, 238), (135.5, 243)]), w, 521.5, m, t))
        p += [tst(T_([(136, 243.5), (192, 243.5)]), .5, 521.5, BL, .3), tst(T_([(65, 229), (107, 229)]), 2.6, 521.8, OR, .6), tst(T_([(157, 224), (160, 218), (164, 213)]), .5, 525.5, M['blu'], .5)]
        p += [tst(T_(q), .55, 520.8, BL, .35) for q in ([(432, 221.5), (595, 221.5)], [(432, 221.5), (432, 240)], [(596, 221.5), (596, 237)], [(480, 243), (580, 243)], [(616, 219), (616, 252)], [(600, 239.5), (616, 239.5)])]
        p += [tpl(T_([(435, 223.5), (446, 223.5), (446, 232.5), (435, 232.5)]), 520.8, .35, BL, 0), tpl(T_([(436.4, 224.8), (444.6, 224.8), (444.6, 231.2), (436.4, 231.2)]), 520.8, .8, OR, 0)]
        p.append(dk(580, 598, *r_(36, 56), 517, 560, BL, 1.2)); p.append(tpl(T_([(585, 249), (593, 249), (593, 253.5), (585, 253.5)]), 517, .8, OR, 0))
        for a, b in ((600, 615), (617, 646)): p.append(dk(a, b, *r_(44, 57), 525, 541, D, .6))
        g = lambda a, b: (min(s * a, s * b), max(s * a, s * b))
        p += [plt([(727, 509.5), (758, 507.5), (758, 512), (729, 514)], s, 36.4, OR, .6), plt([(777, 507.5), (826, 504), (826, 508), (777, 511.5)], s, 36.6, OR, .6), bx(759, 775, *g(34, 38.5), 526, 548, BL, .5), plt([(764, 498.5), (771, 498), (771, 503), (764, 503.6)], s, 38.5, OR, .6)]
        # blocks behind the pocket with vents + amber readouts
        p += [bx(870, 912, *g(20, 36.8), 526, 582, S, 2.0), bx(912, 925, *g(20, 33), 528, 586, S, 1.2), plt([(870, 510), (911, 507.5), (911, 508.6), (870, 511)], s, 36.8, BL, .3), plt([(884, 511), (905, 509.6), (905, 520), (884, 521.6)], s, 36.8, BL, .4)]
        for u, v, w, h in ((886, 513.4, 6, 4), (898, 512.8, 6, 4), (884, 530, 5, 13), (894, 539, 6, 4)): p.append(plt([(u, v), (u + w, v - .3), (u + w, v + h - .3), (u, v + h)], s, 36.8, OR, .9))
        p += [line([(898, 496.5 + k * 3.2), (907, 496 + k * 3.2)], s * 36.9, BL, .45) for k in range(2)]; p.append(line([(874, 548), (908, 545)], s * 36.8, BL, .5)); p.append(slab('ss', [(922, 490), (931, 473), (936, 470), (948, 470), (941, 490)], 1.6, .4, M['blu'], .5, s * 17))
    # muzzle bridge, receiver core, recessed slot frame
    p.append(dk(78, 124, 189, 213, 540, 592, M['nav'])); p.append(dk(122, 128, 189, 213, 534, 596, BL))
    for c in (197, 205): add(tst([(80, c), (121, c)], .6, 540, M['vg'], .7))
    for a, b in (((97, 191.5), (97, 197)), ((97, 205), (97, 211))): add(tst([a, b], .6, 540, M['vg'], .7))
    p += [dk(358, 600, 143.5, 258.5, 521, 566, S, 2.2), dk(598, 742, 147, 255, 523, 572, S, 2.2), bx(742, 915, -36, 36, 548, 590, D, 2.5), bx(536, 925, -38, 38, 570, 625, BL, 5.0)]
    p += [tst([(359, 200.5), (425, 200.5)], 5.6, 521.2, BL, .3), tst([(359, 200.5), (425, 200.5)], 4.6, 521.2, OR, .7)]
    fr = dk(425, 731, 182, 219, 518.5, 560, D); cut(fr, gbox('sl', X(um(722)), X(um(444)), ty(189.5), ty(211.5), ZL(536), ZL(500))); p.append(fr); p.append(dk(446, 720, 189, 212, 535, 540, M['olv'])); q = [(443, 188.5), (723, 188.5), (723, 212.5), (443, 212.5)]
    p += [tst([q[i], q[(i + 1) % 4]], .7, 518.5, S, .5) for i in range(4)]
    p += [tst(q, .6, 521.8, BL, .35) for q in (cr2([(617, 245), (625, 241), (629, 236), (629, 219)], 4), [(606, 148), (606, 160)], [(628, 148), (628, 160)])]; p.append(tpl([(619, 233), (628, 233), (628, 237), (619, 237)], 521.8, .8, OR, 0))
    p.append(dk(693, 730, 148, 252, 516, 548, D, 1.8)); p += [tst([(694 + a, b), (694 + c, d)], .5, 516, S, .35) for a, b, c, d in ((1, 148.5, 34, 148.5), (34, 148.5, 34, 187), (34, 214, 34, 251.5), (1, 251.5, 34, 251.5))]; p += [tpl([(714, c), (721, c), (720, c + 3), (713, c + 3)], 516, .5, S, 0) for c in (179, 219)]
    for a, b, c, d, v in ((731, 741, 148, 179, 524), (731, 741, 182, 219, 516), (731, 741, 222, 254, 524), (742, 779, 186, 215, 513.5)): p.append(dk(a, b, c, d, v, 560, D, 1.4))
    # ribbed rear cylinder with amber window pairs
    R_ = 28.5; CVz = 569; pr = [(905, 0), (905, R_ - 1.5), (918, R_ - 1.5)]
    for a, b, r in ((742, 779, 0), (780, 792, .5), (793, 805, .5), (806, 816, .5), (817, 828, .5), (829, 841, .5), (842, 854, .5), (855, 864, .9)): u0, u1 = um(a), um(b); pr += [(u0 + .6, R_ - 1.2 + r), (u0 + 1.4, R_ + r), (u1 - .2, R_ + r), (u1 + .4, R_ - 1.2 + r)]
    p.append(xtube('rc', pr + [(1004, 0)], 0, CVz, D, 44)); p.append(dk(781, 855, 195.5, 206.5, 518.6, 530, M['olv'], .3))
    for s in (1, -1):
        for a, b in ((806, 814.5), (818, 827), (831, 839), (843, 852)):
            for th, m, dr, hf in ((0.96, OR, 1.1, .155), (0.96, BL, .75, .19), (1.36, BL, .7, .1)): e = 1 if m == OR else 0; p.append(bm_arc(um(a) + e, um(b) - e, R_ + dr, th, hf, s, ZL(CVz), m))
    return J('Receiver', [o for o in p if o])

def build_upper():                                                 # iridescent shell: crests, side skins, flames
    p = []; B, MV, NV, CY, LI = M['blu'], M['mau'], M['nav'], M['cya'], M['lil']
    for s in (1, -1):
        A_ = [(303, 509, 11), (330, 500, 11.5), (365, 498, 11.5), (408, 496.5, 17), (470, 494, 22), (540, 491.5, 28), (628, 490, 34), (680, 499, 38), (750, 512.5, 40), (820, 527, 41), (850, 533.5, 41), (879, 536, 41.5)]
        B_ = [(303, 509.5, 12), (330, 509, 17), (365, 509, 25), (408, 508, 33), (470, 505, 42), (540, 500, 47), (628, 512, 51), (680, 523.5, 50), (750, 536, 49), (820, 543, 47.5), (850, 542.5, 46), (879, 538.5, 43)]
        p += [blade(A_, B_, MV, s, 2.4, 1.6, 7, 40, 1.2), edge([(u, v - .3, y) for u, v, y in A_], s, .5, CY), edge(B_, s, .55, LI)]
        C_ = [(400, 510.5, 33), (470, 507, 41.5), (530, 503, 46), (600, 509, 49), (650, 518, 50), (700, 528, 49.5), (760, 538, 48.5), (830, 544, 47), (880, 545, 46.5), (915, 548.5, 45), (930, 562, 42)]
        D_ = [(400, 511, 33), (470, 510, 43), (530, 507.5, 47), (600, 515, 49), (650, 528, 50), (700, 548, 51), (738, 594, 51.5), (800, 612, 51), (860, 607, 49), (905, 602, 46), (926, 592, 43)]
        p += [blade(C_, D_, B, s, 2.6, 3.0, 8, 40, .2), edge([(u, v + .4, y + .8) for u, v, y in D_[1:6]], s, .5, CY)]
        # muscle folds flowing back over the skin
        for a, b, o in (([(735, 560, 51), (800, 553, 51), (860, 548, 49), (905, 552, 47)], [(735, 566, 51), (800, 566, 52), (860, 566, 50), (915, 566, 47)], 1.7), ([(716, 592, 51), (780, 584, 52.5), (840, 572, 51), (898, 566, 48)], [(716, 600, 51), (790, 597, 52), (850, 586, 51), (900, 572, 48)], 1.8), ([(745, 572, 52), (800, 570, 52.6), (850, 566, 51)], [(745, 578, 52), (800, 578, 52.6), (850, 572, 51)], 1.2)): p.append(blade(a, b, MV if o > 1.7 else B, s, o, 1, 5, 18, .3))
        p.append(edge([(760, 600, 52), (810, 587, 53), (850, 576, 52.2), (896, 567, 49)], s, .45, LI))
        # three flames
        for a, b in (([(575, 611, 49), (610, 605.5, 51), (645, 592, 52.5), (665, 578, 53), (681, 564, 53)], [(575, 614, 49), (612, 613, 51), (648, 600, 52.5), (674, 583, 53), (681, 564.5, 53)]),
                     ([(580, 614, 49.5), (625, 608, 52.5), (665, 589, 54.5), (695, 568, 55), (718, 549, 55)], [(580, 619, 49.5), (640, 617.5, 52.5), (685, 598, 54.5), (712, 572, 55), (729, 554, 55)]),
                     ([(610, 620, 49.5), (655, 610, 53), (694, 589, 55.5), (720, 566, 56), (741, 546, 56)], [(610, 621, 49.5), (660, 617, 53), (704, 599, 55.5), (730, 572, 56), (741, 546.5, 56)])): p += [blade(a, b, MV, s, 2.0, 1.6, 6, 22, .25), edge([(u, v, y + .5) for u, v, y in a], s, .55, CY), edge([(u, v, y + .3) for u, v, y in b[1:]], s, .45, NV)]
        p.append(slab('tie', [(708, 545), (760, 548), (900, 556), (905, 606), (740, 612), (715, 596)], 2.0, .6, NV, 1, s * 46))
    return J('Upper', [o for o in p if o])

def build_fore():                                                  # keel: one lofted belly, a back-cut heel and three talons a side
    b, NV, CY, LI = M['blu'], M['nav'], M['cya'], M['lil']; tp_ = [(352, 633), (380, 621), (430, 606), (480, 597), (510, 595), (545, 600), (580, 609), (640, 612), (700, 612), (760, 610), (830, 603), (880, 599)]
    bt = [(352, 644), (380, 638.5), (430, 637), (480, 641), (510, 646), (545, 653), (580, 661), (640, 671), (700, 669.5), (760, 662.5), (830, 659.5), (880, 658.5)]; S_ = []
    for (u, a), (_, c) in zip(tp_, bt): h = c - a; w = 50 if u < 860 else 48; q = min(1, (u - 300) / 180); S_.append((u, [(w - 4, a + 1.5), (w, a), (w + .6, a + h * .28), (w - 5 * q, a + h * .5), (w - 16 * q, a + h * .72), (w - 29 * q, a + h * .89), (w - 41 * q, c)]))
    k_ = xloft('Fore', S_, b, 3); pcut(k_, [(890, 606), (880, 608), (871, 614), (866, 625), (865, 636), (870, 644), (875, 650), (875, 655), (872, 659), (900, 668), (900, 606)]); p = [k_]
    def ky(u, v):                                                  # keel half-width at a raw px
        for (u0, A), (u1, B) in zip(S_, S_[1:]):
            if u0 <= u <= u1:
                q = (u - u0) / (u1 - u0); h = [(x0 + (x1 - x0) * q, y0 + (y1 - y0) * q) for (x0, y0), (x1, y1) in zip(A, B)]
                for (w0, v0), (w1, v1) in zip(h, h[1:]):
                    if v0 <= v <= v1: return w0 + (w1 - w0) * (v - v0) / max(.01, v1 - v0)
                return h[-1][0] if v > h[-1][1] else h[0][0]
        return 48
    hug = lambda q: [(u, v, ky(u, v) + .3) for u, v, _ in q]
    for s in (1, -1):
        e = [(u, v - .2, 50.3) for u, v in [(283, 671), (320, 649)] + tp_[1:8]]; p += [edge(e, s, .6, CY), edge([(u, v + 4, y + .5) for u, v, y in e[2:]], s, .5, LI)]
        p.append(blade([(279, 674, 47), (300, 660, 48), (340, 639, 49.5), (385, 619, 50), (430, 607, 48)], [(279, 674.6, 47), (310, 664, 47), (350, 649, 46), (395, 639, 42), (440, 640, 38)], b, s, 3.6, 3.6, 6, 20, .2))
        p += [blade([(218, 671, 30), (238, 653, 33), (275, 638, 38), (330, 628, 42), (380, 626, 42)], [(218, 672, 30), (245, 666, 31), (290, 655, 34), (345, 644, 36), (390, 639, 36)], b, s, 4.0, 4.0, 6, 20, 0), edge([(222, 667, 31), (240, 652, 34.5), (278, 638, 40), (330, 628, 44)], s, .5, CY)]
        p += [blade([(158, 667, 10), (180, 649, 14), (215, 637, 20), (270, 630, 26), (330, 630, 28)], [(158, 668, 10), (190, 660, 12), (230, 649, 16), (290, 641, 20), (345, 640, 22)], b, s, 4.2, 4.2, 6, 20, 0), edge([(162, 662, 12), (183, 648, 16.5), (218, 636.5, 23), (270, 630, 29)], s, .5, CY)]
        # folds sweeping under the belly
        for a, c in (([(625, 622, 50.8), (650, 634, 50), (700, 640, 48.5), (760, 645, 46), (800, 652, 40)], [(625, 625, 50.8), (652, 642, 47), (700, 647, 45.5), (760, 651, 42), (800, 654, 38)]), ([(735, 614, 50.6), (755, 624, 50.4), (785, 639, 47.5), (830, 654, 38)], [(735, 617, 50.6), (752, 631, 50), (780, 645, 46), (826, 657, 36)])): p.append(blade(hug(a), hug(c), NV, s, .9, 1.6, 4, 16, 0))
        p += [edge(hug([(630, 628, 0), (652, 637.5, 0), (700, 643.5, 0), (760, 648, 0)]), s, .45, M['mau']), blade([(680, 614, 51.5), (780, 612, 51.5), (868, 602, 49.5)], [(680, 619, 51.5), (780, 617, 51.5), (868, 607, 49.5)], NV, s, 1.0, 1.0, 4, 14, 0)]
    p.append(bp([(560, 598), (700, 590), (872, 584), (872, 606), (700, 618), (560, 612)], 42, 5, NV, 0))   # liner closing the seam between barrels and keel
    return J('Fore', p)

# own pixel art: little ship, two invaders, stars (row, col, run, colour)
PIX = [(0, 1, 2, 'ylw'), (0, 5, 3, 'ylw'), (0, 10, 3, 'ylw'), (1, 1, 1, 'ylw'), (1, 5, 1, 'ylw'), (1, 7, 1, 'ylw'), (1, 10, 1, 'ylw'), (3, 2, 3, 'red'), (4, 1, 5, 'red'), (5, 1, 1, 'red'), (5, 3, 1, 'wht'), (5, 5, 1, 'red'), (3, 9, 3, 'grn'), (4, 8, 5, 'grn'), (5, 8, 1, 'grn'), (5, 10, 1, 'wht'), (5, 12, 1, 'grn'), (8, 7, 1, 'wht'), (9, 6, 3, 'wht'), (10, 5, 5, 'wht'), (10, 6, 1, 'org'), (10, 8, 1, 'org'), (7, 3, 1, 'ylw'), (8, 12, 1, 'ylw'), (11, 0, 15, 'grn')]
def hexa(pt, a0, a1, b0, b1, h0, h1, m):                           # box in a tilted frame given by pt(a, b, h)
    bm = bmesh.new(); vs = [bm.verts.new(pt(a, b, h)) for h in (h0, h1) for a, b in ((a0, b0), (a1, b0), (a1, b1), (a0, b1))]
    for f in ((0, 1, 2, 3), (7, 6, 5, 4), (0, 4, 5, 1), (1, 5, 6, 2), (2, 6, 7, 3), (3, 7, 4, 0)): bm.faces.new([vs[i] for i in f])
    return mat(mk('hx', bm), m)

def chk(q, n=2, k=.22):                                              # corner cutting on a closed outline
    for _ in range(n): q = [w for a, b in zip(q, q[1:] + q[:1]) for w in ((a[0] + (b[0] - a[0]) * k, a[1] + (b[1] - a[1]) * k), (b[0] - (b[0] - a[0]) * k, b[1] - (b[1] - a[1]) * k))]
    return q
def pil(q, hw, r, m, y, n=3):                                      # plate with a rounded, swollen rim
    o = _flat_prism('pi', PP(chk(q)), 'Y', y - hw, y + hw); o = mat(bevel(o, r, n), m)
    for f in o.data.polygons: f.use_smooth = True
    return o
def UV_HOOK(objs):                                                 # pixel art is ~1.4 mm per pixel: give it 5x texture space before packing
    for o in objs:
        if o.name not in ('Frame', 'Mag'): continue
        ix = {i for i, q in enumerate(o.material_slots) if q.material and q.material.name in ('rgl_red', 'rgl_ylw', 'rgl_wht', 'rgl_grn', 'rgl_org', 'rgl_sky')}; bm = bmesh.from_edit_mesh(o.data); L = bm.loops.layers.uv.active
        for f in bm.faces:
            if f.material_index in ix:
                for l in f.loops: l[L].uv *= 5.0
        bmesh.update_edit_mesh(o.data)
def build_frame():                                                 # rear armour: neck, knight mask, dome, side horns
    b, mv, nv, CY, LI = M['blu'], M['mau'], M['nav'], M['cya'], M['lil']
    nk = [(868, [(30, 566), (33, 575), (33, 590), (26, 604), (12, 611), (4, 612)]), (890, [(31, 562), (35, 576), (34, 592), (24, 607), (12, 615), (5, 618)]), (930, [(31, 556), (38, 575), (38.5, 598), (32, 616), (18, 625), (6, 626)]), (985, [(31, 548), (39, 575), (39, 600), (32, 616), (17, 624), (6, 624.5)]), (1035, [(27, 540), (36, 565), (36, 595), (29, 613), (15, 623), (5, 624)]), (1066, [(20, 536), (28, 555), (28, 568), (22, 578), (11, 583), (4, 584)]), (1100, [(14, 543), (20, 552), (20, 560), (15, 566), (8, 570), (3, 571)])]
    p = [xloft('Frame', nk, b, 3)]
    dm = [(998, [(6, 477), (18, 480), (25, 490), (28.5, 506), (29, 530), (26, 548)]), (1012, [(6, 475.5), (19, 479), (26.5, 490), (29.5, 506), (29.5, 530), (26, 552)]), (1050, [(5, 474), (18, 478), (26, 490), (28, 508), (27.5, 535), (24, 560)]), (1082, [(5, 481), (16, 485), (23, 496), (25, 513), (24.5, 540), (22, 566)]), (1108, [(5, 496), (14, 499), (19.5, 508), (21.5, 523), (21.5, 545), (19, 568)]), (1130, [(4, 515), (10, 518), (15, 526), (17.5, 538), (17.5, 552), (14, 570)]), (1141, [(3, 530), (6, 533), (9, 540), (11, 550), (11, 560), (8, 570)])]
    p.append(xloft('dm', dm, b, 4)); p.append(tb3([(X(999), y, Z(lv(1000, v))) for y, v in ((-28.8, 530), (-28.4, 506), (-25.0, 490), (-18.0, 480), (-6, 477), (6, 477), (18.0, 480), (25.0, 490), (28.4, 506), (28.8, 530))], .8, CY, 5))
    # back screen set into the dome slope
    c = Vector((X(1106), 0, Z(lv(1106, 494.5)))); t = Vector((-(1127 - 1086) * MMPX, 0, -(lv(1127, 513) - lv(1086, 483)) * MMPX)).normalized(); nn = Vector((-t.z, 0, t.x)); nn = nn if nn.z > 0 else -nn; pt = lambda a, y, h: c + t * a + Vector((0, y, 0)) + nn * h
    p += [hexa(pt, -11, 11, -13.5, 13.5, -6, 2.0, M['blk']), hexa(pt, -8.5, 8.0, -9.0, 11.5, 1.5, 2.3, M['sky'])]
    for r, k, n_, col in PIX: p.append(hexa(pt, -8.5 + r * 1.37, -8.5 + (r + 1) * 1.37, -9 + k * 1.37, -9 + (k + n_) * 1.37, 2.0, 2.75, M[col]))
    for k in range(3): p.append(hexa(pt, -7 + k * 4, -5.5 + k * 4, -12, -10.2, 1.5, 2.4, M['wht'] if k < 2 else M['ylw']))
    for s in (1, -1):
        # horn crest: mauve brow rolling off the dome into a double tip
        A_ = [(1006, 479.5, 15), (1030, 482, 26), (1058, 493, 36), (1095, 507, 39), (1130, 515.5, 38), (1160, 517, 36.5), (1191, 508, 33)]; B_ = [(1006, 496, 22), (1034, 497, 33), (1060, 508, 41), (1092, 528, 42.5), (1126, 544, 41), (1164, 541, 38.5), (1191, 508.6, 33)]
        p += [blade(A_, B_, b, s, 3.4, 4.2, 7, 30, .7), blade([(1007, 478, 14), (1031, 481, 25), (1060, 493, 36), (1092, 508, 40.5)], [(1007, 486, 19), (1032, 489, 30), (1060, 501, 40), (1092, 513, 42.5)], mv, s, 2.2, 1.5, 5, 18, .9), edge([(u, v - .4, y) for u, v, y in A_], s, .6, CY), edge([(1030, 496.6, 33), (1060, 508, 42.5), (1092, 527, 44), (1126, 543, 42.5), (1164, 540, 39.5)], s, .55, LI)]
        p += [blade([(1070, 490, 24), (1110, 503, 30), (1145, 515, 33), (1177, 510, 30)], [(1070, 498, 32), (1110, 513, 37), (1148, 526, 36), (1177, 510.5, 30)], b, s, 2.6, 3, 5, 18, .8), blade([(1114, 516, 16), (1128, 510, 21), (1139, 506, 24)], [(1114, 526, 16), (1130, 518, 23), (1139, 506.6, 24)], b, s, 1.5, 1.5, 4, 8, .6)]
        N_ = lambda q, m, hw=2.2, ch=.9, y=39.5: bp(q, hw, ch, m, s * y)
        p += [blade([(914, 527, 38), (926, 508, 39), (942, 498, 40), (962, 493.5, 40.5), (987, 492.5, 40.5)], [(914, 528.5, 38), (930, 518, 41), (945, 507, 42), (963, 502, 42.5), (987, 500.5, 42.5)], mv, s, 1.8, 2.5, 5, 18, .6), blade([(957, 486.5, 31), (972, 486.5, 32), (990, 489, 33)], [(957, 496, 39), (972, 496, 39.5), (990, 497, 39.5)], mv, s, 1.2, 2, 4, 8, .8)]
        p.append(pil([(926, 529), (944, 511), (960, 502), (988, 500), (989, 511), (977, 515), (969, 526), (967, 537), (977, 549), (991, 559), (999, 570), (999, 594), (986, 590), (973, 572), (961, 552), (944, 543)], 4.6, 4.2, b, s * 39.0, 4)); p += [line(cr2(q, 4), s * 43.0, m, r) for q, m, r in (([(932, 527), (948, 511), (964, 505), (985, 504)], mv, .7), ([(976, 518), (970, 528), (969, 537), (979, 549), (992, 560), (998, 572)], mv, .7), ([(950, 541), (964, 553), (975, 571), (986, 586)], nv, .6))]
        p.append(pil([(928, 553), (960, 551), (972, 570), (986, 590), (998, 596), (1062, 589), (1067, 600), (1078, 615), (1070, 623), (1036, 619), (1000, 617), (972, 602), (940, 597), (928, 590)], 5.4, 4.8, b, s * 36.8, 4)); p += [line([(995, 597), (1070, 592)], s * 40.6, nv, .5), line([(1035, 600), (1033, 612)], s * 41.7, LI, .4)]
        # strap with the S-hook and mask jaw
        p.append(blade([(1008, 479, 30), (996, 482, 33), (989, 492, 38), (988.5, 506, 41), (992, 519, 42.5)], [(1011, 481, 33), (1004, 488, 37), (1001, 497, 40.5), (999, 508, 42), (995, 520, 42.5)], mv, s, 1.8, 2.5, 5, 14, .3))
        p.append(N_(cr2([(965, 537.5), (982, 536), (993, 527), (999, 513), (1007, 503), (1018, 500), (1030, 506), (1037, 511)], 4) + cr2([(1037, 513), (1030, 515), (1018, 509), (1009, 513), (1004, 527), (997, 538), (983, 542), (970, 540)], 4), mv, 2.2, .9, 42))
        p.append(N_(cr2([(975, 543), (996, 541), (1004, 533), (1010, 538), (1016, 548), (1022, 551), (1027, 548), (1029, 530), (1031, 514)], 3) + [(1037, 513), (1036, 530), (1034, 548), (1028, 557), (1016, 556), (1006, 546), (998, 548)], nv, 2.0, .8, 41.5)); p.append(N_([(1005, 512), (1017, 511), (1021, 520), (1021, 546), (1016, 545), (1010, 533), (1004, 528)], M['dk'], 1.5, .4, 37.5))
        p.append(N_(cr2([(967, 540), (980, 549), (1000, 555), (1012, 559), (1017, 567), (1013, 582), (1003, 591), (994, 594)], 4) + cr2([(998, 588), (999, 572), (990, 561), (976, 552)], 4), nv, 2.0, .8, 41.5)); p.append(pil([(930, 530), (985, 505), (1045, 505), (1090, 535), (1085, 590), (990, 595), (930, 590)], 6, 4, nv, s * 32.5))
        for k in range(4): p.append(line([(1002 + k * 3.6, 567 - k * .3), (1000 + k * 3.4, 586 - k * 3.2)], s * 43.2, LI, .4))
        for k in range(2): p.append(line([(1000, 569 + k * 5), (1016, 566 + k * 5)], s * 43.2, mv, .4))
        # cheek triangle and fan fins
        p += [pil([(1033, 552), (1042, 549), (1073, 552), (1073, 563), (1046, 586), (1040, 583)], 3.2, 2.0, b, s * 37.5), line([(1040, 567), (1072, 562)], s * 40.6, LI, .5), line([(1040, 553), (1046, 583)], s * 40.2, LI, .4)]
        for a, c_, m in (([(1034, 550, 37), (1036, 525, 38), (1044, 501, 36)], [(1034, 551, 37), (1047, 526, 37), (1049, 503, 35)], b), ([(1036, 551, 36), (1048, 525, 37), (1057, 506, 35)], [(1036, 552, 36), (1056, 530, 35), (1066, 512, 34)], mv), ([(1037, 552, 35), (1058, 527, 35), (1080, 520, 33)], [(1037, 553, 35), (1070, 545, 33), (1090, 535, 30)], b)): p.append(blade(a, c_, m, s, 1.5, 2.5, 5, 14, .1))
        # cheek volute
        p.append(pil([(928, 552), (950, 549), (966, 555), (972, 570), (967, 586), (952, 593), (934, 591), (928, 580)], 4.4, 4.0, mv, s * 40)); p += [line(cr2(q, 4), s * 44.3, m, r) for q, m, r in (([(950, 591), (956, 580), (960, 573)], nv, .8), ([(940, 560), (942, 568), (950, 567), (962, 560)], b, 1.0), ([(958, 589), (969, 578), (969, 564), (957, 554)], LI, .45))]
        p.append(N_([(920, 548), (949, 546), (944, 552), (922, 556)], nv, 1.0, .4, 39))
    fr = J('Frame', [o for o in p if o])                           # the head narrows toward jaw and crown, as in the sheet's rear view
    for w in fr.data.vertices:
        u, v = PX0 - w.co.x / MMPX, BV - w.co.z / MMPX; t = max(0.0, (v - 618) / 48) if u < 1085 else 0; q = max(0.0, (566 - v) / 50) if u < 1000 else 0; w.co.y *= 1 - 0.42 * min(1, t) ** 1.3 - 0.22 * min(1, q) ** 1.3
    return fr

GS = [(1088, 556, 1124, 541, 15.5), (1090, 580, 1141, 562, 18), (1095, 613, 1156, 595, 19.6), (1106, 650, 1168, 632, 20.2), (1118, 686, 1178, 666, 20.2), (1127, 712, 1185, 690, 20.6), (1129, 728, 1190, 709, 22.5), (1127, 742, 1192, 722, 25), (1124, 752, 1186, 738, 25.5), (1129, 757, 1172, 749, 21)]
def gskin(u, vl):                                                  # grip half-width at a levelled side px
    best = 1e9; r = 20
    for A, B in zip(GS, GS[1:]):
        for k in range(8):
            q = k / 8; fu, fv, bu, bv, w = [A[j] + (B[j] - A[j]) * q for j in range(5)]; fv, bv = lv(fu, fv), lv(bu, bv); dx, dy = bu - fu, bv - fv; L = math.hypot(dx, dy); t = ((u - fu) * dx + (vl - fv) * dy) / L / L; d = abs((u - fu) * dy - (vl - fv) * dx) / L
            if d < best: best = d; c = max(-1, min(1, 2 * t - 1)); r = w * max(0.0, 1 - abs(c) ** (2 / .86)) ** (.86 / 2)
    return r
def sgrip(L, s, u=None, v=None):                                   # seat decals built at y = 24 onto the round grip skin
    for o in L:
        for w in o.data.vertices:
            uu, vv = (PX0 - w.co.x / MMPX, BV - w.co.z / MMPX) if u is None else (u, lv(u, v)); w.co.y += s * (gskin(uu, vv) - 24 + .1)
    return L
def build_grip():
    b = M['blu']; p = [gloft('Grip', [((fu, lv(fu, fv)), (bu, lv(bu, bv)), w) for fu, fv, bu, bv, w in GS], b, 30, .86)]
    for s in (1, -1):
        for q, m, r in (([(1111, 548), (1112, 575), (1104, 585)], M['lil'], .45), ([(1122, 553), (1119, 590), (1124, 615), (1119, 636), (1112, 648)], M['mau'], .5), ([(1137, 660), (1134, 682), (1137, 700)], M['cya'], .45), ([(1157, 690), (1158, 720), (1158, 750)], M['cya'], .5), ([(1173, 694), (1169, 705), (1175, 728), (1177, 742)], M['cya'], .5), ([(1100, 620), (1112, 660), (1128, 705)], M['nav'], .6)): p += sgrip([line(cr2(q, 5), s * 24, m, r)], s)
        for u, v in ((1136, 602), (1163, 682)): p += sgrip([PL(circ(u, v, 7.0, 18), s, 24, M['blk'], 1.0, .3), PL(circ(u, v, 5.6, 18), s, 25.2, M['btn'], 1.4, .6)], s, u, v)
        a = math.radians(-21); cu, cv = 1148, 637; w, L = 4.3, 12.0; D_ = [(-w, -L), (w, -L), (w, -w), (L, -w), (L, w), (w, w), (w, L), (-w, L), (-w, w), (-L, w), (-L, -w), (-w, -w)]; rt = lambda k: [(cu + (x * math.cos(a) - y * math.sin(a)) * k, cv + (x * math.sin(a) + y * math.cos(a)) * k) for x, y in D_]
        fp = lambda k, y: _flat_prism('dp', PP(rt(k)), 'Y', min(s * 22, s * y), max(s * 22, s * y)); p += sgrip([mat(fp(1.1, 25), M['blk']), mat(bevel(fp(1.0, 26.6), .6, 1), M['btn'])], s, cu, cv)
        p.append(blade([(1126, 735, 23), (1150, 734, 25.5), (1176, 728, 24), (1190, 716, 14)], [(1124, 752, 25), (1148, 754, 25.5), (1172, 748, 24), (1190, 724, 16)], M['mau'], s, 1.6, 3, 5, 16, .2))
    p.append(slab('spur', [(1178, 692), (1184, 700), (1191, 711), (1182, 709), (1174, 704)], 3.0, 1.0, b, 1)); d = Vector((-(1181 - 1171) * MMPX, 0, -(lv(1181, 768) - lv(1171, 742)) * MMPX)).normalized(); c0 = V3(1171, 742, 0)
    for r0, r1, a, c in ((8.5, 7.5, 0, 7), (5.2, 4.2, 6.5, 17), (3.6, 3.0, 16.5, 18.2)):
        bm = bmesh.new(); bmesh.ops.create_cone(bm, cap_ends=True, segments=20, radius1=r0, radius2=r1, depth=c - a); bm.transform(Matrix.Translation(c0 + d * (a + c) / 2) @ d.to_track_quat('Z', 'Y').to_matrix().to_4x4()); p.append(mat(bevel(mk('pin', bm), .35, 1), M['pin']))
    return J('Grip', [o for o in p if o])

def build_mag():                                                   # grey game cartridge standing in the far slot
    c = -17.0; h = 6.6; L = lambda a, b, y0, y1, v0, v1, m, bb=.3: bx(a, b, y0, y1, v0, v1, m, bb); C2 = M['cart2']
    p = [L(745, 832, c - h, c + h, 463, 524, M['cart'], 1.0), L(747, 830, c - h + 1, c + h - 1, 461.6, 466, M['cart'], .6), L(808, 821, c - 4, c + 4, 460.4, 463, M['red'], .3), L(740, 837, c - h - 2, c + h + 2, 515, 526, M['cart'], .8)]
    for s in (1, -1):
        g = lambda a, b: (min(c + s * a, c + s * b), max(c + s * a, c + s * b)); p += [L(771, 823, *g(h - 1, h + .5), 464.5, 494.5, M['blk'], .2), L(780, 807, *g(h, h + .9), 465.5, 490, M['sky'], .1)]
        for r, k, n_, col in PIX: a = 780 + k * 1.8; p.append(L(a, a + n_ * 1.8, *g(h, h + 1.25), 466 + r * 2.0, 468 + r * 2.0, M[col], 0))
        for k in range(9): p.append(L(758.5, 768.5, *g(h - 1, h + .8), 464.5 + k * 6, 468 + k * 6, C2, .3))
        for q in ((773, 778.5, 467, 469, 'wht'), (773.5, 778.5, 485, 488, 'ylw'), (773, 779, 491.5, 492.5, 'wht'), (812, 820, 470, 482, 'cart2')): p.append(L(q[0], q[1], *g(h, h + .9), q[2], q[3], M[q[4]], 0))
        p += [L(802.5, 806, *g(h - 1, h + .4), 498, 506, M['sky'], .1), line([(769, 480.5), (825, 477.7)], c + s * h, C2, .4)]
    return J('Mag', p)
def build_bolt():                                                  # bottle carrier: notched tower over the open pocket
    y0, y1 = 8.0, 33.0; t = slab('RecoilBolt', [(808, 453), (848, 452), (852, 486), (856, 490), (856, 502), (813, 502)], (y1 - y0) / 2, 1.4, M['dk'], 1.5, (y0 + y1) / 2); OL = M['olv']; D = M['dk']
    pcut(t, cr2([(826, 450), (825, 466), (819, 478), (819, 489), (826, 496)], 4) + cr2([(838, 496), (846, 489), (846, 478), (838, 466), (836, 450)], 4), 15, 40)
    p = [t, slab('bk', [(812, 456), (846, 455), (850, 498), (815, 499)], 2.2, .4, OL, 1, 13), bx(808, 870, y0, y1 + 2, 541, 552, D, .8), bx(812, 866, y0 + 1, y0 + 5, 526, 545, OL, .3), bx(856, 870, y0, y1, 526, 548, D, .8), bx(806, 814, y0, y1, 530, 548, D, .5), plt([(831, 500), (839, 499.5), (839, 501.5), (831, 502)], 1, y1, M['org'], .8), plt([(816, 466), (821, 465.8), (821, 470), (816, 470.3)], 1, y1, M['org'], .7)]
    c = V3(832, 490, 24.0); pr = [(-22, 0), (-22, 5.2), (-8, 5.6), (0, 4.2), (9, 2.0), (14, 1.8), (14, 2.6), (16, 2.6), (16, 0)]; bm = bmesh.new(); R = [[bm.verts.new((c.x + r * math.cos(a), c.y + r * math.sin(a), c.z + z)) for z, r in pr] for a in [k * math.pi / 10 for k in range(20)]]
    for k in range(20):
        for i in range(len(pr) - 1): bm.faces.new((R[k][i], R[k][i + 1], R[(k + 1) % 20][i + 1], R[(k + 1) % 20][i]))
    bmesh.ops.remove_doubles(bm, verts=bm.verts, dist=.01); p.append(mat(mk('bt', bm), M['grnb'])); bm = bmesh.new(); bmesh.ops.create_cone(bm, cap_ends=True, segments=14, radius1=2.9, radius2=2.9, depth=3.4); bm.transform(Matrix.Translation(c + Vector((0, 0, 16)))); p.append(mat(mk('cp', bm), M['pin']))
    return J('RecoilBolt', [o for o in p if o])

FONT = {'L': '100100100100111', 'I': '111010010010111', 'V': '101101101101010', 'E': '111100110100111', 'S': '111100111001111', 'X': '101101010101101', '3': '111001011001111', 'A': '010101111101101', 'R': '110101110101101', 'M': '101111111101101', 'O': '111101101101111', 'D': '110101101101110', 'P': '110101110100100', 'G': '111100101101111', '9': '111101111001111', '8': '111101111101111', '2': '111001111100111', '4': '101101111001001'}
def build_holo():                                                  # two projected read-outs, turned half toward the shooter
    em = []; W, H = 46.0, 30.0
    KA = 1.27
    for s, u, kind in ((1, 742, 'pad'), (-1, 938, 'stat')):
        ya = math.radians(40); inn = Vector((X(u), s * 33, ZL(464))); ex = Vector((math.cos(ya), s * math.sin(ya), 0)); o = inn
        if s > 0: o = inn + ex * W * KA; ex = -ex                  # near panel reads from its outer end, far one from the deck outward
        nn = Vector((-ex.y, ex.x, 0)); nn = nn if nn.x < 0 else -nn; T3 = lambda a, b, h, o=o, ex=ex, nn=nn: o + ex * a * KA + Vector((0, 0, -b)) + nn * h
        HG.append(hexa(T3, 0, W, 0, H, -.15, .15, M['lens'])); bar_ = lambda a0, a1, b0, b1, m=None: (GP if m is None else GP2).append(hexa(T3, a0, a1, b0, b1, .05, .45, m or M['vg']))
        for q in ((0, W, 0, .35), (0, W, H - .35, H), (0, .35, 0, H), (W - .35, W, 0, H)): bar_(*q)
        def txt(t, a, b, k, m=None):
            for ch in t:
                G = FONT[ch]
                for r in range(5):
                    for c in range(3):
                        if G[r * 3 + c] == '1': bar_(a + c * k, a + c * k + k * .86, b + r * k, b + r * k + k * .86, m)
                a += 4 * k
        if kind == 'pad':
            cx, cy_, w_, L_ = 11.5, 15, 3.0, 9.0; Q = [(-w_, -L_), (w_, -L_), (w_, -w_), (L_, -w_), (L_, w_), (w_, w_), (w_, L_), (-w_, L_), (-w_, w_), (-L_, w_), (-L_, -w_), (-w_, -w_)]
            for a, b in zip(Q, Q[1:] + Q[:1]): bar_(cx + min(a[0], b[0]) - .2, cx + max(a[0], b[0]) + .2, cy_ + min(a[1], b[1]) - .2, cy_ + max(a[1], b[1]) + .2)
            for a in (30.4, 33.4): bar_(a, a + 2, 4, 5.1)
            for r, (a, n_) in enumerate(((0, 7), (0, 7), (1, 5), (2, 3), (3, 1))): bar_(29.5 + a, 29.5 + a + n_, 5.1 + r * 1.1, 6.2 + r * 1.1)
            txt('LIVES', 24.5, 14, .95); txt('X3', 29.5, 21.5, 1.15)
        else:
            bar_(4, 20, 3, 5.4, M['tp']); bar_(20.4, W - 4, 3, 3.3); bar_(20.4, W - 4, 5.1, 5.4); bar_(W - 4.3, W - 4, 3, 5.4)
            for k, (a, b) in enumerate((('ARMOR', '98'), ('SPEED', '84'), ('LIVES', '3X'), ('DMG', '42'))): txt(a, 4, 8.5 + k * 5.2, .72, M['tp']); txt(b, 23, 8.5 + k * 5.2, .72); bar_(31, 31 + (11, 9, 5, 7)[k], 9.4 + k * 5.2, 10.8 + k * 5.2)
        q = (X(u), s * 33.0); em.append(mat(bevel(gbox('st', q[0] - 4, q[0] + 4, min(s * 26, s * 36), max(s * 26, s * 36), ZL(464) - H - 14, ZL(464) - H + .6), .6, 1), M['dk']))     # projector stalk under the inner corner
    return em

def build_all():
    materials(); brushed(M['stl'], 0.6); irid(M['blu'], ['#0e2148', '#19386c', '#2f3256', '#4c3b57'], '#0b1c42'); irid(M['mau'], ['#1b2653', '#3f3763', '#694a66', '#94707c'], '#171a44'); M['neb'] = neb_mat(); O = {}
    for n in M['lens'].node_tree.nodes:
        if n.type == 'BSDF_PRINCIPLED': n.inputs['Alpha'].default_value = 0.10
    em = build_holo()
    for n, f in (('Receiver', build_body), ('Upper', build_upper), ('Fore', build_fore), ('Frame', build_frame), ('Grip', build_grip), ('Mag', build_mag), ('RecoilBolt', build_bolt)): O[n] = f()
    O['Receiver'] = join('Receiver', [O['Receiver']] + em)
    tr = [blade([(1071, 577, 0), (1082, 571, 0), (1095, 581, 0), (1096, 598, 0), (1082, 616, 0), (1060, 629, 0)], [(1073, 579, 0), (1081, 587, 0), (1087, 599, 0), (1085, 609, 0), (1075, 618, 0), (1060, 630, 0)], M['blu'], s, 8.0, .1, 6, 22, 0) for s in (1, -1)]
    tr += [edge([(1072, 576, 1.5), (1083, 571, 1.5), (1095, 582, 1.5), (1095, 598, 1.5), (1081, 616, 1.5)], s, .5, M['cya']) for s in (1, -1)]; tr.append(slab('tn', [(1078, 560), (1096, 560), (1096, 584), (1084, 582)], 3.5, .8, M['nav'], 1)); O['Trigger'] = join('Trigger', tr)
    O['SunCore'] = join('SunCore', [xtube('SunCore', [(355, 14.9), (491, 14.9)], s * YT, VT, M['neb'], 22, *((62, 298) if s > 0 else (-118, 118))) for s in (1, -1)])
    O['GlassTubes'] = join('GlassTubes', [xtube('GlassTubes', [(356, TR), (490, TR)], s * YT, VT, M['lens'], 32) for s in (1, -1)]); O['HoloGlass'] = join('HoloGlass', HG)
    O['GlowVents'] = join('GlowVents', [g for g in GP if g]); O['Glow2Fx'] = join('Glow2Fx', [g for g in GP2 if g]); tri_report(O)
    return finish(O, 'Rifle', {n: 'Receiver' for n in O if n != 'Receiver'}, {'Trigger': P3(1086, 572), 'RecoilBolt': P3(832, 500), 'Mag': Vector((X(788), -17, ZL(524)))})
