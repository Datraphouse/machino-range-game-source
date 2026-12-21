# CANNON-45: chunky olive cage behind the six-hole clamp, bare steel shells, side bar with the ammo readout (ref). The clamp block is opened so the drum can leave.
CELLS = [(y, z) for z in (-81, -120, -159) for y in (-28, 28)]
def build_drum():
    O, D, S, B = M['od'], M['dk'], M['steel'], M['brass']; p = []; W = (56, -59, -184, 16, 18); C = (60, -57, -186, 18, 20)
    c = cage(-549, -410, W, 6, O)
    for s in (1, -1):
        for w in (rr(-535, -99, -476, -76, 5), rr(-466, -99, -424, -76, 5), rr(-535, -169, -492, -147, 5), rr(-482, -169, -424, -147, 5)): win(c, w, s, 56, 14); p.append(rim(w, s, 56.1, .8, D))
        # side bar: rooted in the cage, stands off, carries the readout window
        h = cbar(-544, -415, 55, 80, 14, -123, 25, s, O, 3.0, -528, -436); p.append(h)
        win(h, rr(-506, -128, -470, -116, 2), s, 80, 3.0); p.append(sp(rr(-505, -127, -471, -117, 1), s, 76.8, .6, D, .2)); p += [sp(rr(-502 + 10 * k, -125.6, -494.5 + 10 * k, -118.4, .8), s, 77.2, .7, M['led45'], .2) for k in range(3)]
        p.append(rim(rr(-506, -128, -470, -116, 2), s, 80.1, .55, S)); p += bolt_(-452, -122, s, 80, 3.0, S, D); p += bolt_(-520, -122, s, 80, 2.4, S, D)
        p += [ln([(-526, z), (-440, z)], s, 80.1, .4, D) for z in (-113.5, -132.5)]
        p += [sp(ro([(-548, -70), (-540, -70), (-540, -176), (-548, -176)], 2), s, 56, 2.4, D, .8), sp(rr(-420, -176, -411, -70, 2), s, 56, 2.4, D, .8)]
        for x in (-544, -415.5):
            for z in (-78, -168): p += bolt_(x, z, s, 58.4, 2.2, S, D)
        p += [sp(rr(-473.5, -99, -468.5, -76, 1), s, 56, 1.8, D, .6), sp(rr(-489.5, -169, -484.5, -147, 1), s, 56, 1.8, D, .6)]
        p += latch(-516, -178 + 3, s, 53, D, S, 22, 8) if False else []
    p.append(c)
    for a, b in ((-551, -537), (-422, -408)): p.append(hol(collar(a, b, C, O if a > -500 else D, 2.6, .5), C, 9))
    p.append(hol(collar(-482, -475, ind(C, 1.6), D, 1.4, .3), C, 9)); p += plate_holes(-409.5, -406.5, ind(C, 4), CELLS, 16.5, D, S); p.append(collar(-552.5, -550, ind(C, 5), D, 1.0, .3))
    for y, z in CELLS: p += gren(-547, -410, y, z, 17.4, D, M['steel'], B, 22, .3); p.append(xl([(-554, 0), (-554, 6), (-553.2, 8), (-551.5, 8), (-551.5, 0)], y, z, B, 14))
    p.append(xl([(-550, 0), (-550, 7), (-409, 7), (-409, 0)], 0, -120, D, 12))
    p.append(bx([(-540, (26, -183, -188.4, 1, 3)), (-420, (26, -183, -188.4, 1, 3))], D, .4)); p += [bx([(-532 + 18 * k, (30, -56, -60, 1, 1)), (-522 + 18 * k, (30, -56, -60, 1, 1))], D, .2) for k in range(6)]
    return join('Drum', p)
_bf = build_frame
def build_frame():                                                      # clamp -> front bracket with six mouths + top saddle + rear yoke, open at both sides
    _pr = prism
    def nopr(n, pts, ax, lo, hi):
        if n == 'Frame': return bx([(X(u), (w, Zq(u, t), Zq(u, b), 8, 8)) for u, t, b, w in ((1062, 455, 484, 20), (1050, 454, 485, 24), (546, 470, 506, 24), (522, 447, 528, 25.2), (354, 450, 530, 25.2), (338, 456, 522, 21))], M['od'])
        if n != 'plate': return _pr(n, pts, ax, lo, hi)
        o = bx([(-466, (62, 32, -51, 14, 4)), (-462, (66, 34, -51, 16, 4)), (-406, (66, 35, -51, 16, 4)), (-402, (66, 35, -53, 16, 3)), (-401.5, (66, 35, -196, 16, 16)), (-384, (66, 35, -196, 16, 16)), (-380, (62, 32, -193, 14, 14))], M['od'])
        cut(o, *[cyl('h', (y, z), 17.0, -430, -360, 'X', 24) for y, z in CELLS]); return o
    globals()['prism'] = nopr
    try: f = _bf()
    finally: globals()['prism'] = _pr
    p = [f] + [xl([(-381, 15.4), (-381, 19.6), (-378.8, 19.6), (-378, 18.4), (-378, 16), (-381, 15.4)], y, z, M['dk'], 24) for y, z in CELLS]
    for s in (1, -1):
        p += bolt_(-393, -40, s, 66, 3.2, M['steel'], M['dk']); p += bolt_(-393, -178, s, 66, 3.2, M['steel'], M['dk']); p.append(sp(rr(-398, -150, -386, -70, 2), s, 66, 1.6, M['dk'], .6)); p += bolt_(-455, -40, s, 66, 3.2, M['steel'], M['dk'])
    for s in (1, -1):
        for a, b, z0, z1, m in ((X(1040), X(900), 459, 479, M['dk']), (X(870), X(740), 466, 488, M['od']), (X(505), X(415), 464, 514, M['od'])): u = (PX0 - (a + b) / 2 / MMPX); p.append(sp(rr(a, Zq(u, z1), b, Zq(u, z0), 3), s, 24 if m is M['dk'] or b > -470 and a < -400 else 25.2, 3.0, m, 1.4))
    p.append(bx([(-574, (30, -46, -196, 6, 6)), (-560, (30, -46, -196, 6, 6))], M['od'], 1.0))                             # rear yoke: receiver to bottom rail
    return join('Frame', p)
