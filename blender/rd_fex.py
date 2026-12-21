# FINED EXPLOSIVES: stepped black/steel magazine under the bridge - tartan band, thistle panel, knotwork side bar with a green sight glass, gems, lit mouths (ref).
RD_NAME, RD_GLOW = 'SpinCore', 'GlowVentsDrum'
def _u(x): return PX0 - x / MMPX
def _v(z): return PY0 - z / MMPX
CELLS = [(y, z) for z in (-23, -64.5, -106) for y in (-30, 30)]
def build_drum():
    K, S, T, A, B = M['blk'], M['slv'], M['tar'], M['gld'], M['lth']; p = []; W = (62, 4, -141, 12, 20); C = (66, 6, -144, 14, 22); LO = (60, -39, -141, 14, 20)
    c = cage(-535, -416, W, 6, K)
    for s in (1, -1):
        w = rr(-528, -37, -476, -12, 4); win(c, w, s, 62, 13); p.append(rim(w, s, 62.2, .9, A))                             # sight window on the top rounds
        p += [ln([(-528 + 13 * k, -12), (-521 + 13 * k, -37)], s, 58.5, .8, A) for k in range(5)] + [rim(ngon(-502 + 17 * j, -24.5, 7, 12), s, 58.4, .55, A) for j in (-1, 0, 1)]
        T0 = rr(-466, -122, -431, -9, 3); p += [sp(T0, s, 62, 2.4, A, .8), sp(rr(-464, -120, -433, -11, 2.4), s, 64.2, .8, T, .3)]        # tartan band
        for k, x in enumerate(range(-459, -434, 6)): p.append(ln([(x, -118), (x, -12)], s, 65.1, .38 if k % 2 else .55, A if k % 2 else M['stl']))
        for k in range(12): p.append(ln([(-462, -16 - 8.6 * k), (-435, -10 - 8.6 * k)], s, 65.1, .38 if k % 2 else .55, A if k % 2 else M['stl']))
        P_ = rr(-530, -124, -474, -82, 4); p += [sp(P_, s, 62, 1.6, S, .8), rim(rr(-527.5, -121.5, -476.5, -84.5, 3), s, 63.7, .55, A)]     # thistle panel
        p += [sp(ro([(-509, -103), (-509, -97), (-504.5, -94), (-499.5, -94), (-495, -97), (-495, -103), (-502, -107)], 2), s, 63.6, 1.4, A, .8)] + [ln([(-502 + 5 * math.cos(a), -95), (-502 + 10 * math.cos(a), -95 + 9 * math.sin(a))], s, 64, .55, A, 4) for a in (.5, .95, 1.35, 1.8, 2.2, 2.65)]
        p += [ln([(-502, -106), (-502, -118)], s, 63.9, .7, A, 4)] + [ln([(-502, -114), (-502 + f * 6, -108), (-502 + f * 10, -111), (-502 + f * 6, -114), (-502, -117)], s, 63.9, .55, A, 4) for f in (1, -1)]
        for q in ((-529, -122, -513, -86), (-491, -122, -475, -86)): p += curls(q[0], q[1], q[2], q[3], s, 63.8, A, 2)
        h = cbar(-545, -424, 60, 84, 13, -57.5, 28, s, K, 3.0, -529, -440); win(h, rr(-478, -61.5, -448, -53.5, 2), s, 84, 3.4); p.append(h)      # side bar
        p += [rim(rr(-524, -69, -444, -46, 3), s, 84.1, .6, A), rim(rr(-478, -61.5, -448, -53.5, 2), s, 84.2, .7, A)]; p += braidk(-519, -495, -57.5, 6, s, 84.3, A)
        RDG.append(ln([(-476, -57.5), (-450, -57.5)], s, 81.6, 2.4, M['vg'], 8)); RDG.append(gem(_u(-488.5), _v(-57.5), s * 84.4, M['gem'], 6))
        p += bolt_(-438.5, -57.5, s, 83.4, 2.4, A, S); p += dscrews([(_u(-533), _v(-13)), (_u(-533), _v(-117)), (_u(-424), _v(-13)), (_u(-424), _v(-117))], s, 65.8, 1.8, A, .9)
        for k in range(3): p.append(ln([(-405 + 11 * k, -58), (-405 + 11 * k, -122)], s, 60.3, .6, A))
        p.append(sp(rr(-408, -126, -378, -54, 4), s, 60, 1.0, A, .5)); p.append(sp(rr(-406, -124, -380, -56, 3.4), s, 60.8, .7, T, .3)); RDG.append(gem(_u(-393), _v(-90), s * 62.4, M['gem'], 9)); p.append(rim(ngon(-393, -90, 10.5, 16), s, 61.8, .6, A))
        p += latch(-516, -133 + 1, s, 58.5, S, A, 20, 8) if False else []
    p.append(c)
    for a, b, m in ((-537, -528, S), (-472, -466.5, A), (-430.5, -425, A), (-425, -413, S)): p.append(hol(collar(a, b, C if m is S else ind(C, 1.2), m, 1.8, .3), C, 9))
    p.append(bx([(-556, ind((58, -33, -141, 14, 18), 3)), (-553, (58, -33, -141, 14, 18)), (-540, (58, -33, -141, 14, 18))], S, .5)); p.append(bx([(-415, (57, 1, -36, 12, 1)), (-411.5, (54, -2, -36, 11, 1))], S, .3))
    p.append(cage(-416, -374, LO, 6, K)); p += plate_holes(-376, -371.5, ind(LO, 1.5), [q for q in CELLS if q[1] < -40], 18, S, A)
    for y, z in CELLS:
        top = z > -40; x1 = -415 if top else -374; p += gren(-537, x1, y, z, 18.6, M['slv'], M['blk'], A, 22, .3 if top else .22)
        if not top: RDG.append(xl([(-374.5, 14.6), (-374.5, 17.2), (-372.6, 17.2), (-372.6, 14.6), (-374.5, 14.6)], y, z, M['vg'], 24))
    for s in (1, -1): RDG.append(tb([(-523, s * 30, -3.6), (-480, s * 30, -3.6)], 1.4, M['vg'], 6)); RDG.append(ln([(-523, -24.5), (-481, -24.5)], s, 49.4, 2.6, M['vg'], 8))
    p.append(xl([(-539, 0), (-539, 9), (-373, 9), (-373, 0)], 0, -84, K, 12)); p.append(bx([(-530, (26, -139, -146, 1, 4)), (-384, (26, -139, -146, 1, 4))], S, .5))
    p += [bx([(-528 + 15 * k, (28, 7, 3, 1, 1)), (-519 + 15 * k, (28, 7, 3, 1, 1))], A if k % 2 else K) for k in range(7)]
    for y, z in ((0, -62), (0, -122), (48, -52), (-48, -52)): p.append(xbolt(-371.5, 1, y, z, 3.0, A))
    return J('SpinCore', [q for q in p if q])
