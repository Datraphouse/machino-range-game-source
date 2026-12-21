# SPEEDSTER parts (exec'd by build_spd.py). Near-side ref; the suppressor's slight perspective tilt is levelled onto the bore.
# Caged coil suppressor: six leaf-ended struts with silver rims + vines round a glowing helix, blue collars, glass lantern with lightning, cone;
# front sight tower; brushed upper; silver lion crest (own design) over a lit panel; dial panel; blue bolt channel with charging slide; rails;
# octagonal holo sight; blue fore-grip with silver band; guard; moulded blue grip; windowed magazine; folding stock with light channels.
# Moving: Trigger, Magazine, RecoilBolt (charging slide).
exec(open(os.path.join(_d, 'sdr_parts.py'), encoding='utf8').read().split('\ndef build_muzzle')[0].replace("'BV = 372'", "'BV = 272'"))
_ptube.__defaults__ = (4, 'ln'); _conform1.__defaults__ = (12.0, 2.2, 2.0)
def brushed(m, lo=0.62):                                           # long horizontal brush grain multiplied into colour + roughness
    nt = m.node_tree; b = next(n for n in nt.nodes if n.type == 'BSDF_PRINCIPLED'); g = nt.nodes.new('ShaderNodeNewGeometry'); mp = nt.nodes.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value = (14, 900, 900)
    nz = nt.nodes.new('ShaderNodeTexNoise'); nz.inputs['Scale'].default_value = 1.0; nz.inputs['Detail'].default_value = 3.0; rp = nt.nodes.new('ShaderNodeMapRange'); rp.inputs['From Min'].default_value = 0.3; rp.inputs['From Max'].default_value = 0.7; rp.inputs['To Min'].default_value = lo; rp.inputs['To Max'].default_value = 1.3
    nt.links.new(g.outputs['Position'], mp.inputs['Vector']); nt.links.new(mp.outputs['Vector'], nz.inputs['Vector']); nt.links.new(nz.outputs[0], rp.inputs['Value'])
    i = b.inputs['Base Color']
    if i.is_linked:
        src = i.links[0].from_socket; v = nt.nodes.new('ShaderNodeVectorMath'); v.operation = 'SCALE'; nt.links.new(src, v.inputs[0]); nt.links.new(rp.outputs[0], v.inputs['Scale']); nt.links.new(v.outputs[0], i)
HU, HL = 23.0, 24.5                                                # upper / lower body half-widths

def gloft(name, GS, m, n=22, e=0.82, sub=4):                       # moulded skin through (front pt, back pt, half-width) oval sections
    F = lambda s: list(s[0]) + list(s[1]) + [s[2]]; ev = []
    for i in range(len(GS) - 1):
        a, b, c, d = F(GS[max(i - 1, 0)]), F(GS[i]), F(GS[i + 1]), F(GS[min(i + 2, len(GS) - 1)])
        for k in range(sub):
            t = k / sub; ev.append([0.5 * (2 * b[q] + (c[q] - a[q]) * t + (2 * a[q] - 5 * b[q] + 4 * c[q] - d[q]) * t * t + (3 * b[q] - a[q] - 3 * c[q] + d[q]) * t ** 3) for q in range(5)])
    ev.append(F(GS[-1])); bm = bmesh.new(); R = []
    for fu, fv, bu, bv, w in ev:
        rg = []
        for k in range(n):
            a = 2 * math.pi * k / n; c_, s_ = math.cos(a), math.sin(a); c1 = math.copysign(abs(c_) ** e, c_); s1 = math.copysign(abs(s_) ** e, s_)
            rg.append(bm.verts.new((X((fu + bu) / 2 + (bu - fu) / 2 * c1), w * (1 - 0.1 * max(0, -c1)) * s1, Z((fv + bv) / 2 + (bv - fv) / 2 * c1))))
        R.append(rg)
    for A, B in zip(R, R[1:]):
        for k in range(n): bm.faces.new((A[k], A[(k + 1) % n], B[(k + 1) % n], B[k]))
    bm.faces.new(R[0]); bm.faces.new(R[-1][::-1]); bmesh.ops.recalc_face_normals(bm, faces=bm.faces); g = mat(mk(name, bm), m)
    for f in g.data.polygons: f.use_smooth = len(f.vertices) == 4
    return g
def inset(P, d):                                                   # shrink a px outline by d so its trim line sits fully on the plate
    n = len(P); A = sum(P[i][0] * P[(i + 1) % n][1] - P[(i + 1) % n][0] * P[i][1] for i in range(n)); sg = 1 if A > 0 else -1; out = []
    for i in range(n):
        a, b, c = P[i - 1], P[i], P[(i + 1) % n]; l1 = math.hypot(b[0] - a[0], b[1] - a[1]); l2 = math.hypot(c[0] - b[0], c[1] - b[1])
        n1 = (-(b[1] - a[1]) / l1 * sg, (b[0] - a[0]) / l1 * sg); n2 = (-(c[1] - b[1]) / l2 * sg, (c[0] - b[0]) / l2 * sg); k = d / max(0.45, 1 + n1[0] * n2[0] + n1[1] * n2[1])
        out.append((b[0] + (n1[0] + n2[0]) * k, b[1] + (n1[1] + n2[1]) * k))
    return out
