# KABLEW: blue collars, dark cage, six blue-nosed shells behind three windows a side, stepped lock bracket, cyan seams, blue hose on the skid (ref).
RD_GLOW = 'GlowSeams'; CELLS = [(y, z) for z in (-1, -38, -75) for y in (-23, 23)]
def build_drum():
    B, D, A, S, N = M['body'], M['gm'], M['an'], M['bare'], M['rub']; W = (48, 33, -111, 17, 21); C = (52, 36, -114, 18, 22); p = []
    c = cage(-441, -316, W, 6, D)
    for s in (1, -1):
        for z in (-1, -38, -75): w = rr(-420, z - 13, -336, z + 13, 5, 2); win(c, w, s, 48, 12); p.append(rim(w, s, 48.1, .7, S))
        L = ro([(-428, 14), (-404, 14), (-397, 7), (-397, -17), (-384, -26), (-384, -52), (-397, -61), (-397, -86), (-404, -92), (-428, -92)], 3)
        p += [sp(L, s, 48, 5.0, D, 1.4), sp(ro([(-424, -22), (-402, -22), (-392, -29), (-392, -48), (-402, -55), (-424, -55)], 2), s, 52.8, 1.6, A), rim(L, s, 51.6, .45, S)]
        for z in (4, -82): p += bolt_(-416, z, s, 53, 3.0, S, D)
        p += slats(-420, -404, -50, -27, 4, s, 54.2, .9, D); p += latch(-332, -100 + 6, s, 48, D, B, 18, 9)
        p += [sp(rr(-376, z - 2.6, -340, z + 2.6, 1.2), s, 48, 1.4, A, .5) for z in (-19.5, -56.5)]
    p.append(c)
    for a, b in ((-444, -428), (-336, -316)):                           # blue end collars with a milled groove
        m = (a + b) / 2; p.append(hol(bx([(a, ind(C, 2.4)), (a + 2.4, C), (m - 2, C), (m - 1.2, ind(C, 1.4)), (m + 1.2, ind(C, 1.4)), (m + 2, C), (b - 2.4, C), (b, ind(C, 2.4))], B, .35), C, 9))
    p += plate_holes(-317, -314.5, ind(C, 5), CELLS, 14.5, D, S)
    for y, z in ((0, 24), (0, -102), (40, 12), (-40, 12), (40, -90), (-40, -90)): p.append(xbolt(-315, 1, y, z, 3, S))
    for s in (1, -1): p.append(hull([[(x, y, z) for y, z in ((s * 32, 38), (s * 36, 38.2), (s * 53.2, 21), (s * 53.2, 17), (s * 50, 17))] for x in (-425, -336)], A, .4) if False else bx([(-424, (3.2, 3.2, -3.2, 1.2, 1.2)), (-337, (3.2, 3.2, -3.2, 1.2, 1.2))], A, 0, 0))
    for s, o in zip((1, -1), p[-2:]):                                    # rails lying on the top chamfers
        for v in o.data.vertices: v.co.y += s * 40; v.co.z += 25.5
    p += [bx([(-420 + 13 * k, (15, 35.5, 30, 2, 1)), (-413 + 13 * k, (15, 35.5, 30, 2, 1))], A) for k in range(7)]
    p.append(bx([(-430, (20, -110, -119, 1, 5)), (-424, (24, -110, -121, 1, 6)), (-334, (24, -110, -121, 1, 6)), (-326, (18, -110, -118, 1, 4))], D, .4))
    for s in (1, -1): p.append(tb([(-436, s * 40, -104), (-428, s * 34, -113), (-412, s * 29.5, -117), (-350, s * 29.5, -117), (-336, s * 34, -113), (-326, s * 41, -104)], 2.6, B, 8)); p += [tb([(x - 2.5, s * 29.5, -117), (x + 2.5, s * 29.5, -117)], 3.5, D, 8) for x in (-400, -362)]
    return join('Drum', p)
def build_rounds():
    p = []
    for y, z in CELLS: p += gren(-438, -319, y, z, 16.2, M['steel'], M['round'], M['bare'], 22, .34)
    p.append(xl([(-438, 0), (-438, 8), (-317, 8), (-317, 0)], 0, -38, M['an'], 12)); return join('Ammo', p)
def build_glow():
    g = []; c = M['cyan']
    for s in (1, -1):
        g += [ln([(-385.2, -29), (-385.2, -49)], s, 53.6, 1.1, c), ln([(-436, 12), (-436, -26)], s, 51.4, 1.0, c), ln([(-436, -50), (-436, -86)], s, 51.4, 1.0, c), ln([(-323, 10), (-323, -34)], s, 51.4, 1.0, c), ln([(-398.6, 10), (-398.6, -14)], s, 53.6, .8, c), ln([(-398.6, -64), (-398.6, -84)], s, 53.6, .8, c)]
        g.append(tb([(-323, s * 50.6, 19), (-323, s * 37, 33.4)], 1.0, c))
    return join('GlowSeams', g)
