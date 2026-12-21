# PLUNDERER'S TREASURE v2 parts (exec'd by build_plt.py). Traced on refs/myth/plt_ref.jpg (near-side photo, grids plt_g1..g4), front faces
# removed, widths from the visible front faces. Moving: Trigger, Mag, SpinHelm (both ship's wheels, axis across the gun), RecoilBolt.
_sf = open(os.path.join(_d, 'srk_parts.py'), encoding='utf8').read()
exec(_sf.split('\ndef build_barrel')[0])
import random
HX, HY = 556, 352
def bx(a, b, c, d, hw, w, m, y=0): return bp([(a, b), (c, b), (c, d), (a, d)], hw, w, m, y)
def area(Q, s, y, m, R, w=.8, seed=1, skip=(), h=.5, turns=1.25, n=13):     # acanthus fill: greedy circle packing, every disc a tapered volute touching its neighbours
    rnd = random.Random(seed); us = [p[0] for p in Q]; vs = [p[1] for p in Q]; E = list(zip(Q, list(Q[1:]) + [Q[0]])); C = []; o = []
    def edge(u, v):
        b = 1e9
        for (a, c), (d, e) in E:
            L = (d - a) ** 2 + (e - c) ** 2; t = max(0, min(1, ((u - a) * (d - a) + (v - c) * (e - c)) / L)) if L else 0; b = min(b, math.hypot(u - a - t * (d - a), v - c - t * (e - c)))
        return b
    st = max(1.6, R * .2); G_ = [(a, b) for a in np_(min(us), max(us), st) for b in np_(min(vs), max(vs), st) if inpoly(Q, a, b)]; D_ = {p: min([edge(*p) - .8] + [math.hypot(p[0] - a, p[1] - b) - q for a, b, q in skip]) for p in G_}
    while D_ and len(C) < 90:
        p = max(D_, key=lambda k: (min(D_[k], R * (1.0 if len(C) % 3 else 1.2)), rnd.random())); q = min(D_[p], R * rnd.uniform(.85, 1.15))
        if q < R * .44: break
        C.append((p[0], p[1], q)); D_ = {k: min(d, math.hypot(k[0] - p[0], k[1] - p[1]) - q) for k, d in D_.items()}; D_ = {k: d for k, d in D_.items() if d > R * .2}
    for k, (u, v, q) in enumerate(C):
        z = min(1.0, max(.45, q / R)); d = 1 if k % 2 else -1; a0 = rnd.uniform(0, 6.28); big = q > R * .55
        o.append(ribbon(volute(u, v, q * .93, a0, d, 1.75 if R > 8.4 else 1.4, 19 if R > 8.4 else 11), max(.5, w * 2.1 * z), s, y, m, h * 1.5 * z, .4))
        if big:
            o.append(plt(circ2(u, v, q * .17, 6), s, y + .05, m, h * 1.5))
            for j in range(2 if R > 8.4 else 0):                              # leaf lobes fanning between the turns
                a = a0 + d * (1.2 + j * 1.35); o.append(ribbon([(u + q * g * math.cos(a + d * t), v + q * g * math.sin(a + d * t)) for g, t in ((.40, -.1), (.60, .2), (.72, .62))], w * 1.1 * z, s, y, m, h * z, .3))
    for k, (u, v, q) in enumerate(C):                                      # vines tie every scroll to its nearest neighbours
        for a, b, g in sorted((c for c in C if c[:2] != (u, v)), key=lambda c: math.hypot(c[0] - u, c[1] - v) - c[2])[:2]:
            L = math.hypot(a - u, b - v)
            if (a, b) < (u, v) or L > (q + g) * 1.35: continue
            nx, ny = (v - b) / L, (a - u) / L; e = min(q, g) * .6 * (1 if k % 2 else -1); P_ = [(u + (a - u) * t + nx * e * math.sin(6.283 * t), v + (b - v) * t + ny * e * math.sin(6.283 * t)) for t in (.2, .3, .4, .5, .6, .7, .8)]
            if all(inpoly(Q, *z) for z in P_): o.append(ribbon(P_, w * 1.3, s, y, m, h * 1.1, .6))
    return [x for x in o if x]
def band(Q, a, b):                                                         # slice a side outline between two heights (so plates can follow a curved grip)
    for lim, sg in ((a, 1), (b, -1)):
        R_ = []
        for p, q in zip(Q, list(Q[1:]) + [Q[0]]):
            i, j = sg * (p[1] - lim) >= 0, sg * (q[1] - lim) >= 0
            if i: R_.append(p)
            if i != j: t = (lim - p[1]) / (q[1] - p[1]); R_.append((p[0] + (q[0] - p[0]) * t, lim))
        Q = R_
        if len(Q) < 3: return []
    return Q
def np_(a, b, st): return [a + st * k for k in range(int((b - a) / st) + 1)]
def panel(Q, s, y, bg, m, R, w=.8, seed=1, skip=(), rim=1.2, t=.35, edge=None):
    return [plt(Q, s, y, bg, t), ribbon(cl(Q), rim, s, y + t, edge or m, .6)] + area(Q, s, y + t, m, R, w, seed, skip)
def beads(path, s, y, m, gap=5, r=1.3):                                     # pearl row on a rim
    o = []; acc = gap; q = dens(path, 2)
    for a, b in zip(q, q[1:]):
        acc += math.hypot(b[0] - a[0], b[1] - a[1])
        if acc >= gap: acc = 0; o.append(plt(circ2(b[0], b[1], r / MMPX, 6), s, y, m, .45))
    return o
def inset(Q, d):
    c = (sum(p[0] for p in Q) / len(Q), sum(p[1] for p in Q) / len(Q)); return [(u - math.copysign(min(d, abs(u - c[0])), u - c[0]), v - math.copysign(min(d, abs(v - c[1])), v - c[1])) for u, v in Q]
def bolt(u, v, r, s, y, m, m2=None): return [yc(u, v, r, s, y - 1.5, y + 1.2, m, 24), yc(u, v, r * .66, s, y - 1.5, y + 1.6, m2 or M['blk'], 20), yc(u, v, r * .48, s, y - 1.5, y + 2.2, m, 18)]
def pipe(P_, s, r, m=None):
    Q_ = rs([(u, v, y) for u, v, y in P_], max(8, 3 * len(P_))); Q_ = [Vector((q.x, q.y * s, q.z)) for q in Q_]
    return join('pp', [mat(tube_path('pp', Q_, r, m or M['cgl'], 9), m or M['cgl']), mat(tube_path('pf', [q + Vector((0, s * r * .72, r * .25)) for q in Q_[1:-1]], r * .42, M['hot'], 5), M['hot'])])