def cp3(u, a, r): return Vector((X(u), r * math.cos(a), Z(BV) + r * math.sin(a)))      # point on a cylinder round the bore
def strut(us, ha, a0, r0, r1, m, n=6):                             # curved cage bar: half-angle ha(u) about direction a0, between radii r0..r1
    bm = bmesh.new(); R = []
    for u in us:
        h = ha(u); o = [bm.verts.new(cp3(u, a0 - h + 2 * h * k / n, r1)) for k in range(n + 1)]; i = [bm.verts.new(cp3(u, a0 + h - 2 * h * k / n, r0)) for k in range(n + 1)]; R.append(o + i)
    q = len(R[0])
    for A, B in zip(R, R[1:]):
        for k in range(q): bm.faces.new((A[k], A[(k + 1) % q], B[(k + 1) % q], B[k]))
    bm.faces.new(R[0]); bm.faces.new(R[-1][::-1]); bmesh.ops.recalc_face_normals(bm, faces=bm.faces); return mat(mk('st', bm), m)
def wrapl(P, a0, r, m, rr): return mat(tube_path('wl', [cp3(u, a0 + a, r) for u, a in P], rr, m, 4 if rr > 0.6 else 3), m)
def bolt(u0, a0, u1, a1, r, n, seed, rr=0.6, amp=0.1):             # lightning arc hugging the cage, both ends seated in metal
    random.seed(seed); P = []
    for i in range(n + 1):
        t = i / n; e = math.sin(math.pi * t); P.append(cp3(u0 + (u1 - u0) * t + random.uniform(-5, 5) * e, a0 + (a1 - a0) * t + random.uniform(-amp, amp) * e, r - 1.2 + (2.6 + random.uniform(-1, 1.6)) * e))
    GP.append(mat(tube_path('bo', P, rr, M['tp'], 5), M['tp']))

def build_muzzle():
    R = 35.0
    p = [mat(bevel(lat('Muzzle', [(62, 8.0), (44, 9.0), (44, 20.0), (36, 22.0), (36, 29.0), (46, 35.5), (74, 36.6), (80, 35.6), (88, 35.6), (88, 8.0), (62, 8.0)], 48), 0.35, 1), M['gun2'])]
    us = [84 + 346 * i / 34 for i in range(35)]
    def ha(u):                                                     # leaf ends, slim waist
        t = (u - 84) / 346; e = min(t, 1 - t); full = math.pi / 6 - 0.035
        return full if e < 0.015 else 0.21 + (full - 0.21) * (0.5 + 0.5 * math.cos(math.pi * min(1, (e - 0.015) / 0.235))) ** 1.25
    for k in range(6):
        a0 = k * math.pi / 3; p.append(strut(us, ha, a0, R - 4.2, R, M['blu']))
        for s in (1, -1):
            p.append(wrapl([(u, s * (ha(u) - 0.02)) for u in us], a0, R - 0.1, M['slv'], 0.95))
            for e0, d in ((92, 1), (422, -1)):                     # vines growing out of each leaf end
                f = lambda P: [(e0 + d * a, s * b) for a, b in P]
                p.append(wrapl(f(cr2([(0, 0.0), (18, 0.18), (36, 0.30), (50, 0.22), (42, 0.10), (30, 0.14)], 3)), a0, R, M['slv'], 0.5))
                p.append(wrapl(f(cr2([(20, 0.06), (46, 0.02), (66, 0.14), (90, 0.10), (112, 0.02)], 3)), a0, R, M['slv'], 0.45))
                p.append(wrapl(f([(66, 0.14), (76, 0.19), (92, 0.15)]), a0, R, M['slv'], 0.35))
        p.append(wrapl(cr2([(206, 0.08), (232, -0.06), (254, 0.07), (280, -0.07), (304, 0.05)], 4), a0, R, M['slv'], 0.4))
    p.append(mat(lat('rod', [(80, 0), (80, 10.0), (440, 10.0), (440, 0)], 20), M['drk']))
    for a, b, r in ((86, 120, 28.0), (124, 150, 26.0), (156, 170, 25.0), (338, 350, 25.0), (356, 384, 27.0), (390, 432, 29.0)):
        p.append(mat(lat('hb', [(a, 0), (a, r - 2), (a + 4, r), (b - 4, r), (b, r - 2), (b, 0)], 24), M['gun2']))
    GP.append(mat(lat('cgl', [(168, 0), (168, 18.0), (340, 18.0), (340, 0)], 24), M['cy']))
    hx = lambda r: [cp3(176 + 154 * i / 126, i / 18 * 2 * math.pi, r) for i in range(127)]
    GP.append(mat(tube_path('coil', hx(22.5), 3.3, M['vg'], 7), M['vg'])); GP.append(mat(tube_path('cohi', hx(25.3), 0.9, M['tp'], 4), M['tp']))
    p.append(mat(bevel(lat('c1', [(424, 0), (424, 34.5), (430, 36.6), (440, 36.6), (440, 0)], 40), 0.3, 1), M['gun2']))
    p.append(mat(bevel(lat('c2', [(440, 0), (440, 35.0), (444, 36.2), (456, 34.6), (460, 32.0), (466, 32.0), (466, 0)], 40), 0.3, 1), M['blu']))
    GP.append(mat(lat('lan', [(464, 0), (464, 22.0), (528, 22.0), (528, 0)], 32), M['cy']))     # lantern: deep glow with bright bars + forks, caged by 8 rods
    random.seed(5)
    for k in range(8):
        a = k * math.pi / 4 + math.pi / 8; GP.append(mat(tube_path('lb', [cp3(472, a, 22), cp3(520, a, 22)], 3.0 if k % 2 else 2.2, M['vg'], 6), M['vg']))
        GP.append(mat(tube_path('lf', [cp3(466 + 60 * i / 6, a + random.uniform(-0.22, 0.22), 23.5) for i in range(7)], 0.6, M['tp'], 5), M['tp']))
        p.append(strut([462, 530], lambda u: 0.105, k * math.pi / 4, 26.5, 30.5, M['gun2'], 3))
    p.append(mat(bevel(lat('c3', [(524, 0), (524, 31.0), (528, 33.6), (540, 33.6), (544, 0)], 40), 0.3, 1), M['blu']))
    p.append(mat(bevel(lat('cone', [(540, 0), (540, 32.6), (548, 32.6), (556, 28.0), (572, 20.0), (592, 14.0), (632, 13.2), (632, 0)], 40), 0.3, 1), M['gun2']))
    for i, (u0, a0, u1, a1) in enumerate(((96, 1.0, 330, 1.5), (110, 2.0, 420, 1.75), (120, -0.75, 440, -0.2), (150, -2.1, 452, -2.8), (100, 4.2, 360, 4.7), (330, 0.45, 528, 0.05), (330, 2.6, 528, 3.1))): bolt(u0, a0, u1, a1, R, 18, 40 + i, 0.55)
    return J('Muzzle', p)

