# SIMON'S EARTH PIERCING LAUNCHER: open square carriage - rear breech box, six drill rockets, bronze front frame, perforated scroll-worked cheek plates, copper handle (ref).
RD_NAME, RD_GLOW = 'SpinCore', 'GlowVentsDrum'
CELLS = [(y, z) for z in (62, -17, -96) for y in (-48, 48)]
def build_spin():
    S, S2, Z_, C, A, K = M['stl'], M['stl2'], M['brz'], M['cop'], M['gld'], M['blk']; p = []; F = (94, 104, -137, 28, 30); V = (90, 100, -133, 26, 28)
    p += [bx([(-665.5, ind(V, 6)), (-661, ind(V, 1)), (-659, V), (-606, V), (-602, ind(V, 2))], S, .6)]
    for a, b, m in ((-656, -648, Z_), (-638, -632, A), (-611, -601, Z_)): p.append(collar(a, b, (V[0] + 2.4, V[1] + 2.4, V[2] - 2.4, V[3], V[4]), m, 1.8, .35))
    p.append(hol(collar(-487, -472, F, Z_, 3.0, .5), F, 9)); p.append(hol(collar(-491, -486, ind(F, 2.5), S, 1.2, .3), F, 10))
    for y, z in ((80, 84), (-80, 84), (80, -115), (-80, -115), (0, 98), (0, -130)):                                        # carriage rods
        p.append(xl([(-604, 0), (-604, 4.6), (-474, 4.6), (-474, 0)], y, z, S2, 10)); p += [xl([(a, 0), (a, 6.6), (a + 1.4, 7.6), (a + 7, 7.6), (a + 8.4, 6.6), (a + 8.4, 0)], y, z, C, 10) for a in (-600, -500)]
    p.append(bx([(-489, (6, 100, -132, 1, 1)), (-476, (6, 100, -132, 1, 1))], S, .5)); p += [bx([(-487, (88, z + 5, z - 5, 1, 1)), (-478, (88, z + 5, z - 5, 1, 1))], S, .5) for z in (22, -57)]
    for y, z in CELLS:
        q = lambda *a: [(x, r) for x, r in a]
        p.append(xl(q((-604, 0), (-604, 29), (-599, 31), (-592, 31), (-589, 28), (-584, 28), (-584, 0)), y, z, Z_, 24)); p.append(xl(q((-586, 0), (-586, 24.5), (-560, 24.5), (-558, 26), (-553, 26), (-551, 23), (-548, 23), (-548, 0)), y, z, K, 24))
        r_ = [(-549, 0), (-549, 20)]
        for k in range(5): x = -549 + 8.2 * k; f = 23 - k * 1.7; r_ += [(x + .4, f - 3.4), (x + 2.4, f), (x + 5.6, f), (x + 7.8, f - 3.6)]
        p.append(xl(r_ + [(-507.5, 0)], y, z, C if (y > 0) == (z > 0) else S2, 22))                                                    # threaded drill body
        RDG.append(xl([(-509, 0), (-509, 13.6), (-502, 12.4), (-494, 8.8), (-486, 4), (-480, .6), (-480, 0)], y, z, M['cry'], 12))
        for k in range(3): p.append(xl([(-506 + 7 * k, 0), (-506 + 7 * k, 14.2 - 3.4 * k), (-503.6 + 7 * k, 13.8 - 3.4 * k), (-503.6 + 7 * k, 0)], y, z, C, 12))
        RDG.append(xl([(-552, 22), (-552, 24.2), (-549.6, 24.2), (-549.6, 22), (-552, 22)], y, z, M['vg'], 20))
    for s in (1, -1):                                                                                                               # cheek armour with a perforated steel field, open above for the rockets
        L = ro([(-612, -122), (-612, 34), (-586, 44), (-564, 34), (-552, 8), (-528, -10), (-500, -18), (-474, -18), (-474, -116), (-486, -126), (-600, -128)], 5, 2)
        p.append(sp(L, s, 90, 6.5, Z_, 2.0, 1.6)); I = ro([(-600, -112), (-600, 0), (-566, 0), (-548, -24), (-486, -32), (-486, -112)], 4, 2); p += [sp(I, s, 96, 1.6, S, 1.0), rim(I, s, 97.3, .8, A)]
        from_ = [(x, z) for j in range(12) for i in range(12) for x, z in [(-594 + 9.2 * i + (4.6 if j % 2 else 0), -106 + 8.2 * j)]]
        def inside(x, z): return -596 < x < -490 and -108 < z < (-5 if x < -570 else (-5 - (x + 570) * 1.15 if x < -550 else -36))
        p += [hull([[(a, s * 97.2, b) for a, b in ngon(x, z, 2.7, 6)], [(a, s * 97.9, b) for a, b in ngon(x, z, 2.5, 6)]], K) for x, z in from_ if inside(x, z)]
        u = lambda x: PX0 - x / MMPX; v = lambda z: PY0 - z / MMPX
        p += curls(-606, 6, -572, 32, s, 96.8, A, 2); p += [ln([(-606, 8), (-606, 30), (-586, 38), (-568, 30), (-558, 8)], s, 96.7, .7, A)]
        p += bolt_(-586, 22, s, 96.5, 6.0, C, Z_); p += [q for x, z in ((-606, -120), (-480, -110), (-480, -26)) for q in bolt_(x, z, s, 96.4, 2.6, Z_, S)]
        RDG.append(ln([(-479.5, 84 - 20), (-479.5, 2)], s, 94.4, 1.8, M['vg'])); RDG.append(ln([(-479.5, -42), (-479.5, -100)], s, 97.0, 1.8, M['vg']))
        # turned copper side handle on two struts
        p.append(tb([(-634, s * 116, -52), (-500, s * 116, -46)], 3, C)); hx = lambda x: -52 + (x + 634) / 134 * 6
        h = xl([(-650, 0), (-650, 7), (-647, 10), (-640, 10), (-637, 8), (-633, 8), (-631, 10.5), (-600, 10.5), (-598, 9.2), (-595, 10.5), (-592, 9.2), (-589, 10.5), (-586, 9.2), (-583, 10.5), (-530, 10.5), (-528, 12.6), (-519, 12.6), (-517, 10), (-508, 10), (-504, 12), (-496, 12), (-493, 9), (-493, 0)], s * 117, -49, C, 18); p.append(h)
        for x in (-628, -523): p.append(plz([(x - 6, s * 94), (x + 6, s * 94), (x + 5, s * 117), (x - 5, s * 117)], -55, -43, S, 1.6))
        for k in range(6): p.append(sp(rr(-630 + 0 * k, 74 - 22 * k - 8, -616, 74 - 22 * k + 2, 2), s, 90, 1.8, S2 if k % 2 else Z_, .6))
    p += [bx([(-644 + 9 * k, (30, 104.5, 98, 2, 1)), (-639 + 9 * k, (30, 104.5, 98, 2, 1))], K) for k in range(4)]; p.append(bx([(-656, (34, -132, -139, 1, 4)), (-476, (34, -132, -139, 1, 4))], S, .5))
    for y in (-60, 60):
        for z in (80, -112): p.append(xbolt(-664.2, -.9, y, z, 4, Z_))
    for y, z in CELLS: p.append(xl([(-666.8, 0), (-666.8, 9), (-665.8, 12), (-662, 12), (-662, 0)], y, z, C, 16))
    return J('SpinCore', [q for q in p if q])