HS = [(13, 209), (19, 214), (25, 250), (27, 300), (27, 420), (24, 452), (18, 480)]        # handguard half section
def build_muzzle():
    SI, N2, N3, B, G = M['sil'], M['gy2'], M['gy3'], M['blk'], M['gld']; p = []; V = 347
    p += [xtube('m1', [(16, 11.6), (14, 13.6), (18, 16.2), (31, 16.2), (32, 15.4), (35, 15.4), (36, 16.2), (50, 16.2), (54, 14.4), (54, 10.8), (16, 11.6)], 0, V, N3, 48), xtube('mb', [(26, 0), (26, 11.8), (30, 11.8), (30, 0)], 0, V, B, 30), xtube('mr', [(31.5, 15.2), (31.5, 15.9), (35.5, 15.9), (35.5, 15.2), (31.5, 15.2)], 0, V, G, 40)]
    p += [xtube('m2', [(50, 0), (50, 13), (62, 12.2), (128, 8.4), (128, 0)], 0, V, N2, 36)]
    for k in range(10):                                                     # fluted steel fingers with hot slits between
        a = 2 * math.pi * k / 10; c, d = math.cos(a), math.sin(a); p.append(wire([(52, V + 13.4 / MMPX * d, 13.4 * c), (92, V + 11.6 / MMPX * d, 11.6 * c), (128, V + 9.8 / MMPX * d, 9.8 * c)], 1, 1.5, SI, 6)); e = a + .314; c, d = math.cos(e), math.sin(e); p.append(wire([(66, V + 12.3 / MMPX * d, 12.3 * c), (124, V + 8.9 / MMPX * d, 8.9 * c)], 1, .7, M['hot'], 5))
    for k, (a, r) in enumerate(((78, 14.6), (92, 15.0), (106, 15.3), (120, 15.6), (138, 16.0))): p += [xtube('mg', [(a, r - 3.4), (a, r - .6), (a + 2, r), (a + 10, r), (a + 12, r - .6), (a + 12, r - 4.2), (a, r - 3.4)], 0, V, G, 44)]
    for a in (90, 104, 118, 132): p.append(xtube('mh', [(a, 8), (a, 12.6), (a + 3, 12.6), (a + 3, 8)], 0, V, M['hot'], 28))
    p += [xtube('mc', [(150, 0), (150, 15.4), (166, 15.4), (166, 17), (176, 17), (178, 15.8), (196, 15.8), (196, 0)], 0, V, G, 44), xtube('mk', [(140, 0), (140, 12), (152, 12), (152, 0)], 0, V, M['hot'], 28), xtube('mt', [(186, 0), (186, 10), (470, 10), (470, 0)], 0, V, N2, 24)]
    return J('Muzzle', [q for q in p if q])

W1 = [(242, 296), (249, 285), (318, 284), (352, 307), (346, 313), (262, 313)]; W2 = [(236, 399), (242, 380), (384, 371), (389, 376), (389, 416), (384, 421), (282, 424)]
def build_hand():
    N, N2, N3, B, G, GD, SI, EB = M['stl'], M['gy2'], M['gy3'], M['blk'], M['gld'], M['gdk'], M['sil'], M['ebk']; p = []
    OUT = [(68, 230), (78, 222), (130, 212), (152, 210), (338, 210), (358, 220), (364, 254), (378, 278), (428, 322), (448, 334), (457, 350), (457, 394), (454, 398), (454, 448), (442, 460), (240, 476), (190, 478), (182, 470), (182, 396), (184, 342), (150, 301), (84, 299), (70, 290)]
    h = clip_(xpr(HS, 60, 462, N, 0), OUT, 1.4, N); pcut(h, W1); pcut(h, W2)
    cut(h, gbox('bb', X(236), X(176), -17.5, 17.5, Z(392), Z(306)))
    SP = [(196, 322), (404, 318), (404, 374), (196, 380)]; DK = [(90, 238), (144, 232), (188, 276), (332, 278), (386, 316), (196, 320), (152, 300), (92, 297)]
    for s in (1, -1): sidecut(h, inset(DK, 2), 24.6, s)
    p.append(h); p += [bx(70, 246, 84, 290, 15, 1.2, G), bx(66, 226, 82, 250, 12, 1.4, N2), bx(64, 230, 70, 246, 7, .6, G)]
    # gold top cover with its scrolled skirt
    p.append(bp([(150, 213), (166, 206), (332, 206), (342, 214), (344, 226), (330, 248), (184, 250), (168, 236)], 19.5, 5.0, G, 0)); p.append(bx(212, 202, 222, 208, 6, .8, B)); p.append(bx(298, 202, 318, 208, 8, 1, GD))
    for s in (1, -1):
        p += panel([(170, 229), (334, 227), (327, 245), (186, 247)], s, 22.6, GD, G, 8, .75, 3, rim=1.0); p.append(bp([(166, 227), (338, 225), (329, 249), (184, 251)], 3.6, .8, G, s * 19.6))
        # steel scroll ribbon running down to the hinge
        Q = [(192, 258), (352, 254), (362, 266), (372, 282), (414, 318), (368, 318), (362, 306), (334, 272), (198, 272)]; p.append(plt(Q, s, 26.9, EB, .5)); p.append(ribbon(cl(Q), 1.0, s, 27.3, SI, .5)); p += area(Q, s, 27.3, SI, 8, .8, 5)
        # main bar: two portholes, glowing dashes
        p.append(bp(SP, 1.6, 1.2, N, s * 27.4)); 
        for c, v in ((234, 354), (324, 348)): p += [yc(c, v, 7.6, s, 26, 29.6, SI, 32), yc(c, v, 6.7, s, 26, 29.8, B, 30), plt(caps((c - 9, v), (c + 8, v), 7), s, 29.8, M['hot'], .5)]
        for a, v in ((262, 352), (285, 351), (348, 348), (371, 347)): p += [plt(caps((a, v), (a + 14, v - .4), 9), s, 28.9, B, .2), plt(caps((a + 1, v), (a + 13, v - .4), 5.4), s, 29.0, M['hot'], .5)]
        p += [grv([(198, 327), (400, 323)], s, 28.9, .35), gl([(196, 319), (400, 316)], s, 27.6, .5, SI)]
        # hinge knuckle
        K_ = [(404, 396), (404, 346), (410, 332), (424, 326), (440, 331), (452, 346), (455, 376), (462, 378), (462, 394)]; p.append(bp(K_, 3.2, 1.8, N3, s * 29.5)); p.append(ribbon(cl(inset(K_, 5)), .8, s, 32.6, SI, .4)); p += [yc(429, 357, 9.0, s, 28, 34.4, B, 32), yc(429, 357, 7.4, s, 28, 36.2, SI, 32), yc(429, 357, 5.4, s, 28, 36.6, N3, 28)] + area([(408, 380), (459, 382), (459, 392), (408, 392)], s, 32.6, SI, 5.5, .6, 8)
        # lower engraved cradle
        C_ = [(204, 410), (222, 409), (240, 416), (272, 434), (384, 428), (398, 404), (450, 402), (450, 446), (440, 456), (206, 472)]; p.append(bp(C_, 1.6, 1.2, N2, s * 27.0)); p.append(gl(cl(inset(C_, 2)), s, 28.5, .4, SI))
        p += area([(398, 406), (448, 406), (448, 452), (398, 452)], s, 28.5, SI, 11, 1.0, 11) + [yc(223, 434, 6.0, s, 26, 29.4, B, 26), yc(223, 434, 5.0, s, 26, 30.2, N3, 26), plt([(214, 431), (231, 437), (231, 439), (214, 433)], s, 30.0, B, .3), plt([(221, 464), (237, 463), (234, 477), (219, 477)], s, 28.5, B, .2)]
        for q in ([(246, 424), (270, 442), (300, 452), (344, 460)], [(246, 446), (300, 444), (330, 452)], [(252, 466), (262, 452), (292, 468)], [(360, 432), (386, 446), (420, 452)], [(344, 462), (376, 450), (402, 426)], [(300, 466), (340, 462), (392, 456)]): p.append(ribbon(cr2(q, 4), .8, s, 28.5, SI, .4, .5))
        # inner coil and heat shield seen through the lower window
        p += [bp([(236, 402), (280, 412), (386, 408), (386, 424), (282, 428)], 2, .5, M['cop'], s * 20)]
    p += [xtube('cr', [(250, 0), (250, 5), (388, 5), (388, 0)], 0, 412, M['cop'], 18)]
    for k in range(9): p.append(xtube('co', [(322 + 5.5 * k, 4), (322 + 5.5 * k, 7), (325.5 + 5.5 * k, 7), (325.5 + 5.5 * k, 4)], 0, 412, M['hot'], 18))
    for a in (286, 308): p.append(xtube('ch', [(a, 4), (a, 7.2), (a + 8, 7.2), (a + 8, 4)], 0, 412, M['hot'], 18))
    p.append(bp([(330, 374), (352, 374), (346, 404), (334, 404)], 14, 1.2, N3, 0)); p.append(bp([(250, 309), (350, 309), (356, 320), (240, 320)], 20, 1, M['cop'], 0))
    # ornate gold throat plate + carved scroll cap at the front bottom
    p += [bx(172, 352, 186, 476, 19, 1.4, GD), xtube('tr', [(168, 17), (168, 19.5), (174, 19.5), (174, 17), (168, 17)], 0, 347, G, 40)]
    for s in (1, -1): p.append(wire([(171, 356, 18.5), (171, 474, 18.5)], s, .9, G, 5))
    E_ = [(134, 428), (146, 415), (160, 420), (170, 444), (172, 470), (172, 500), (152, 518), (136, 506), (130, 482), (140, 470), (140, 446), (132, 444)]; p.append(bp(E_, 23, 2.6, N3, 0))
    for s in (1, -1): p += panel(inset(E_, 5), s, 23, EB, SI, 11, 1.0, 14, rim=.8)
    p.append(bp([(150, 486), (190, 480), (430, 470), (430, 484), (330, 494), (212, 503), (184, 520), (152, 518)], 21, 2.2, N, 0)); p.append(bp([(180, 468), (432, 462), (432, 474), (180, 482)], 17, 1.4, N2, 0))
    for s in (1, -1): p += area([(162, 490), (420, 474), (420, 483), (324, 492), (212, 500), (184, 514), (160, 512)], s, 21, SI, 6, .7, 17)
    return J('Handguard', [q for q in p if q])