def lion(s):                                                       # own lion-in-profile crest: faceted head, swept mane, scroll tail
    y = s * (HU + 2.2); S = M['slv']; p = []
    head = [(776, 219), (780, 210), (790, 203), (799, 194), (812, 192), (826, 199), (834, 212), (834, 228), (825, 239), (812, 240), (806, 232), (797, 237), (789, 234), (793, 227), (782, 226)]
    p.append(PL(head, s, HU + 1.2, S, 3.0, 1.1)); p.append(PL([(792, 206), (803, 197), (816, 198), (824, 208), (812, 213), (800, 213)], s, HU + 4.0, S, 1.3, 0.6))      # brow
    p.append(PL([(777, 219), (782, 211), (794, 212), (798, 221), (786, 225)], s, HU + 4.0, S, 1.3, 0.6)); p.append(PL([(808, 222), (824, 214), (830, 226), (818, 236)], s, HU + 4.0, S, 1.1, 0.5))
    p.append(PL([(777, 217), (783, 213), (785, 218), (780, 221)], s, HU + 5.2, M['drk'], 0.6, 0.2)); p.append(line([(781, 224), (794, 225), (803, 229)], s * (HU + 5), M['drk'], 0.6))
    GP.append(PL([(797, 211), (806, 208), (808, 212), (801, 214)], s, HU + 5.2, M['tp'], 0.7, 0.2)); p.append(PL([(811, 199), (812, 189), (819, 184), (827, 187), (829, 197), (822, 203)], s, HU + 3.6, S, 1.8, 0.8)); p.append(PL([(815, 197), (816, 191), (821, 188), (825, 192), (824, 198)], s, HU + 5.4, M['gun2'], 0.7, 0.3)); p += [line([(788, 219 + k * 2.2), (795, 217.5 + k * 2.6)], s * (HU + 5.5), M['drk'], 0.3) for k in range(3)]; p.append(spk((796, 236), (794, 246), (802, 254), 2.0, S, y + s * 0.4, flat=0.65)); p.append(spk((804, 237), (806, 248), (814, 258), 2.0, S, y + s * 0.4, flat=0.65))
    for b, m_, t, r in (((806, 195), (816, 184), (834, 181), 2.0), ((824, 198), (836, 188), (850, 184), 2.2), ((830, 203), (848, 196), (862, 181), 2.3), ((834, 209), (860, 200), (886, 203), 2.7), ((835, 215), (862, 212), (874, 222), 2.5),
                        ((835, 221), (862, 224), (886, 238), 2.6), ((833, 228), (852, 238), (872, 251), 2.6), ((829, 234), (842, 250), (862, 262), 2.6), ((822, 238), (832, 256), (846, 268), 2.4), ((815, 240), (824, 252), (826, 266), 2.0)):
        p.append(spk(b, m_, t, r, S, y + s * 0.6, y + s * 1.6, y - s * 0.6, flat=0.65))
    for P, r in (([(838, 212), (866, 205), (890, 210), (914, 214), (934, 204), (952, 182)], 0.8), ([(868, 252), (886, 250), (902, 238), (918, 228), (936, 206)], 0.7), ([(846, 262), (866, 268), (884, 262), (898, 244)], 0.6),
                 ([(744, 184), (740, 206), (722, 218), (714, 232)], 0.8), ([(756, 186), (752, 208), (740, 226), (733, 246)], 0.7), ([(714, 250), (722, 262), (720, 280)], 0.7), ([(738, 252), (726, 266), (722, 282)], 0.6), ([(706, 262), (716, 268), (720, 280)], 0.5)):
        p.append(line(cr2(P, 5), y, S, r))
    for cu, cv, r in ((721, 237, 12), (893, 228, 10)):
        p.append(PL(circ(cu, cv, r, 24), s, HU + 1.2, S, 1.8, 0.6)); p.append(PL(circ(cu, cv, r * 0.62, 18), s, HU + 2.9, M['gun2'], 1.0, 0.4)); p.append(PL(circ(cu, cv, r * 0.28, 10), s, HU + 3.8, S, 0.6, 0.2))
    return p

