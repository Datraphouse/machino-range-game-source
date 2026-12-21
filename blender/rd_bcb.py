# BEARCAT BLOWER: added rectangular drum under the carbon keel - teal lacquer, slanted gold ribs over amber light, carbon ends, gold wing crest (cues from the ref body).
RD_SH = (0, 0, -3); RD_PIV = (-478, 0, -80); GROUPS['attach'] = GROUPS['attach'] + ['Drum']; CELLS = [(y, z) for z in (-117, -170) for y in (-26, 26)]
def build_drum():
    T, G, K, D, S = M['body'], M['gold'], M['carbon'], M['gm'], M['steel']; p = []; x0, x1 = -543.0, -414.0; W = (52, -88, -204, 20, 30); C = (55, -85, -208, 25, 36)
    c = cage(x0 + 4, x1 - 4, W, 6, T)
    for s in (1, -1):
        w = ro([(-521, -174), (-510, -138), (-438, -138), (-438, -150), (-446, -174)], 4); win(c, w, s, 52, 11); p.append(rim(w, s, 52.4, 1.2, G))
        for k in range(6): x = -512 + 12.4 * k; p.append(hull([[(x + a, s * y, -176), (x + a + 5.2, s * y, -176), (x + a + 16, s * y, -138), (x + a + 10.8, s * y, -138)] for a, y in ((0, 47), (0, 53.4), (.6, 54.6))], G) if x < -458 else None)
        RDG.append(sp(ro([(-519, -173), (-508, -140), (-440, -140), (-440, -150), (-448, -173)], 3), s, 44.6, .6, M['amber'], .2))
        for k in range(5):                                                                                                         # feathered wing crest, front to back
            a = math.radians(172 + 13 * k); L_ = 78 - 9 * k; ca, sa = math.cos(a), math.sin(a); q = [(6, -2.6), (6, 2.6), (L_ * .55, 3.9), (L_ - 5, 2.6), (L_, -.6), (L_ * .5, -2.9)]
            p.append(sp(ro([(-434 + u_ * ca - v_ * sa, -109 + u_ * sa + v_ * ca) for u_, v_ in q], 1.2), s, 52, 3.4 - .45 * k, G if k % 2 == 0 else S, .7)); p.append(ln([(-434 + 10 * ca, -109 + 10 * sa), (-434 + (L_ - 8) * ca, -109 + (L_ - 8) * sa)], s, 55.4 - .45 * k, .4, K, 4))
        p.append(sp(ngon(-434, -108, 9, 8, math.pi / 8), s, 52, 3.4, G, 1.2)); p.append(sp(ngon(-434, -108, 5.4, 8, math.pi / 8), s, 55, 1.2, K, .6))
        p.append(sp(rr(-534, -132, -526, -100, 2), s, 52, 2.2, K, .8)); p += [sp(rr(-533, -106 - 6 * k, -527, -102.5 - 6 * k, 1), s, 54, 1.2, G, .4) for k in range(5)]
        p += [sp(ro([(-444, -175), (-436, -146), (-425, -146), (-425, -175)], 2), s, 52, 2.4, K, .8)] + [ln([(-439 + 4 * k, -172), (-435 + 4 * k, -160)], s, 54.5, .5, G) for k in range(3)]
        for x, z in ((-430, -151), (-531, -168), (-531, -140)): p += bolt_(x, z, s, 53.4, 2.2, G, D)
        p.append(hull([[(x, s * y, z) for y, z in ((30, -84), (30, -92), (50, -92), (54, -86), (52, -70), (47.5, -66), (47.5, -84))] for x in (-536, -421)], K, .8)); p.append(ln([(-536, -72), (-421, -72)], s, 51.4, .8, G)); p += bolt_(-528, -80, s, 53, 2.2, G, D); p += bolt_(-429, -80, s, 53, 2.2, G, D)
        RDD.append(txt('PULSE DRUM', 40.0, -478, -81.5, s, 53.6)); p += latch(-524, -188 + 2, s, 52, D, G, 1, 1) if False else []
    p.append(c)
    for a, b in ((x0, x0 + 9), (x1 - 9, x1)): p.append(hol(collar(a, b, C, K, 2.6, .4), C, 9)); q = (a + b) / 2; p.append(hol(collar(q - 2, q + 2, (56.2, -83.8, -209.2, 25, 36), G, 1.0, .2), C, 6))
    p.append(collar(x0 - 2, x0 + 1, ind(C, 5), D, 1, .3)); p += plate_holes(x1 - 1.5, x1 + 1.6, ind(C, 5), CELLS, 20, K, G)
    for y, z in CELLS: p += gren(x0 + 4, x1 - 1, y, z, 22, M['steel'], M['body'], M['gold'], 26, .32)
    p.append(xl([(x0 + 2, 0), (x0 + 2, 6), (x1 - 2, 6), (x1 - 2, 0)], 0, -143.5, D, 10))
    p.append(bx([(-532, (18, -204, -214, 1, 6)), (-425, (18, -204, -214, 1, 6))], K, .6)); p += [bx([(-524 + 19 * k, (20, -205, -216, 1, 6)), (-517 + 19 * k, (20, -205, -216, 1, 6))], G, .4) for k in range(5)]
    p.append(bx([(-536, (28, -80, -90, 2, 1)), (-421, (28, -80, -90, 2, 1))], D, .4))
    for y, z in ((0, -95), (0, -199), (0, -132), (0, -160)): p.append(xbolt(x1 + 1.6, 1, y, z, 3, G))
    return join('Drum', [q for q in p if q])