def build_fore():
    N, N2, N3, B, G, SI, EB = M['stl'], M['gy2'], M['gy3'], M['blk'], M['gld'], M['sil'], M['ebk']; p = []
    OUT = [(188, 516), (212, 501), (426, 485), (428, 650), (398, 658), (378, 644), (340, 616), (290, 574), (240, 540)]
    f = clip_(xpr([(13, 480), (16.5, 486), (17.5, 520), (17.5, 600), (15, 662)], 180, 436, N, 0), OUT, 2.4, N); R_ = [[(236, 534), (256, 522), (266, 532), (248, 552)], [(268, 570), (296, 530), (312, 530), (318, 540), (296, 570), (282, 584)], [(294, 592), (322, 548), (334, 548), (338, 558), (316, 590), (304, 600)], [(318, 610), (344, 564), (356, 562), (360, 572), (340, 606), (328, 618)], [(340, 626), (370, 590), (382, 592), (382, 602), (362, 624), (350, 632)]]
    for q in R_:
        pcut(f, q)
    p.append(f)
    for k, q in enumerate(R_): p.append(bp(inset(q, 1.0), 14.2, 3.0, G if k in (0, 4) else M['cgl'], 0)); c_ = [sum(z[j] for z in q) / len(q) for j in (0, 1)]; p += [] if k in (0, 4) else [wire([(c_[0] - 9, c_[1] + 13, 14.0), (c_[0] + 1, c_[1], 14.4), (c_[0] + 9, c_[1] - 13, 14.0)], t, .9, M['hot'], 6) for t in (1, -1)]
    for s in (1, -1):
        B1 = [(246, 504), (360, 494), (372, 496), (400, 530), (428, 552), (428, 566), (404, 566), (398, 572), (398, 648), (390, 646), (382, 580), (338, 522), (322, 518), (280, 522), (268, 516)]
        p.append(bp(B1, 1.4, .9, N2, s * 17.8)); p.append(gl(cl(B1), s, 19.1, .45, SI)); p.append(ribbon(cr2([(316, 498), (336, 502), (378, 546), (428, 570)], 5), 1.0, s, 19.1, SI, .5)); p.append(ribbon(cr2([(340, 496), (362, 504), (400, 544), (428, 556)], 5), 1.0, s, 19.1, SI, .5))
        G1 = [(404, 572), (426, 570), (426, 642), (406, 652)]; p += [plt(G1, s, 18.2, EB, .6), ribbon(cl(G1), .9, s, 18.7, SI, .5), bp([(402, 492), (422, 491), (422, 506), (402, 506)], 1.2, .4, G, s * 17.8), plt([(405, 495), (419, 494.5), (419, 503), (405, 503)], s, 18.8, B, .3)]
        glyphs = [[(0, 0), (0, 9)], [(0, 2), (4, 0), (4, 8)], [(0, 9), (3, 0), (6, 9)], [(0, 0), (5, 4), (0, 9)], [(0, 5), (5, 5), (2, 0)], [(1, 0), (1, 9), (5, 6)]]; pos = [(312, 500), (330, 512), (346, 522), (360, 533), (372, 544), (388, 556), (362, 498), (372, 508), (383, 515), (393, 525), (405, 533), (417, 541), (410, 578), (410, 596), (412, 614), (410, 630)]
        for k, (u, v) in enumerate(pos): p.append(ribbon([(u + a, v + b) for a, b in glyphs[(k * 5 + 2) % 6]], .75, s, 19.2 if k < 12 else 18.8, G, .4)); p.append(ribbon([(u + 1, v + 4), (u + 6, v + 2 + k % 3)], .6, s, 19.2 if k < 12 else 18.8, G, .35))
        for a, b in (((258, 552), (280, 523)), ((290, 580), (320, 543)), ((312, 600), (342, 562)), ((336, 618), (366, 584))): p.append(grv([a, b], s, 17.4, .4))
        p += hexs(228, 516, s, 17, 2.4)
    return J('Fore', [q for q in p if q])