PAN = [(706, 216), (716, 206), (740, 203), (742, 182), (958, 178), (942, 212), (868, 274), (830, 275), (820, 258), (806, 247), (750, 250), (732, 286), (708, 286)]
PAN2 = [(714, 219), (722, 211), (747, 209), (749, 188), (946, 184), (934, 209), (865, 267), (835, 268), (825, 252), (808, 240), (744, 243), (727, 279), (714, 279)]
def build_body():
    p = [OL('Receiver', [(738, 178, 300, HU, 9.0, 3.0), (940, 175, 300, HU, 9.0, 3.0), (1040, 172, 296, HU, 10.0, 3.0), (1110, 168, 292, HU, 10.0, 3.0), (1168, 174, 290, HU, 10.0, 3.0), (1188, 184, 288, HU - 1, 9.0, 3.0)], M['stl'], 0.7)]
    p.append(OL('ub', [(584, 230, 258, 15.0, 4.0, 4.0), (604, 224, 268, 19.0, 6.0, 5.0), (646, 222, 274, 20.0, 7.0, 6.0), (650, 178, 274, 20.0, 8.0, 6.0), (744, 177, 274, 20.0, 8.0, 6.0)], M['stl'], 0.7))
    ft = slab('fs', [(586, 182), (592, 176), (611, 176), (614, 164), (621, 157), (640, 157), (645, 170), (650, 226), (588, 226)], 10.0, 2.4, M['gun2'], 3); through(ft, circ(600, 197, 8, 16), ch=0.4, hw=20); p.append(ft)
    for s in (1, -1): p.append(slab('er', [(598, 176), (603, 162), (609, 158), (616, 160), (616, 178)], 2.0, 0.8, M['gun2'], 2, s * 7.4)); p.append(ring(600, 197, 9, s * 10.0, M['slv'], 0.7, 20))
    GP.append(mat(gbox('fg', X(614), X(606), -5.6, 5.6, Z(177), Z(163)), M['vg']))
    p.append(mat(bevel(gbox('rl', X(962), X(700), -8.5, 8.5, Z(180), Z(172)), 0.4, 1), M['gun2'])); p.append(slab('rmp', [(688, 176), (712, 169), (742, 168), (754, 174), (754, 181), (688, 181)], 9.0, 0.8, M['gun2'], 1))
    for k in range(5): u = 762 + k * 36; p.append(slab('rt', [(u, 174), (u + 5, 167), (u + 18, 166), (u + 26, 174)], 10.2, 1.2, M['gun2'], 1.5))
    p.append(slab('r2', [(1088, 162), (1098, 153), (1164, 153), (1171, 162), (1168, 170), (1094, 170)], 10.0, 2.0, M['gun2'], 2))
    for u in (1122, 1146): p.append(mat(bevel(gbox('rs', X(u + 13), X(u), -10.6, 10.6, Z(157.5), Z(152.4)), 0.2, 1), M['drk']))
    for s in (1, -1):
        y = s * HU
        p.append(PL(PAN, s, HU, M['blu'], 1.3, 0.4)); p.append(loopl(inset(PAN, 3.2), y, M['slv'], 0.95)); p.append(loopl(inset(PAN, 8.0), y, M['slv'], 0.4))
        GP.append(PL([(752, 194), (930, 190), (922, 206), (900, 214), (880, 226), (752, 234), (738, 232), (750, 212)], s, HU + 0.9, M['vg'], 0.8, 0.2)); GP.append(PL([(716, 226), (738, 214), (736, 226), (726, 246)], s, HU + 0.9, M['vg'], 0.7, 0.2))
        p += lion(s)
        ch = [(936, 226), (956, 203), (1030, 201), (1046, 214), (1122, 213), (1138, 227), (1156, 226), (1166, 203), (1186, 201), (1186, 250), (952, 262), (948, 252)]      # blue bolt channel
        p.append(PL(ch, s, HU, M['blu'], 2.0, 0.7)); p.append(line(inset(ch, 3.0)[:8], y, M['slv'], 0.7))
        p.append(PL(rrect(942, 214, 1002, 256, 7), s, HU + 1.7, M['slv'], 1.2, 0.3)); p.append(PL(rrect(945, 217, 1000, 253, 6), s, HU + 2.2, M['drk'], 1.0, 0.2)); p.append(PL(rrect(948, 226, 997, 245, 8), s, HU + 3.0, M['gun2'], 1.4, 0.6))
        p.append(PL(rrect(966, 222, 990, 247, 9), s, HU + 4.0, M['gun2'], 2.0, 0.9)); p += [line([(971 + k * 5, 225), (971 + k * 5, 244)], s * (HU + 6), M['drk'], 0.45) for k in range(4)]
        GP.append(PL([(953, 228), (962, 225), (964, 242), (955, 243)], s, HU + 4.1, M['vg'], 0.8, 0.3))
        for k in range(5): GP.append(line([(956 + k * 7, 215), (958 + k * 7, 221)], s * (HU + 3), M['vg'], 0.8)); GP.append(line([(960 + k * 7, 249), (955 + k * 7, 254)], s * (HU + 3), M['vg'], 0.8))
        p.append(PL(rrect(1034, 221, 1112, 241, 10), s, HU + 1.7, M['slv'], 1.2, 0.3)); p.append(PL(rrect(1036.5, 223.5, 1109.5, 238.5, 8), s, HU + 2.2, M['drk'], 1.0, 0.2)); yy = s * (HU + 3)
        GP.append(line([(1042, 231), (1090, 230)], yy, M['vg'], 0.55)); GP.append(loopl(rrect(1088, 226, 1101, 235, 4), yy, M['vg'], 0.5))
        for k in range(6): GP.append(line([(1050 + k * 6, 225), (1055 + k * 6, 230.5), (1049 + k * 6, 236)], yy, M['vg'], 0.35))
        # silver vines + rear escutcheon on the brushed cover
        for P, r in (([(990, 186), (1010, 181), (1030, 189), (1048, 187), (1058, 178), (1070, 186), (1066, 198), (1054, 206)], 0.7), ([(1060, 200), (1080, 196), (1098, 180), (1112, 174), (1126, 176), (1122, 186)], 0.8), ([(1092, 186), (1104, 194), (1098, 202), (1084, 208)], 0.5)): p.append(line(cr2(P, 5), y, M['slv'], r))
        p.append(PL([(1126, 178), (1146, 174), (1162, 182), (1174, 191), (1162, 198), (1152, 208), (1136, 206), (1126, 194)], s, HU - 0.4, M['slv'], 1.2, 0.5)); p.append(PL(circ(1145, 189, 13, 24), s, HU + 0.6, M['gun2'], 1.8, 0.7)); p += dscrews([(1145, 189)], s, HU + 2.2, 3.4, M['stl'], 1.0)
    return J('Receiver', snap2(p))

