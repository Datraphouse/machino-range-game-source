# THUNDERCATS: added rectangular drum on the belly rail - blue armour with the white slashes, black toothed rails, cyan wires behind the window, claw corners (cues from the ref body).
RD_SY = .93; RD_SH = (0, 0, -6.5); RD_PIV = (-468, 0, -118); GROUPS['attach'] = GROUPS['attach'] + ['Drum']; CELLS = [(y, z) for z in (-143, -177, -211) for y in (-21, 21)]
def build_drum():
    B, D, A, S = M['body'], M['gm'], M['an'], M['bare']; p = []; x0, x1 = -526.0, -409.0; W = (47, -121, -234, 22, 28); C = (49, -119, -238, 26, 36)
    c = cage(x0 + 3, x1 - 3, W, 6, D)
    for s in (1, -1):
        w = ro([(-502, -194), (-502, -150), (-494, -144), (-436, -144), (-436, -187), (-444, -194)], 4); win(c, w, s, 47, 11); p.append(rim(w, s, 47.2, .9, S))
        p += [ln([(-505, z), (-487, z + dz), (-476, z + dz), (-464, z - dz), (-452, z - dz * .4), (-433, z)], s, 41.8 + .5 * j, 1.0, D) for j, (z, dz) in enumerate(((-160, 4), (-184, -3)))]
        for j, (z, dz) in enumerate(((-151, -5), (-168, 5), (-176, -4))): RDG.append(ln([(-505, z), (-489, z + dz), (-477, z - dz), (-464, z + dz * .6), (-451, z - dz * .8), (-433, z)], s, 45.2 + .4 * j, 1.0, M['cyan']))
        for a, b in ((-522, -508), (-430, -413)): p.append(sp(ro([(a, -207), (a, -146), (b, -146), (b, -207)], 3), s, 47, 4.6, B, 1.6))
        p.append(sp(ro([(-506, -207), (-500, -198), (-442, -198), (-434, -207)], 2), s, 47, 4.2, B, 1.4))
        for k in range(3): x = -488 + 13 * k; RDD.append(pl([(x, -206), (x + 6, -206), (x + 11, -199.5), (x + 5, -199.5)], s * 51.3, s * 51.5, M['decal']))
        for k in range(4): p.append(sp(rr(-519.5, -158 - 13 * k, -510.5, -151 - 13 * k, 1.4), s, 51.4, 2.6, A, .8))
        for z in (-151, -202): p += bolt_(-421.5, z, s, 51.6, 2.6, S, D)
        RDG.append(ln([(-421.5, -158), (-421.5, -182)], s, 51.8, 1.1, M['cyan'])); RDD.append(txt('TC-D6', 13.0, -421.5, -193, s, 51.7))
        # shoes hugging the belly rail
        p.append(hull([[(x, s * y, z) for y, z in ((27, -118), (27, -128), (41, -128), (46, -118), (43, -98), (39, -91), (33, -91))] for x in (-516, -420)], A, 1.0)); p += [bx([(-512 + 13 * k, (3, -98, -120, 1, 1)), (-505 + 13 * k, (3, -98, -120, 1, 1))], D, 0, s * 44.6) for k in range(7)]
        for k in range(4): x = -517 + 32 * k; p.append(hull([[(x + a, s * (y + b), z) for a, b, z in q] for y, q in ((22, ((0, 0, -231), (11, 0, -231), (11, 9, -226), (0, 9, -226))), (23, ((5, 0, -243), (11, 0, -243), (11, 6, -238), (5, 6, -238))), (24, ((12, 0, -250), (13, 0, -250), (13, 1, -249), (12, 1, -249))))], S))
        pass
    p.append(c)
    for a, b in ((x0, x0 + 9), (x1 - 11, x1)): p.append(hol(collar(a, b, C, A, 2.6, .4), C, 9))
    p.append(collar(x0 - 2, x0 + 1, ind(C, 5), D, 1, .3)); p += plate_holes(x1 - 1.5, x1 + 1.6, ind(C, 5), CELLS, 14.5, D, S)
    for y, z in CELLS: p += gren(x0 + 3, x1 - 1, y, z, 16.6, M['bare'], M['body'], M['gm'], 22, .34)
    p.append(xl([(x0 + 2, 0), (x0 + 2, 6), (x1 - 2, 6), (x1 - 2, 0)], 0, -179, A, 10))
    p.append(bx([(-516, (22, -234, -244, 1, 5)), (-420, (22, -234, -244, 1, 5))], B, .6)); p.append(bx([(-519, (24, -116.5, -124, 2, 1)), (-416, (24, -122.5 + 4, -126, 2, 1))], D, .4))
    for y, z in ((0, -132), (0, -226), (0, -196), (0, -160)): p.append(xbolt(x1 + 1.6, 1, y, z, 2.8, S))
    return join('Drum', p)
_brl = build_rails
def build_rails():                                                      # stepped seat under the rail teeth (they floated), tiered side ledges on the grip plates
    r = _brl(); A, D, S = M['an'], M['gm'], M['bare']; p = [r]
    p.append(bx([(X(712), (11, 97, 84, 3, 1)), (X(700), (15.5, 101.5, 84, 3, 1)), (X(500), (15.5, 101.5, 84, 3, 1)), (X(488), (12, 99, 84, 3, 1))], A)); p.append(bx([(X(706), (20, 93.5, 80, 4, 1)), (X(506), (20, 93.5, 80, 4, 1))], D))
    for s in (1, -1):
        p.append(sp(rr(-558, -16, -497, 18, 4), s, 47, 7.5, D, 3.5)); p.append(sp(rr(-550, -10, -505, 12, 3), s, 54.3, 1.6, A, .8)); p += slats(-546, -509, -6, 8, 5, s, 55.7, 1.0, D, 3); p += bolt_(-553, 13, s, 54.2, 1.6, S, D) + bolt_(-502, -11, s, 54.2, 1.6, S, D)
        for a, b in ((X(410), X(290)), (X(550), X(480))):
            p.append(sp(rr(a + 3, 13, b - 3, 25, 3), s, 43.5, 12.5, D, 3.5)); p.append(sp(rr(a + 10, 25, b - 10, 34, 2.5), s, 43, 5.5, A, 2.5)); p.append(sp(rr(a + 16, 34, b - 16, 41, 2), s, 42, 3.2, D, 1.6)); p += bolt_(a + 9, 19, s, 56, 2.0, S, D); p += bolt_(b - 9, 19, s, 56, 2.0, S, D)
    return join('Rails', p)