RS2 = [(12, 236), (19, 241), (26, 252), (28, 268), (28, 418), (24, 428)]
def build_receiver():
    N, N2, N3, B, G, GD, SI, EB, CF = M['stl'], M['gy2'], M['gy3'], M['blk'], M['gld'], M['gdk'], M['sil'], M['ebk'], M['cfb']; p = []
    # carbon core between handguard and wheel
    p.append(clip_(xpr([(14, 232), (21, 240), (24, 260), (24, 420), (20, 440)], 360, 612, CF, 0), [(362, 234), (606, 234), (606, 430), (456, 438), (456, 330), (430, 320), (376, 276), (366, 250)], 1.2, CF)); p.append(bp([(360, 226), (470, 224), (586, 238), (586, 246), (360, 246)], 12.5, 1.6, G, 0))
    for s in (1, -1): p += [plt([(370, 266), (410, 264), (418, 256), (440, 256), (440, 262), (424, 264), (416, 272), (374, 274)], s, 22.4, N2, 1.6), None]
    # gold yoke round the wheel
    Y_ = [(440, 250), (566, 246), (574, 262), (566, 284), (474, 288), (470, 300), (470, 372), (462, 378), (430, 322), (419, 296), (420, 274), (432, 264), (442, 266)]; p.append(bp(Y_, 27.0, 2.2, G, 0))
    cut(p[-1], gbox('yk', X(580), X(400), -23.5, 23.5, Z(460), Z(252)))
    for s in (1, -1):
        p += panel([(424, 276), (438, 270), (446, 286), (460, 360), (430, 316), (424, 298)], s, 27, GD, G, 6, .6, 21, rim=.8) + [bp([(468, 290), (560, 286), (560, 376), (474, 382), (466, 372)], 1.6, 2.0, B, s * 25.6), gl(cl([(472, 294), (530, 292), (530, 372), (476, 376), (471, 370)]), s, 27.1, .5, G)]
    # main engraved steel box
    MB = [(598, 246), (852, 238), (852, 398), (670, 416), (598, 416)]; p.append(clip_(xpr(RS2, 590, 860, N, 0), MB, 1.4, N)); p.append(bp([(592, 238), (760, 230), (856, 230), (856, 246), (592, 250)], 11, 2.0, N2, 0))
    for s in (1, -1):
        Q = [(603, 262), (770, 262), (772, 290), (790, 300), (806, 270), (846, 262), (846, 330), (728, 340), (728, 396), (672, 406), (634, 376), (612, 396), (603, 396)]; SK = [(690, 284, 23), (680, 342, 26), (632, 342, 18), (784, 284, 18), (714, 378, 22)]; p.append(plt(Q, s, 28, EB, .3)); p += area(Q, s, 28.3, SI, 13, 1.25, 23, SK, .8, 1.4, 14)
        for c, v, r in ((690, 282, 22), (680, 342, 25), (632, 342, 17)): p += [ribbon(circ2(c, v, r, 28) + [(c + r, v)], 1.8, s, 28.3, SI, 1.0), ribbon(circ2(c, v, r * .78, 24) + [(c + r * .78, v)], .8, s, 28.3, SI, .7)] + beads(circ2(c, v, r * .89, 24) + [(c + r * .89, v)], s, 28.3, SI, 5, .55); p.append(ribbon(volute(c, v, r * .62, 1, 1, 1.5, 16), 1.4, s, 28.3, SI, .9, .5))
        p += [yc(632, 342, 3.2, s, 26, 30.6, N3, 18), yc(680, 342, 5.4, s, 26, 30.5, N2, 22), yc(661, 293, 3.6, s, 26, 30, N3, 18), yc(661, 293, 2.6, s, 26, 30.2, EB, 16)]
        p.append(plt([(632, 290), (668, 276), (720, 284), (700, 316), (648, 318)], s, 27.9, M['gal'], .45))
        # name plate (own lettering)
        NP = [(732, 338), (846, 332), (846, 388), (732, 396)]; p += [bp(NP, 1.0, .7, N2, s * 28.2), ribbon(cl(inset(NP, 3)), .7, s, 29.1, SI, .5), btxt("PLUNDERER'S", 789, 358, 15, s, 29.2, G, s * 1.8, .86, .03), btxt('TREASURE', 789, 379, 15, s, 29.2, G, s * 1.8, .95, .03)]
        for k in range(14): a = 736 + 7.8 * k; p.append(ribbon(volute(a + 3, 391 - .34 * (a - 732) * .16, 3.0, 0, 1 if k % 2 else -1, .9, 8), .6, s, 28.3, SI, .5))
        # gold tongue bracket
        T_ = [(771, 254), (800, 252), (806, 258), (798, 270), (792, 292), (784, 301), (776, 294), (771, 274)]; p += [bp(T_, 2.2, 1.2, G, s * 29)] + [ribbon(cl(inset(T_, 3)), .6, s, 31.1, GD, .3)] + bolt(784, 286, 3.0, s, 30.6, G, GD)
        # gold lower frame
        F_ = [(598, 396), (612, 380), (626, 373), (642, 376), (672, 404), (850, 394), (850, 408), (674, 420), (598, 428)]; p.append(bp(F_, 2.6, 1.4, G, s * 28.0)); p += area([(602, 398), (614, 384), (628, 378), (640, 382), (664, 408), (664, 418), (602, 424)], s, 30.4, GD, 6.2, .75, 31, [(630, 397, 9)]) + beads([(676, 412), (846, 401)], s, 30.4, GD, 5.6, .9) + bolt(630, 397, 4.6, s, 30.6, G, GD) + [gl([(674, 406), (848, 396)], s, 30.4, .4, G)]
    # bolt: glass cartridge in gold caps (separate part) sits on a saddle
    p.append(bp([(466, 246), (584, 240), (588, 256), (584, 272), (468, 276)], 18, 2.6, GD, 0))
    return J('Receiver', [q for q in p if q])