def build_frame():
    WEB = slab('web', [(606, 262), (742, 262), (742, 302), (606, 302)], 14.0, 2.0, M['drk'], 2)
    f = slab('Frame', [(700, 288), (740, 282), (935, 246), (1140, 250), (1142, 286), (1064, 296), (1000, 322), (976, 338), (860, 338), (738, 352), (704, 344)], HL, 4.5, M['stl'], 4); p = [f, WEB]
    p.append(slab('fb', [(602, 296), (622, 291), (736, 286), (736, 328), (704, 350), (664, 358), (642, 382), (628, 386), (604, 384)], 19.0, 4.0, M['gun2'], 5))
    p.append(slab('sl', [(582, 314), (590, 306), (606, 306), (608, 380), (594, 376), (590, 340)], 9.0, 2.0, M['gun2'], 3)); p.append(ring(589, 369, 14, 0.0, M['gun2'], 2.0, 20)); p.append(slab('slp', [(580, 344), (602, 342), (602, 362), (582, 362)], 6.0, 1.5, M['gun2'], 3))
    p.append(mat(bevel(lat('nk', [(596, 0), (596, 17.0), (612, 18.5), (640, 18.5), (640, 0)], 32), 0.3, 1), M['gun2']))
    g = slab('tg', [(826, 326), (1004, 326), (1000, 362), (972, 388), (944, 404), (884, 403), (856, 386), (842, 354)], 8.5, 3.0, M['gun2'], 9); hole = ell(909, 363, 45, 33, 30); through(g, hole, ch=1.0, hw=30); p.append(g); through(f, hole, ch=1.0, hw=40)
    for s in (1, -1):
        y = s * HL
        p.append(PL([(744, 256), (812, 251), (821, 262), (821, 305), (811, 314), (740, 319), (733, 308), (735, 276)], s, HL - 1.5, M['drk'], 3.4, 0.8))       # dial panel
        p.append(PL([(747, 259), (810, 254), (818, 264), (818, 303), (809, 311), (743, 315), (737, 306), (739, 277)], s, HL + 1.6, M['blu'], 2.4, 1.0)); p.append(PL([(766, 309), (796, 307), (798, 314), (762, 317)], s, HL + 3.6, M['drk'], 0.8, 0.2))
        yy = s * (HL + 4)
        for cu, a in ((760, 1.57), (797, -0.5)):
            p.append(PL(circ(cu, 286, 13, 24), s, HL + 3.8, M['slv'], 0.6, 0.2)); p.append(PL(circ(cu, 286, 12, 24), s, HL + 4.2, M['gun2'], 1.5, 0.6)); GP.append(line([(cu - 7 * math.cos(a), 286 - 7 * math.sin(a)), (cu + 7 * math.cos(a), 286 + 7 * math.sin(a))], s * (HL + 5.6), M['vg'], 1.0))
        for t, u, v, z in (('L', 762, 266, 12), ('R', 795, 264, 12), ('VOLT', 778, 303, 8)): GP.append(text_plate(t, u, v, z, s, HL + 4.0, M['vg'], 0.3))
        GP.append(loopl(rrect(774, 261, 783, 269, 1), yy, M['vg'], 0.45)); GP.append(line([(778.5, 261), (778.5, 269)], yy, M['vg'], 0.35))
        p.append(PL(rrect(930, 270, 992, 302, 2), s, HL - 0.2, M['gun2'], 0.9, 0.3)); p.append(loopl(rrect(930, 270, 992, 302, 2), y, M['slv'], 0.3)); p.append(line([(738, 290), (738, 350)], y, M['drk'], 0.4))
        p.append(PL(rrect(1110, 252, 1136, 278, 3), s, HL - 0.6, M['drk'], 1.0, 0.3)); p.append(PL([(1118, 255), (1162, 253), (1162, 270), (1118, 271)], s, HL - 0.2, M['gun2'], 2.0, 0.7)); p.append(slab('rb', [(1036, 286), (1076, 283), (1078, 292), (1034, 295)], 1.6, 0.6, M['slv'], 2, s * (HL - 0.6)))
        p.append(PL([(1006, 312), (1026, 284), (1034, 286), (1036, 294), (1018, 318), (1008, 319)], s, HL, M['blu'], 3.0, 1.0)); GP.append(PL([(1012, 312), (1025, 295), (1029, 297), (1017, 314)], s, HL + 2.9, M['vg'], 0.8, 0.2)); GP.append(line([(1008, 296), (1014, 290), (1022, 284), (1025, 279)], y, M['vg'], 0.45))
        for P, r in (([(608, 342), (632, 340), (634, 326), (648, 320), (658, 300), (676, 296)], 0.6), ([(630, 378), (646, 350), (652, 326), (662, 310), (680, 298)], 0.6), ([(638, 316), (650, 304), (664, 298), (672, 300)], 0.5), ([(624, 332), (640, 318), (654, 296)], 0.4)): p.append(line(cr2(P, 5), s * 19.0, M['slv'], r))
        p.append(PL(circ(694, 299, 9, 20), s, 19.0, M['slv'], 1.0, 0.4)); p += dscrews([(694, 299)], s, 20.0, 2.8, M['gun2'], 1.0); p.append(line([(703, 296), (734, 293)], s * 19.0, M['slv'], 0.5))
        p.append(PL(circ(988, 379, 22, 26), s, 8.0, M['gun2'], 9.0, 2.0)); p.append(PL(circ(987, 380, 11, 18), s, 16.6, M['blu'], 2.0, 0.8)); p += [line([(981 + 4 * k, 373), (981 + 4 * k, 387)], s * 18.6, M['drk'], 0.4) for k in range(4)]
    return J('Frame', snap2(p))