# the fixed axle ran through the drum: leave only the two hub stubs so the drum can come out
_plathe0 = plathe
def plathe(name, prof, *a, **k): return _plathe0(name, [(X(905), 0), (X(905), 14.0), (X(925), 14.0), (X(925), 0)] if name == 'ax' else prof, *a, **k)
_bh = build_housing
def build_housing():                                                    # the front shroud follows the square drum: chamfered stepped plate with six seats instead of the old round disc
    _pl = plathe; a, b = X(605), X(545); O, S, K, C = M['brz'], M['stl'], M['blk'], M['cop']
    F = (100, 110, -143, 34, 36); I1 = (92, 102, -135, 30, 32); I2 = (74, 82, -116, 24, 26)
    def pr(n, pts, seg, z):
        if n == 'Housing': return bx([(a, ind(F, 8)), (a + 5, F), (b - 14, F), (b - 9, ind(F, 5)), (b - 8, I1), (b - 3, ind(I1, 4)), (b - 2, I2), (b, ind(I2, 2))], O, .5)
        return _pl(n, pts, seg, z)
    globals()['plathe'] = pr
    try: h = _bh()
    finally: globals()['plathe'] = _pl
    p = [h, collar(a + 9, a + 17, (F[0] + 2.4, F[1] + 2.4, F[2] - 2.4, F[3], F[4]), S, 1.8, .4)]
    for y, z in CELLS: p.append(xl([(a - 1.2, 21), (a - 1.2, 27), (a + 1, 29), (a + 3, 29), (a + 3, 21), (a - 1.2, 21)], y, z, S, 24)); p.append(xl([(a - .4, 0), (a - .4, 21), (a + 2, 21), (a + 2, 0)], y, z, K, 20))
    for y in (-78, 78):
        for z in (62, 0, -34, -96): p.append(xbolt(b - 3.1, .9, y, z, 3.6, C))
    for s in (1, -1):
        p.append(sp(rr(a + 21, -92, b - 17, 56, 3), s, 100, 2.2, S, 1.0)); p += slats(a + 24, b - 20, -84, 48, 9, s, 102, 1.2, K, 0)
    log('housing plate x', a, b); return J('Housing', p)