def build_optic():
    N2, N3, B, G, CF, PL = M['gy2'], M['gy3'], M['blk'], M['gld'], M['cfb'], M['plk']; p = []
    FR = lambda u, a, b, w, k: [(w * .45, a), (w * .92, a + (b - a) * k), (w, a + (b - a) * .62), (w * .72, b - (b - a) * .08), (w * .45, b)]
    p.append(xloft('ob', [(u, [(0.05, a)] + FR(u, a, b, w, k) + [(0.05, b)]) for u, a, b, w, k in ((362, 196, 220, 17, .3), (380, 158, 222, 21, .35), (412, 96, 224, 25, .35), (443, 90, 224, 27, .25), (476, 94, 216, 26, .3), (520, 98, 196, 22, .4), (552, 101, 188, 20, .42))], PL, 1))
    OV, RR = 145, 20.0
    p += [xtube('og', [(546, 0), (546, RR - 1), (551, RR), (560, RR + .4), (568, RR - .2), (571, RR - 1.6), (571, 15.6), (560, 15.0), (560, 0)], 0, OV, G, 56), xtube('oe', [(562, 0), (562, 15.2), (564, 15.2), (564, 0)], 0, OV, B, 40)]
    from mathutils.bvhtree import BVHTree
    o_ = p[0]; bv = BVHTree.FromPolygons([v.co.copy() for v in o_.data.vertices], [list(q.vertices) for q in o_.data.polygons])
    def crease(path, s, r, m):
        P_ = []
        for u, v in dens(path, 3):
            h_ = bv.ray_cast(Vector((X(u), s * 80, Z(v))), Vector((0, -s, 0)))
            if h_[0]: P_.append(h_[0] + Vector((0, s * .35, 0)))
        return mat(tube_path('cz', P_, r, m, 5), m) if len(P_) > 2 else None
    for s in (1, -1): p += [crease([(445, 95), (474, 117), (508, 181)], s, .65, G), crease([(414, 218), (430, 160), (442, 96)], s, .35, N3), crease([(474, 117), (550, 106)], s, .3, N3), crease([(474, 117), (552, 143)], s, .3, N3), crease([(509, 181), (552, 147)], s, .3, N3), crease([(418, 194), (500, 192)], s, .3, N3)]
    # slanted display facing forward: plate, gold frame, reticle art
    import mathutils
    A, Bv, C = Vector((X(356), 0, Z(192))), Vector((X(411), 0, Z(98))), None; up = (Bv - A).normalized(); nrm = Vector((0, 1, 0)).cross(up).normalized(); nrm = nrm if nrm.x > 0 else -nrm; H_ = (Bv - A).length
    def onf(pts, m, t=.5, lift=1.2, r=.45):  # polyline strokes on the screen (across mm, 0..1 height)
        return mat(tube_path('sc', [A + up * (H_ * q) + Vector((0, y, 0)) + nrm * lift for y, q in pts], r, m, 4), m)
    def plate(pts, m, lo, hi):
        bm = bmesh.new(); a = [bm.verts.new(A + up * (H_ * q) + Vector((0, y, 0)) + nrm * lo) for y, q in pts]; b = [bm.verts.new(A + up * (H_ * q) + Vector((0, y, 0)) + nrm * hi) for y, q in pts]; bm.faces.new(a); bm.faces.new(b)
        for i in range(len(pts)): j = (i + 1) % len(pts); bm.faces.new((a[i], a[j], b[j], b[i]))
        bmesh.ops.recalc_face_normals(bm, faces=bm.faces); return mat(mk('pf', bm), m)
    SC = [(-19, .0), (19, .0), (21, .12), (19, .78), (12, 1.0), (-12, 1.0), (-19, .78), (-21, .12)]; p += [plate([(y * 1.12, q * 1.08 - .04) for y, q in SC], PL, -9, .6), plate(SC, B, .2, .9), onf([(y * .93, .04 + q * .92) for y, q in SC + SC[:1]], G, r=.6)]
    ell = lambda a, b, n=26, c=.55: [(a * math.cos(2 * math.pi * k / n), c + b * math.sin(2 * math.pi * k / n)) for k in range(n + 1)]
    p += [onf(ell(9, .24), M['hol']), onf(ell(5, .24), M['hol'], r=.3), onf([(-12, .55), (12, .55)], M['hol'], r=.3), onf([(0, .82), (-7, .42), (7, .42), (0, .82)], M['hol'], r=.3), onf([(0, .28), (-7, .66), (7, .66), (0, .28)], M['hol'], r=.3)]
    for s in (1, -1):
        for k in range(3): p.append(onf([(s * 5, .1 + .05 * k), (s * (13 - 2 * (k % 2)), .1 + .05 * k)], M['hol'], r=.5))
    # cantilever mount
    p += [bp([(362, 220), (560, 216), (566, 232), (470, 238), (364, 238)], 13, 2, N2, 0), bp([(478, 212), (500, 196), (530, 192), (558, 190), (560, 216), (480, 220)], 19, 2.0, N3, 0), bp([(556, 190), (570, 192), (572, 214), (556, 216)], 15, 2.4, N2, 0), bp([(476, 218), (504, 218), (504, 237), (476, 237)], 21, 1.6, N3, 0), bp([(518, 218), (558, 216), (558, 236), (518, 237)], 21, 1.6, N3, 0)]
    for s in (1, -1): p += panel([(484, 211), (502, 198), (530, 197), (530, 211)], s, 19, M['gdk'], G, 4.4, .5, 41, rim=1.0) + hexs(491, 229, s, 21, 3.0) + hexs(551, 227, s, 21, 3.0) + hexs(538, 204, s, 19, 3.0)
    return J('Optic', [q for q in p if q])

def build_helm():
    G, GD, H, SI = M['gld'], M['gdk'], M['hot'], M['sil']; p = []; U, V_ = HX, HY
    for s in (1, -1):
        y = 31; RO = 62 * MMPX; a1 = [(U - .1, 0)]
        for r0, r1, y0, y1 in ((RO * .83, RO, y - 1.6, y + 2.4), (RO * .78, RO * .85, y - 1, y + 3.2), (RO * .97, RO * 1.02, y - 1, y + 3.2)):
            n = 48; bm = bmesh.new(); ringv = []
            for k in range(n):
                a = 2 * math.pi * k / n; c, d = math.cos(a), math.sin(a); ringv.append([bm.verts.new((X(U) - r * c, s * yy_, Z(V_) - r * d)) for r, yy_ in ((r0, y0), (r0 + .4, y1), (r1 - .4, y1), (r1, y0))])
            for k in range(n):
                for j in range(4): bm.faces.new((ringv[k][j], ringv[(k + 1) % n][j], ringv[(k + 1) % n][(j + 1) % 4], ringv[k][(j + 1) % 4]))
            bmesh.ops.recalc_face_normals(bm, faces=bm.faces); p.append(mat(mk('wr', bm), G))
        for k in range(40): a = 2 * math.pi * k / 40; p.append(plt(circ2(U + 56.5 * math.cos(a), V_ + 56.5 * math.sin(a), 2.1, 6), s, y + 2.4, GD if k % 2 else G, .5))
        p += [yc(U, V_, RO * .79, s, y - 4.5, y - 2.5, M['cop'], 36), yc(U, V_, 9.2, s, y - 4, y + 2.8, G, 32), yc(U, V_, 7.4, s, y - 2, y + 4.2, GD, 28), yc(U, V_, 6.4, s, y - 2, y + 5.0, G, 28), yc(U, V_, 4.0, s, y - 2, y + 5.8, H, 22)]
        for k in range(8):
            a = math.pi / 4 * k; c, d = math.cos(a), math.sin(a); tp = lambda q0, q1, r: p.append(mat(tube_path('sp', [Vector((X(U + q * c), s * (y + .8 + (r - 1.2 if r > 1.6 else 0) * .9), Z(V_ + q * d))) for q in (q0, q1)], r, G, 10), G))
            tp(14, 50, 1.3); tp(24, 30, 2.1); tp(32, 35, 2.4); tp(38, 43, 1.9); tp(60, 68, 1.5); tp(67, 72, 2.5); tp(71, 77, 1.9)
            e = a + math.pi / 8; p.append(mat(tube_path('hg', [Vector((X(U + 40 * math.cos(e + t)), s * (y - 2.3), Z(V_ + 40 * math.sin(e + t)))) for t in (-.22, 0, .22)], .8, H, 6), H))
    p.append(mat(_flat_prism('ax', PP(circ2(U, V_, 12, 20)), 'Y', -29, 29), G)); return join('SpinHelm', [q for q in p if q])