def build_grip():
    p = [gloft('Grip', [((1012, 300), (1100, 294), 15.0), ((996, 326), (1086, 318), 16.5), ((982, 348), (1077, 350), 17.5), ((974, 388), (1080, 392), 18.0), ((972, 428), (1084, 430), 18.0), ((969, 462), (1084, 462), 18.0), ((961, 494), (1083, 488), 18.0)], M['bll'])]
    p.append(slab('fl', [(957, 490), (1086, 482), (1088, 494), (1064, 505), (974, 513), (958, 503)], 19.5, 3.0, M['gun2'], 3))
    for s in (1, -1):
        for P in ([(1026, 398), (1064, 396), (1072, 410), (1072, 436)], [(1020, 400), (1018, 440), (1016, 480)]): p.append(line(cr2(P, 5), s * 18.0, M['blp'], 0.7))
        for v in (414, 428, 450, 464): p.append(line(cr2([(1014, v + 3), (1022, v - 2), (1034, v)], 4), s * 18.0, M['bll'], 1.7))
        p.append(line(cr2([(992, 334), (1020, 346), (1050, 352), (1066, 372)], 6), s * 17.0, M['blp'], 0.6)); p.append(PL(circ(1065, 449, 8, 18), s, 14.0, M['gun2'], 3.2, 0.7)); p += dscrews([(1065, 449)], s, 17.0, 2.4, M['stl'], 0.9)
    return J('Grip', snap2(p))

def build_mag():
    p = [slab('Magazine', [(981, 488), (1070, 484), (1067, 654), (978, 660)], 12.5, 3.0, M['gun2'], 3), slab('mf', [(976, 656), (1064, 649), (1064, 662), (1034, 668), (1014, 678), (1000, 690), (986, 690), (976, 682)], 14.0, 2.4, M['blu'], 3)]
    for s in (1, -1):
        p.append(PL([(1004, 512), (1040, 510), (1040, 632), (1030, 646), (1014, 646), (1004, 634)], s, 12.5, M['stl'], 0.9, 0.4)); p.append(PL(rrect(1046, 512, 1064, 632, 6), s, 12.5, M['drk'], 0.7, 0.2)); p.append(line([(1043, 508), (1042, 652)], s * 12.5, M['drk'], 0.5))
        for k in range(4): v = 527 + k * 25.5; p.append(PL(rrect(1017, v - 11, 1036, v + 11, 6), s, 13.2, M['drk'], 0.6, 0.2)); GP.append(PL(rrect(1019, v - 9, 1034, v + 9, 5), s, 13.8, M['vg'], 1.2, 0.5))
        p.append(PL([(1020, 620), (1034, 620), (1038, 644), (1016, 644)], s, 13.2, M['gun2'], 1.0, 0.4)); GP.append(line([(1020, 619), (1034, 618)], s * 14.0, M['vg'], 0.7))
        GP.append(line([(1055, 516), (1050, 526), (1059, 538), (1055, 550), (1050, 556), (1056, 568), (1052, 580), (1058, 592), (1053, 604), (1056, 622)], s * 13.2, M['vg'], 0.9)); GP.append(line([(1061, 514), (1061, 606)], s * 13.2, M['vg'], 0.35))
        p.append(PL([(984, 676), (1002, 672), (996, 682), (986, 683)], s, 14.0, M['drk'], 0.7, 0.2))
    return J('Magazine', snap2(p))

def build_fore():
    p = [slab('Fore', [(670, 350), (804, 342), (804, 352), (786, 366), (702, 379), (671, 375)], 17.0, 3.5, M['bll'], 4), slab('rs', [(690, 342), (804, 336), (804, 346), (690, 352)], 14.0, 2.0, M['drk'], 2)]
    p.append(slab('fg', [(686, 372), (786, 358), (806, 380), (826, 420), (840, 458), (853, 490), (850, 500), (776, 544), (760, 543), (753, 526), (751, 506), (734, 460), (712, 412)], 15.5, 6.5, M['bll'], 8))
    for s in (1, -1):
        p.append(PL([(691, 393), (702, 388), (778, 385), (788, 394), (812, 432), (828, 464), (826, 480), (812, 488), (768, 513), (753, 513), (750, 502), (818, 466), (800, 436), (776, 400), (768, 396), (700, 399)], s, 15.5, M['slv'], 1.5, 0.5))
        p.append(PL([(701, 401), (766, 398), (775, 403), (798, 438), (812, 466), (806, 474), (756, 500), (748, 494), (732, 456), (714, 418)], s, 15.5, M['blp'], 1.1, 0.5)); p += dscrews([(812, 469)], s, 16.4, 3.4, M['gun2'], 1.6)
        p.append(line([(756, 528), (800, 505), (850, 482)], s * 15.5, M['slv'], 0.6)); p.append(line(cr2([(794, 400), (812, 420), (816, 436)], 5), s * 15.5, M['blp'], 1.0))
    p.append(slab('ft', [(757, 532), (852, 484), (854, 494), (776, 546), (760, 545)], 14.0, 2.0, M['slv'], 3))
    return J('Fore', snap2(p))

