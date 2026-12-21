# AZAZEL: twin square pods on a central feed tower; spoked square end wheels, crimson frames with corner lugs, open top slot (ref's twin drums, squared).
def build_drum():
    R, G, A, S = M['crim'], M['gun2'], M['an'], M['bare']; p = []; x0, x1 = -821.0, -694.0; zc = -147.0; YC = 46.0
    for s in (1, -1):
        yc = s * YC; T = (30, -88, -206, 13, 13); F = (33, -85, -209, 15, 15)
        c = cage(x0 + 5, x1 - 5, T, 5, G, yc)
        cut(c, pl([(x, z) for x, z in rr(x0 + 26, -100, x1 - 26, -80, 3)], yc - 12, yc + 12, G))                      # top slot over the rounds
        win(c, rr(x0 + 24, -167, x0 + 58, -127, 5), s, YC + 30, 10); win(c, rr(x1 - 58, -167, x1 - 24, -127, 5), s, YC + 30, 10)
        for a, b in ((x0 + 24, x0 + 58), (x1 - 58, x1 - 24)): p.append(rim(rr(a, -167, b, -127, 5), s, YC + 30.1, .7, S))
        p.append(c)
        for a, b in ((x0, x0 + 13), (x1 - 13, x1), (-762, -753)): p.append(hol(collar(a, b, F, R, 2.4, .35, yc), F, 7, yc))
        f = collar(x1 - .6, x1 + 2.2, ind(F, 5), G, 1.0, .25, yc)                                                        # spoked square wheel on the front face
        for k in range(8):
            a = math.pi / 8 + k * math.pi / 4; u, v = math.cos(a), math.sin(a); r1 = min(21 / max(abs(u), 1e-3), 30 / max(abs(v), 1e-3), 23.5); n_ = (-v, u)
            q = [(u * r_ + n_[0] * w_, v * r_ + n_[1] * w_) for r_, w_ in ((13, -3.0), (r1, -6.4), (r1, 6.4), (13, 3.0))]
            cut(f, hull([[(x, yc + y, zc + z) for y, z in q] for x in (x1 - 1.6, x1 + 9)], G))
        cut(f, *[hull([[(x, yc + y, z) for y, z in rr(-15, a - 4, 15, a + 4, 2)] for x in (x1 - 1.6, x1 + 9)], G) for a in (-107, -187)])
        p.append(collar(x1 - 3.4, x1 - .9, ind(F, 8), R, .4, 0, yc)); p.append(xl([(x1 + 1.6, 23.4), (x1 + 3.4, 24.2), (x1 + 3.4, 26), (x1 + 1.6, 27), (x1 + 1.6, 23.4)], yc, zc, A, 24))
        p.append(f); p.append(xl([(x1, 0), (x1, 10.5), (x1 + 3.2, 10.5), (x1 + 4.4, 9), (x1 + 4.4, 5), (x1 + 3, 4.4), (x1 + 3, 0)], yc, zc, A, 8)); p.append(xl([(x1 + 1.4, 11), (x1 + 3, 12.6), (x1 + 1.4, 14), (x1 + 1.4, 11)], yc, zc, R, 16))
        p.append(collar(x0 - 1.6, x0 + .6, ind(F, 6), G, .8, .2, yc)); p.append(xl([(x0 - 4, 0), (x0 - 4, 7), (x0 - 2.8, 9), (x0, 9), (x0, 0)], yc, zc, A, 8))
        for y, z in ((25, -93), (-25, -93), (25, -201), (-25, -201)):
            for a, b in ((x0 - 1, x0 + 12), (x1 - 12, x1 + 1)): p.append(xl([(a, 0), (a, 3.6), (a + 1.2, 4.8), (b - 1.2, 4.8), (b, 3.6), (b, 0)], yc + y * 1.1, z, S if b > x1 else R, 8))   # corner lugs
            p.append(xl([(x0 + 10, 0), (x0 + 10, 2.3), (x1 - 10, 2.3), (x1 - 10, 0)], yc + y * 1.1, z, A, 8))
        p += [sp(rr(a, -192, b, -175, 3), s, YC + 30, 2.6, R, 1.0) for a, b in ((x0 + 18, -767), (-748, x1 - 18))] + [sp(rr(a, -119, b, -106, 3), s, YC + 30, 2.6, R, 1.0) for a, b in ((x0 + 18, -767), (-748, x1 - 18))]
        for x in (x0 + 24, x1 - 24): p += bolt_(x, -183.5, s, YC + 32.6, 2.4, S, A)
        for k in range(5): p.append(ln([(x0 + 26 + 3.2 * k, -116), (x0 + 29 + 3.2 * k, -109)], s, YC + 32.8, .45, S))
        for z in (-133, -161):
            for dy in (-12.5, 12.5): p += gren(x0 + 9, x1 - 9, yc + dy, z, 13, M['gm'], M['crim'], M['bare'], 18, .3)
        for z in (-114, -180): p.append(bx([(-812, (8, z + 6, z - 6, 2, 2)), (-703, (8, z + 6, z - 6, 2, 2))], A, 0, s * 13))       # bridge beams between pods
    p.append(bx([(-808, (12, -76, -150, 2, 6)), (-803, (15, -76, -154, 2, 7)), (-712, (15, -76, -154, 2, 7)), (-704, (12, -76, -148, 2, 6))], G, .5))      # feed tower
    for k in range(5): p.append(bx([(-800 + 19 * k, (16.4, -92, -96, .8, .8)), (-789 + 19 * k, (16.4, -92, -96, .8, .8))], S))
    p.append(bx([(-810, (11, -80, -90, 2, 2)), (-700, (11, -80, -90, 2, 2))], R, .4)); p.append(bx([(-790, (17, -176, -190, 2, 4)), (-725, (17, -176, -190, 2, 4))], R, .5))
    return join('Drum', p)