def build_frame():
    N, N2, N3, B, G, GD, SI, EB, CF = M['stl'], M['gy2'], M['gy3'], M['blk'], M['gld'], M['gdk'], M['sil'], M['ebk'], M['cfb']; p = []
    GO = [(598, 418), (682, 412), (682, 498), (692, 524), (696, 590), (696, 660), (680, 690), (664, 708), (646, 712), (640, 690), (594, 690), (560, 676), (559, 520), (554, 506), (558, 498), (594, 500)]
    gs = [(13, 400), (16.5, 440), (17.5, 500), (20, 540), (20, 640), (19, 700)]; g = clip_(xpr(gs, 550, 700, N3, 0), GO, 4.5, N3); cut(g, gbox('mw', X(680), X(566), -12.0, 12.0, Z(720), Z(500))); p.append(g); sk_ = lambda u, v: sk(gs, v)
    p.append(bp([(562, 676), (596, 688), (650, 680), (652, 706), (640, 714), (596, 722), (564, 710)], 21, 2.4, N, 0)); cut(p[-1], gbox('mw', X(680), X(566), -12.0, 12.0, Z(740), Z(600)))
    # trigger guard: gold hook
    p.append(bp([(560, 426), (602, 424), (600, 486), (590, 506), (576, 506), (552, 500), (549, 492), (570, 474), (577, 450), (572, 434)], 8.5, 2.6, G, 0))
    for s in (1, -1):
        D = lambda q: [drape(x, sk_, 20) for x in q if x]
        E1 = [(606, 496), (680, 484), (682, 500), (690, 526), (693, 590), (693, 640), (662, 640), (644, 622), (641, 560), (626, 536), (640, 516), (638, 500)]
        p += D([plt(z, s, 20.2, EB, .4) for z in (band(E1, a, b) for a, b in ((480, 501), (499, 521), (519, 541), (539, 641))) if z] + area(E1, s, 20.4, SI, 13, 1.2, 51, [(648, 650, 10)], .8, 1.4, 14) + [ribbon(cl(E1), .9, s, 20.4, SI, .6)])
        E2 = [(562, 654), (596, 660), (630, 652), (640, 662), (690, 650), (688, 668), (660, 702), (650, 704), (648, 682), (596, 684), (562, 670)]; p += D([plt(E2, s, 20, EB, .4)] + area(E2, s, 20.4, SI, 9, .9, 53, [(648, 650, 12)]) + [ribbon([(560, 648), (594, 656), (630, 650), (694, 642)], 1.0, s, 20.4, SI, .7)])
        CP = [(561, 504), (598, 500), (606, 530), (624, 536), (636, 556), (642, 590), (638, 612), (624, 634), (602, 646), (580, 647), (561, 640)]; p += D([bp(CP, 1.4, .8, CF, s * 20.4), ribbon([(606, 530), (624, 536), (636, 556), (642, 590), (638, 612), (624, 634), (602, 646), (580, 647), (561, 640)], 1.2, s, 21.4, G, .8)])
        LV = [(603, 522), (610, 508), (624, 501), (642, 499), (645, 504), (645, 526), (638, 532), (620, 532), (607, 527)]; p += D([bp(LV, 2.0, .9, G, s * 21), plt(inset(LV, 4), s, 22.8, GD, .2)]); 
        for k in range(8): a = 612 + 3.8 * k; p += D([plt([(a, 510 + max(0, 6 - k)), (a + 1.6, 509 + max(0, 6 - k)), (a + 1.6, 526), (a, 526)], s, 23.0, G, .4)])
        U1 = [(602, 428), (674, 424), (674, 462), (664, 476), (626, 480), (604, 486)]; p += D([bp(U1, 1.2, .9, N2, s * 20.4), gl(cl(U1), s, 21.5, .4, SI)]); w_ = 17 + 1.6
        p += [yc(626, 446, 6.6, s, 14, w_ + 1.0, B, 28), yc(626, 446, 4.4, s, 14, w_ + 2.6, G, 26), yc(626, 446, 2.6, s, 14, w_ + 2.8, N3, 18), yc(648, 651, 8.4, s, 17, 23.6, G, 32), yc(648, 651, 5.0, s, 17, 24.6, B, 26), yc(648, 651, 4.0, s, 17, 25.6, G, 24)]
        for k in range(6): p += D([ribbon([(676, 432 + 9 * k), (681, 437 + 9 * k)], .7, s, 20.2, SI, .4)])
    return J('Frame', [q for q in p if q])

def build_mag():
    N, N2, N3, B, G = M['stl'], M['gy2'], M['gy3'], M['blk'], M['gld']; p = [bp([(571, 520), (676, 516), (676, 806), (604, 826), (571, 818)], 11.2, 2.2, N3, 0)]
    for s in (1, -1):
        Q = [(602, 720), (675, 712), (675, 806), (602, 822)]; p += [bp(Q, .9, .6, N2, s * 11.3), plt([(578, 600), (582, 600), (582, 820), (578, 819)], s, 11.2, G, .6)]
        p += [plt([(636, 600), (646, 600), (646, 752), (641, 760), (636, 752)], s, 12.2, G, .45), plt([(639.4, 756), (642.6, 756), (642.6, 812), (639.4, 813)], s, 12.2, G, .45), ribbon([(602, 727), (641, 760)], 1.5, s, 12.2, G, .5), ribbon([(675, 718), (642, 758)], 1.5, s, 12.2, G, .5)] + bolt(624, 798, 2.4, s, 11.6, G) + bolt(658, 791, 2.4, s, 11.6, G)
    b = bp([(569, 822), (580, 826), (598, 838), (640, 826), (676, 816), (677, 824), (660, 832), (626, 838), (604, 858), (582, 863), (569, 856)], 13.5, 1.8, N, 0); pcut(b, [(586, 848), (606, 838), (616, 838), (604, 852), (588, 855)]); p += [b, bp([(600, 822), (676, 806), (678, 816), (604, 832)], 13.2, 1.2, N3, 0)]
    for k in range(4): p.append(xtube('rd', [(576, 0), (578, 2), (588, 4.4), (600, 4.8), (655, 4.8), (655, 0)], 0, 524 + 14 * k, M['brs'], 14))
    return J('Mag', [q for q in p if q])