def build_stock():
    p = [OL('Stock', [(1180, 180, 240, 20.0, 9.0, 3.0), (1204, 188, 241, 19.5, 9.0, 3.0), (1230, 195, 240, 19.0, 9.0, 3.0), (1270, 197, 238, 18.5, 9.0, 3.0), (1306, 197, 236, 18.0, 9.0, 3.0), (1322, 204, 234, 17.0, 8.0, 3.0), (1327, 216, 230, 14.0, 5.0, 3.0)], M['stl'], 0.7)]
    p.append(slab('bb', [(1180, 237), (1294, 237), (1294, 264), (1180, 264)], 16.5, 2.2, M['blu'], 1))
    for s in (1, -1): p.append(PL([(1192, 241), (1288, 241), (1288, 260), (1192, 260)], s, 16.5, M['blu'], 1.1, 0.5))
    p.append(slab('un', [(1060, 286), (1140, 276), (1150, 262), (1188, 262), (1220, 272), (1220, 306), (1194, 313), (1158, 307), (1146, 290), (1062, 296)], 17.0, 2.0, M['gun2'], 3))
    p.append(slab('pl', [(1216, 272), (1224, 265), (1312, 260), (1318, 276), (1314, 298), (1296, 301), (1220, 308)], 19.0, 2.6, M['gun2'], 2))
    p.append(slab('hg', [(1308, 240), (1313, 228), (1322, 224), (1332, 230), (1340, 262), (1346, 290), (1342, 304), (1312, 304), (1306, 262)], 15.5, 3.4, M['gun2'], 4))
    bt = slab('bt', [(1238, 302), (1344, 296), (1343, 322), (1333, 386), (1328, 392), (1292, 388), (1286, 382), (1286, 358), (1272, 334), (1256, 316)], 14.5, 3.0, M['gun2'], 3); through(bt, [(1286, 306), (1308, 304), (1308, 330)], ch=0.5, hw=30); p.append(bt)
    p.append(slab('pad', [(1330, 306), (1349, 300), (1347, 324), (1337, 390), (1324, 392)], 16.5, 2.0, M['drk'], 3))
    for s in (1, -1):
        GP.append(line(cr2([(1184, 200), (1190, 218), (1203, 232), (1228, 232), (1270, 229), (1296, 226), (1302, 218)], 5), s * 19.5, M['vg'], 1.1)); p.append(line(cr2([(1183, 208), (1188, 226), (1200, 237), (1228, 237), (1296, 232)], 5), s * 19.5, M['slv'], 0.4)); p.append(line([(1186, 184), (1182, 198), (1182, 238)], s * 19.5, M['drk'], 0.5))
        y = s * 19.0; p.append(PL(rrect(1250, 273, 1314, 291, 9), s, 19.0, M['drk'], 0.8, 0.3)); p.append(loopl(rrect(1250, 273, 1314, 291, 9), y, M['slv'], 0.35))
        GP.append(line([(1254, 283), (1262, 283), (1266, 279), (1278, 282), (1284, 278), (1308, 277)], y, M['vg'], 0.6)); GP.append(line([(1266, 287), (1280, 286), (1288, 283), (1300, 282)], y, M['vg'], 0.45)); GP.append(loopl(circ(1306, 279, 4, 10), y, M['vg'], 0.45)); GP.append(loopl(circ(1258, 284, 3.5, 10), y, M['vg'], 0.45))
        GP.append(line([(1222, 270), (1222, 304), (1296, 296), (1310, 280)], y, M['vg'], 0.55)); GP.append(line([(1262, 267), (1312, 264)], y, M['vg'], 0.55)); GP.append(line([(1316, 272), (1334, 254)], s * 17.0, M['vg'], 0.8)); p.append(line([(1306, 296), (1318, 276), (1338, 262)], y, M['slv'], 0.4))
        p += dscrews([(1234, 288)], s, 19.0, 3.0, M['stl'], 1.2); p += dscrews([(1327, 242), (1336, 289)], s, 15.5, 3.4, M['stl'], 1.3); p += dscrews([(1301, 249)], s, 16.0, 3.0, M['stl'], 1.2)
        for u in (1240, 1268): p.append(PL([(u - 5, 263), (u + 5, 263), (u + 4, 270), (u - 4, 270)], s, 18.6, M['drk'], 0.9, 0.2))
        GP.append(line([(1264, 309), (1290, 328), (1306, 354)], s * 14.5, M['vg'], 1.0)); GP.append(line([(1304, 332), (1298, 340)], s * 14.5, M['vg'], 0.6)); GP.append(line([(1337, 312), (1332, 314), (1326, 376)], s * 16.5, M['vg'], 0.8)); GP.append(line([(1338, 320), (1330, 384)], s * 16.5, M['vg'], 0.4))
    return J('Stock', snap2(p))