_br, _bb = build_receiver, build_barrel
def build_receiver():                                                   # chamfered section instead of a box, then layered plates (ref: stepped receiver)
    _pr = prism; ST = [(1262, 94, 239), (1244, 92, 242), (1040, 94, 246), (980, 94, 238), (860, 95, 244), (792, 96, 252), (724, 118, 259)]
    globals()['prism'] = lambda n, pts, ax, lo, hi: bx([(X(u), (HW, Zq(u, t), Zq(u, b), 9, 8)) for u, t, b in ST], M['od']) if n == 'Receiver' else _pr(n, pts, ax, lo, hi)
    try: r = _br()
    finally: globals()['prism'] = _pr
    O, D, S = M['od'], M['dk'], M['steel']; p = [r]; L = lambda q: [(X(u), Zq(u, v)) for u, v in q]
    for u0, u1, m, g in ((730, 748, D, 2.4), (972, 986, D, 2.0), (1236, 1254, D, 2.2)):                # wrap bands
        f = lambda u: (HW + g, Zq(u, 96 if u > 800 else 112) + g, Zq(u, 243 if u > 1000 else 250) - g * .5, 10, 9); p.append(bx([(X(u1), ind(f(u1), 1)), (X(u1) + 1.5, f(u1)), (X(u0) - 1.5, f(u0)), (X(u0), ind(f(u0), 1))], m))
    for s in (1, -1):
        p.append(sp(ro(L([(772, 206), (1004, 206), (1004, 230), (980, 228), (860, 236), (772, 243)]), 3), s, HW, 3.4, O, 1.6)); p.append(sp(ro(L([(772, 124), (966, 120), (966, 134), (772, 138)]), 2), s, HW, 2.2, D, 1.0))
        p.append(sp(ro(L([(1034, 208), (1112, 208), (1112, 234), (1034, 234)]), 3), s, HW, 4.4, O, 1.8)); p += slats(X(1104), X(1044), Zq(1074, 229), Zq(1074, 213), 5, s, HW + 4.2, 1.2, D, 2)
        for u, v in ((784, 215), (992, 215)): p += bolt_(X(u), Zq(u, v), s, HW + 3.4, 2.4, S, D)
    return join('Receiver', p)
def build_barrel():
    b = _bb(); p = [b]; O, D, S = M['od'], M['dk'], M['steel']; ys = [abs(v.co.y) for v in b.data.vertices if -330 < v.co.x < -150]; R = max(ys)
    zs = [v.co.z for v in b.data.vertices if -330 < v.co.x < -150 and abs(v.co.y) > R - 1]; zc = (max(zs) + min(zs)) / 2
    for x in (-168, -262, -352): p.append(xl([(x, R - 3), (x, R + .8), (x + 1.6, R + 2.6), (x + 9, R + 2.6), (x + 10.6, R + .8), (x + 10.6, R - 3), (x, R - 3)], 0, zc, D, 20))
    for s in (1, -1): p.append(bx([(-338, (4, 5, -5, 2, 2)), (-334, (5, 6, -6, 2, 2)), (-276, (5, 6, -6, 2, 2)), (-270, (3.5, 4, -4, 2, 2))], O, .3)); [setattr(v.co, 'z', v.co.z + zc) or setattr(v.co, 'y', v.co.y + s * (R + .5)) for v in p[-1].data.vertices]; p += bolt_(-328, zc, s, R + 5.3, 2.0, S, D); p += bolt_(-282, zc, s, R + 5.3, 2.0, S, D)
    log('barrel R', R, zc); return join('Barrel', p)
_mt = materials
def materials():
    _mt(); M['led45'] = worn('c45_led', '#4fae7c', None, metal=0.0, rough=0.3, wear='#7ad0a0', wear_metal=0.0, edge=0.1, patch=0, scratch=0.05, dirt=0.05, seed=1511)