SS2 = [(13, 226), (20, 232), (26, 246), (28, 262), (28, 520), (25, 536)]
def build_stock():
    N, N2, N3, B, G, GD, SI, EB, GA = M['stl'], M['gy2'], M['gy3'], M['blk'], M['gld'], M['gdk'], M['sil'], M['ebk'], M['gal']; p = []
    SB = [(846, 236), (1000, 236), (1002, 400), (856, 402), (846, 396)]; b = clip_(xpr(SS2, 840, 1010, N, 0), SB, 1.4, N); RC = [(878, 274), (886, 266), (972, 262), (980, 270), (980, 306), (968, 322), (884, 330), (876, 322)]
    for s in (1, -1): sidecut(b, RC, 25, s); sidecut(b, [(848, 356), (992, 350), (990, 392), (850, 396)], 22.5, s)
    p.append(b); p.append(xtube('ro', [(846, 0), (846, 9.5), (996, 9.5), (996, 0)], 0, 376, N3, 28)); p[-1].location.y = 0
    for s in (1, -1):
        p += [plt(inset(RC, 3), s, 25, N2, .5), ribbon(cl(RC), 1.4, s, 28, SI, .5), xtube('rs', [(850, 0), (850, 8), (992, 8), (992, 0)], s * 18.5, 377, N3, 28), wire([(850, 364, 26.5), (990, 359, 26.5)], s, 1.2, M['hot'], 6), gl([(848, 352), (996, 344)], s, 28, .5, SI), xtube('rk', [(856, 8), (856, 9.2), (868, 9.2), (868, 8), (856, 8)], s * 18.5, 377, SI, 28)]
        # webbing strap, buckle and D ring
        st = [(904, 230), (950, 230), (952, 268), (902, 268)]; p += [bp([(903, 232), (951, 232), (951, 378), (903, 378)], 1.6, .8, M['web'], s * 29), bp([(905, 284), (955, 284), (957, 326), (905, 328)], 3.4, 1.8, M['web'], s * 31)]
        for k in range(22): v = 246 + 5.9 * k; p.append(plt([(905, v), (949, v), (949, v + 2), (905, v + 2)], s, 30.6, M['web'], .3))
        BK = [(895, 278), (903, 270), (948, 270), (957, 278), (957, 330), (949, 339), (904, 339), (895, 331)]; bk = bp(BK, 2.4, 1.2, G, s * 33.2); pcut(bk, [(904, 284), (948, 283), (949, 326), (904, 327)]); p.append(bk); p += beads(cl([(900, 276), (952, 276), (952, 334), (900, 334)]), s, 35.5, GD, 5.5, .7)
        p.append(mat(tube_path('dr', [Vector((X(u), s * 33, Z(v))) for u, v in ((894, 362), (889, 372), (892, 396), (900, 402), (940, 401), (949, 394), (947, 372), (941, 360), (894, 362))], 1.8, G, 8), G))
    p.append(bp([(902, 228), (952, 228), (952, 246), (902, 246)], 27.5, 2.4, M['web'], 0))
    # gold filigree cheek + butt
    GB = [(1000, 238), (1074, 240), (1074, 402), (1000, 404)]; p.append(clip_(xpr(SS2, 990, 1080, GD, 0), GB, 1.2, GD))
    for s in (1, -1):
        Q = [(1003, 276), (1010, 252), (1070, 246), (1070, 398), (1003, 400)]; p += panel(Q, s, 28, GD, G, 10.5, 1.15, 61, [(1030, 268, 13), (1064, 320, 16)], rim=1.6)
        p += [bp([(998, 246), (1006, 238), (1018, 240), (1014, 282), (996, 280)], 2, 1, G, s * 28.8), ] + bolt(1030, 266, 6.4, s, 29.4, G, GD)
        A_ = [(1042, 310), (1078, 276), (1086, 282), (1066, 306), (1082, 314), (1086, 336), (1076, 341), (1056, 338), (1046, 326)]; p += [bp(A_, 2.6, 1.4, G, s * 30)] + bolt(1066, 322, 5.2, s, 32, G, GD) + [pipe([(1008, 372, 30), (1020, 356, 31.5), (1046, 328, 31.5)], s, 2.6), yc(1044, 328, 3.2, s, 27, 34.6, G, 18), yc(1010, 370, 3.0, s, 27, 33.6, G, 18)]
    BT = [(1008, 226), (1090, 226), (1104, 234), (1106, 262), (1092, 400), (1080, 500), (1064, 524), (1044, 522), (1058, 500), (1062, 400), (1076, 300), (1078, 244), (1008, 240)]; p.append(bp(BT, 29.0, 2.6, G, 0)); PD = [(1094, 228), (1116, 230), (1126, 242), (1124, 290), (1104, 440), (1094, 504), (1078, 524), (1062, 524), (1080, 500), (1092, 400), (1106, 262), (1104, 234)]; p.append(bp(PD, 26.5, 3.4, N, 0))
    for s in (1, -1): p += panel([(1084, 240), (1098, 240), (1101, 262), (1088, 396), (1074, 496), (1066, 500), (1080, 320), (1084, 262)], s, 29, GD, G, 7.5, .9, 67, rim=1.0); p.append(grv([(1118, 250), (1090, 480)], s, 26.3, .5))
    # battery box with galaxy windows
    BX = [(792, 414), (846, 408), (858, 404), (1064, 400), (1062, 516), (978, 524), (944, 528), (862, 540), (792, 522)]; q = clip_(xpr(SS2, 784, 1070, N, 0), BX, 1.6, N); AR = [(944, 540), (944, 476), (950, 462), (960, 456), (970, 462), (978, 476), (978, 540)]; pcut(q, AR); p.append(q); p.append(bp([(946, 470), (976, 470), (976, 518), (946, 520)], 17, 1.0, N3, 0))
    for s in (1, -1):
        GW = [(864, 409), (1060, 404), (1059, 510), (984, 518), (982, 474), (972, 456), (960, 450), (948, 456), (940, 474), (940, 522), (864, 532)]; p += [plt(GW, s, 28, GA, .4), ribbon(cl(GW), 1.8, s, 28.4, G, 1.0)]
        rn = random.Random(5 + (s > 0))
        for k in range(46):
            u, v = rn.uniform(880, 1050), rn.uniform(418, 506)
            if inpoly(inset(GW, 10), u, v): p.append(plt(circ2(u, v, rn.choice((.45, .6, .6, .8, 1.2)), 8), s, 28.4, M['str'], .12))
        p.append(ribbon([(905, 442), (941, 460)], .4, s, 28.4, G, .2))
        COR = [[(867, 412), (918, 410), (906, 422), (892, 426), (886, 440), (876, 448), (867, 462)], [(982, 407), (1057, 406), (1057, 448), (1046, 440), (1040, 426), (1016, 414), (1004, 420), (992, 418)], [(867, 480), (876, 488), (884, 504), (900, 508), (916, 512), (922, 500), (932, 490), (933, 474), (946, 452), (960, 444), (974, 452), (990, 476), (998, 492), (1008, 502), (1028, 496), (1042, 484), (1050, 470), (1057, 462), (1056, 507), (987, 514), (986, 474), (972, 453), (960, 448), (948, 453), (938, 474), (938, 519), (867, 528)]]
        for k, Q in enumerate(COR): p += area(Q, s, 28.5, G, 7.0, 1.0, 71 + k, h=.8) + [ribbon(Q[1:-1], .9, s, 28.5, G, .7)]
        p += beads([(939, 478), (947, 456), (960, 449), (973, 456), (983, 478)], s, 28.4, G, 5, 1.2) + [yc(961, 478, 6.0, s, 14, 21.5, N3, 26), yc(961, 478, 3.6, s, 14, 24.5, SI, 8)]
        p += panel([(797, 478), (842, 480), (842, 530), (797, 518)], s, 28, GD, G, 8.5, 1.0, 83, rim=1.2) + [bp([(799, 416), (826, 416), (838, 436), (840, 478), (801, 470)], 1.6, 1.0, B, s * 27.8), ribbon([(797, 418), (797, 476)], 1.4, s, 28.2, G, .8), ribbon([(843, 412), (843, 480)], 1.4, s, 28.2, G, .8)]
        for k in range(8): p.append(bp([(802, 426 + 5.6 * k), (820, 427 + 5.6 * k), (820, 430 + 5.6 * k), (802, 429 + 5.6 * k)], 1.2, .4, N2, s * 30.0))
        p += [gl([(850, 410), (860, 534)], s, 28, .4, SI), grv([(858, 404), (858, 538)], s, 28, .6)]
    return J('Stock', [q for q in p if q])

def build_pipes():                                                          # hot glass tubing: along the top edge and the raked side tubes
    p = []; G = M['gld']
    for s in (1, -1):
        p += [pipe([(584, 252, 20), (610, 252, 25), (640, 264, 28.5), (676, 274, 30), (706, 270, 30), (740, 250, 27), (770, 244, 25), (850, 242, 25), (904, 246, 26)], s, 2.3), pipe([(950, 242, 25.5), (980, 236, 24), (1006, 230, 23), (1014, 240, 26)], s, 2.3), pipe([(686, 344, 29), (694, 354, 33), (714, 382, 33), (722, 392, 29)], s, 3.0)]
        for a, c, r in ((766, 786, 5.0), (820, 834, 5.2), (836, 850, 4.6)): p.append(xtube('cp', [(a, 2), (a, r - .6), (a + 2, r), (c - 2, r), (c, r - .6), (c, 2), (a, 2)], s * 25, 243, G, 24))
        p += [xtube('gl', [(786, 0), (786, 3.8), (820, 3.8), (820, 0)], s * 25, 243, M['cgl'], 20), wire([(788, 242, 28.4), (818, 242, 28.4)], s, .8, M['hot'], 6), yc(687, 345, 4.2, s, 27, 32.4, M['gy3'], 20), yc(721, 391, 3.6, s, 27, 32, M['gy3'], 18)]
        p += [xtube('cb', [(578, 0), (578, 4.4), (590, 4.4), (592, 3.4), (592, 0)], s * 20.5, 252, G, 20)]
    return join('Pipes', [q for q in p if q])