def build_optic():                                                 # octagonal holo frame square to the bore, engraved wedge mount, side roundels
    p = [slab('Optic', [(931, 160), (964, 142), (1001, 141), (1001, 178), (958, 178), (956, 168), (932, 170)], 12.5, 2.0, M['gun2'], 2)]
    fr = plathe('of', [(X(968), 11.0), (X(968), 13.4), (X(972), 14.2), (X(988), 14.2), (X(992), 13.4), (X(992), 11.0), (X(968), 11.0)], 8, Z(113)); p.append(mat(bevel(fr, 0.3, 1), M['gun2']))
    p.append(slab('ofb', [(966, 137), (994, 137), (998, 146), (964, 146)], 9.0, 1.6, M['gun2'], 2))
    for s in (1, -1):
        p.append(slab('oa', [(984, 92), (996, 86), (1006, 90), (1015, 104), (1013, 120), (1002, 138), (986, 138)], 1.9, 0.8, M['gun2'], 3, s * 13.2)); p.append(PL(circ(1003, 107, 10, 20), s, 15.0, M['slv'], 1.2, 0.5)); GP.append(PL(circ(1003, 107, 7, 16), s, 16.1, M['vg'], 0.6, 0.2)); p.append(line([(998, 110), (1003, 103), (1008, 108)], s * 16.8, M['gun2'], 0.4))
        for P in ([(970, 170), (966, 160), (976, 154), (984, 162), (976, 168)], [(984, 150), (994, 146), (998, 156), (990, 162), (984, 156)], [(980, 174), (990, 168), (997, 172)]): p.append(line(cr2(P, 4), s * 12.5, M['slv'], 0.5))
        for k in range(3): p.append(line([(993 + k * 1.5, 120 + k * 5), (1006 - k * 2, 120 + k * 5)], s * 15.0, M['slv'], 0.3))
    for k in range(3): GP.append(mat(tube_path('wg', [Vector((X(938 + k * 9), -9, Z(156.6 - k * 4.9))), Vector((X(938 + k * 9), 9, Z(156.6 - k * 4.9)))], 0.4, M['vg'], 5), M['vg']))
    for y in (-8, 0, 8): GP.append(mat(tube_path('wh', [Vector((X(936), y, Z(157.6))), Vector((X(960), y, Z(144.5)))], 0.4, M['vg'], 5), M['vg']))
    p.append(mat(bevel(cyl('kn', (X(1021), 0.0), 6.6, Z(170), Z(138), 'Z', 24), 0.5, 1), M['gun2'])); p.append(mat(bevel(gbox('kb', X(1014), X(998), -5, 5, Z(160), Z(146)), 0.4, 1), M['gun2']))
    for k in range(10): a = k * math.pi / 5; p.append(mat(bevel(gbox('kr', X(1021) + 6.9 * math.cos(a) - 0.9, X(1021) + 6.9 * math.cos(a) + 0.9, 6.9 * math.sin(a) - 0.9, 6.9 * math.sin(a) + 0.9, Z(166), Z(141)), 0.3, 1), M['stl']))
    return J('Optic', snap2(p))

def build_bolt():                                                  # charging slide on both sides of the blue channel
    p = []
    for s in (1, -1):
        p.append(slab('RecoilBolt', [(1003, 215), (1026, 214), (1036, 223), (1036, 242), (1026, 250), (1003, 252)], 2.8, 1.1, M['gun2'], 2, s * (HU + 4.0))); y = s * (HU + 7)
        for k in range(4): p.append(line([(1007 + k * 3, 246 - k * 2), (1014 + k * 4, 232 - k), (1012 + k * 5, 219)], y, M['slv'], 0.4))
        p.append(line([(1008, 247), (1020, 236), (1033, 230)], y, M['slv'], 0.55)); p.append(loopl([(1005, 218), (1025, 217), (1033, 225), (1033, 240), (1025, 248), (1005, 249)], y, M['slv'], 0.3))
    return J('RecoilBolt', snap2(p))

def build_all():
    materials(); brushed(M['stl']); brushed(M['gun2'], 0.75); O = {}
    for n, f in (('Receiver', build_body), ('Muzzle', build_muzzle), ('Frame', build_frame), ('Grip', build_grip), ('Magazine', build_mag), ('Fore', build_fore), ('Stock', build_stock), ('Optic', build_optic), ('RecoilBolt', build_bolt)): O[n] = f()
    O['Trigger'] = slab('Trigger', [(926, 326), (950, 326), (955, 342), (950, 364), (940, 386), (929, 388), (926, 382), (936, 364), (936, 346)], 4.0, 1.2, M['blu'], 3)
    conform_glow(O)
    O['OpticLens'] = mat(plathe('OpticLens', [(X(981), 0), (X(981), 11.3), (X(979), 11.3), (X(979), 0)], 8, Z(113)), M['lens'])
    O['GlowVents'] = join('GlowVents', [g for g in GP if g])
    for n, r in (('GlowVents', 0.62), ('Muzzle', 0.78)):           # thin the round tubes only
        md = O[n].modifiers.new('dc', 'DECIMATE'); md.ratio = r; bpy.context.view_layer.objects.active = O[n]; bpy.ops.object.modifier_apply(modifier='dc')
    tri_report(O)
    return finish(O, 'Rifle', {n: 'Receiver' for n in O if n != 'Receiver'}, {'Trigger': P3(940, 330), 'RecoilBolt': P3(1018, 232), 'Magazine': P3(1025, 490)})