def build_all():
    materials(); O = {}; m = M['gal']; nt = m.node_tree; b = nt.nodes['Principled BSDF']                      # nebula: deep navy, blue clouds, gold dust
    tc = nt.nodes.new('ShaderNodeTexCoord'); ns = nt.nodes.new('ShaderNodeTexNoise'); ns.inputs['Scale'].default_value = 24; ns.inputs['Detail'].default_value = 8; ns.inputs['Distortion'].default_value = 1.2; rp = nt.nodes.new('ShaderNodeValToRGB'); el = rp.color_ramp.elements
    el[0].position = .40; el[0].color = (.003, .004, .016, 1); el[1].position = .78; el[1].color = (.62, .66, .80, 1)
    for t, c in ((.49, (.006, .013, .06, 1)), (.58, (.018, .05, .19, 1)), (.62, (.07, .13, .33, 1)), (.655, (.40, .20, .055, 1))): e = el.new(t); e.color = c
    nt.links.new(tc.outputs['Object'], ns.inputs['Vector']); nt.links.new(ns.outputs[0], rp.inputs[0]); nt.links.new(rp.outputs[0], b.inputs['Base Color']); BAKE[m.name]['color'] = rp.outputs[0]
    def tiled(k, img, lo, hi, depth, mm=64, ro=(.62, .28)):
        m = M[k]; nt = m.node_tree; b = nt.nodes['Principled BSDF']; N_ = nt.nodes.new; L_ = nt.links.new; tc = N_('ShaderNodeTexCoord'); mp = N_('ShaderNodeMapping'); mp.inputs['Scale'].default_value = (1000 / mm,) * 3; im = N_('ShaderNodeTexImage'); im.image = bpy.data.images.load(os.path.abspath(os.path.join(_d, '..', 'refs', 'myth', img))); im.image.colorspace_settings.name = 'Non-Color'; im.projection = 'BOX'; im.projection_blend = .1
        rp = N_('ShaderNodeValToRGB'); rp.color_ramp.elements[0].position = .18; rp.color_ramp.elements[0].color = (*lo, 1); rp.color_ramp.elements[1].position = .82; rp.color_ramp.elements[1].color = (*hi, 1); rr = N_('ShaderNodeMapRange'); rr.inputs[3].default_value, rr.inputs[4].default_value = ro
        bu = N_('ShaderNodeBump'); bu.inputs['Distance'].default_value = depth * .001; L_(tc.outputs['Object'], mp.inputs['Vector']); L_(mp.outputs[0], im.inputs['Vector']); L_(im.outputs[0], rp.inputs[0]); L_(im.outputs[0], rr.inputs[0]); L_(im.outputs[0], bu.inputs['Height'])
        L_(rp.outputs[0], b.inputs['Base Color']); L_(bu.outputs[0], b.inputs['Normal']); BAKE[m.name]['color'] = rp.outputs[0]
        if 'rough' in BAKE[m.name]: L_(rr.outputs[0], b.inputs['Roughness']); BAKE[m.name]['rough'] = rr.outputs[0]
    print('BAKEKEYS', list(BAKE[M['ebk'].name]), flush=True)
    tiled('ebk', 'tile_scroll.png', (.010, .010, .011), (.27, .27, .26), .5); tiled('gdk', 'tile_scroll.png', (.018, .011, .004), (.50, .30, .075), .5, 48); tiled('cfb', 'tile_carbon.png', (.004, .004, .005), (.060, .063, .068), .12, 64, (.5, .3))
    for n, f in (('Muzzle', build_muzzle), ('Handguard', build_hand), ('Fore', build_fore), ('Receiver', build_receiver), ('Optic', build_optic), ('SpinHelm', build_helm), ('Frame', build_frame), ('Mag', build_mag), ('Stock', build_stock), ('Pipes', build_pipes)): O[n] = f(); O[n].name = n; print('BUILT', n, len(O[n].data.polygons), flush=True)
    G = M['gld']; R_ = []
    for s in (1, -1):                                                       # glass cartridge bolt each side
        R_ += [xtube('bc', [(472, 0), (472, 4.6), (476, 6.6), (492, 6.6), (498, 5.2), (498, 0)], s * 24, 262, G, 28), xtube('bg', [(496, 0), (496, 4.8), (558, 4.8), (558, 0)], s * 24, 262, M['cgl'], 24), wire([(500, 261, 28.2), (538, 261, 28.2)], s, 1.3, M['hot'], 8), xtube('be', [(556, 0), (556, 5.4), (562, 6.4), (572, 5.2), (588, 5.2), (591, 4), (591, 0)], s * 24, 262, G, 28)] + [xtube('bb', [(a, 4.4), (a, 7.4), (a + 4, 7.4), (a + 4, 4.4), (a, 4.4)], s * 24, 262, G, 28) for a in (478, 488, 552)]
    O['RecoilBolt'] = join('RecoilBolt', R_)
    T = [bp(cr2([(582, 428), (596, 428), (594, 446), (586, 466), (574, 482), (568, 480), (576, 462), (581, 444)], 2), 4.0, 1.0, M['brs'], 0)]; O['Trigger'] = join('Trigger', T)
    def split_hot(src, name):                                               # glowing faces become their own Glow node: only those emit light in the game
        o = O[src]; idx = {i for i, q in enumerate(o.material_slots) if q.material in (M['hot'], M['hol'])}
        if not any(q.material_index in idx for q in o.data.polygons): return None
        c = o.copy(); c.data = o.data.copy(); bpy.context.collection.objects.link(c); c.name = name
        for ob, keep in ((o, False), (c, True)):
            bm = bmesh.new(); bm.from_mesh(ob.data); bmesh.ops.delete(bm, geom=[q for q in bm.faces if (q.material_index in idx) != keep], context='FACES'); bm.to_mesh(ob.data); bm.free()
        return c
    HL = [q for q in (split_hot(n, 'hs' + n) for n in list(O) if n != 'SpinHelm') if q]; O['GlowHelm'] = split_hot('SpinHelm', 'GlowHelm'); O['GlowHot'] = join('GlowHot', HL)
    for n, o in O.items():                                                  # photo widths read slightly narrow: widen the body, keep the round parts round
        if n not in ('Muzzle', 'Optic'):
            for v in o.data.vertices: v.co.y *= 1.065
    tri_report(O); par = {n: 'Receiver' for n in O if n != 'Receiver'}; par['GlowHelm'] = 'SpinHelm'; O['GlowHelm'].data.transform(Matrix.Translation(-Vector(P3(HX, HY))))
    return finish(O, 'Rifle', par, {'Trigger': P3(590, 430), 'Mag': P3(624, 600), 'SpinHelm': P3(HX, HY), 'RecoilBolt': P3(530, 262)})
