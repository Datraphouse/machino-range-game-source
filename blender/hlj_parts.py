# HALLELUJAH v2 parts (exec'd by build_hlj.py). Traced on refs/myth/hlj_rect2x.png: the 3/4 ref flattened with a homography (hlj_rect.py) so
# every barrel line is level. Coordinates are near-side-plane px; parts nearer the centre line are shifted right by ~1.5 px per mm of depth.
# Brass shield muzzle + slotted sleeve; arched engraved collar; round top barrel with lit windows; steel side walls with a big recess whose
# floor is pierced by glyph channels rimmed in gold; rising shoulder with acanthus; eight-window cylinder with zig-zag fire channels; two-facet
# engraved cheek shields; gear train in the rear frame; gold hammer; open gold trigger; bone grip with steel strap + crest panel; halo sight.
# Moving: Trigger, SpinCore (cylinder), RecoilBolt (hammer).
exec(open(os.path.join(_d, 'spd_parts.py'), encoding='utf8').read().split('\ndef build_muzzle')[0].replace("'BV = 272'", "'BV = 335'"))
_pt0 = _ptube
def _ptube(ws, r, m, sides=4, name='ln'):                          # engraving strokes end in a point; thin ones are three-sided
    o = _pt0(ws, r, m, 3 if r <= 0.5 else sides, name)
    if o is None or (ws[0] - ws[-1]).length < 1e-2: return o
    for e in (ws[0], ws[-1]):
        for v in o.data.vertices:
            if (v.co - e).length < r * 2.1 + 0.01: v.co = e + (v.co - e) * 0.28
    return o
_rd0 = _rdp
def _rdp(p, eps): return _rd0(p, max(eps, 0.19))
HB = 24.0                                                          # side-wall half-width
CV, CR = 348, 28.0                                                 # cylinder axis (px) / radius (mm)
C0U, C1U = 893, 1032
GP2 = []

def inpoly(p, Q):
    x, y = p; c = False
    for i in range(len(Q)):
        (x1, y1), (x2, y2) = Q[i - 1], Q[i]
        if (y1 > y) != (y2 > y) and x < (x2 - x1) * (y - y1) / (y2 - y1) + x1: c = not c
    return c
def clipl(pts, Q, y, m, r):
    out, cur = [], []
    for p in pts:
        if inpoly(p, Q): cur.append(p)
        else:
            if len(cur) > 2: out.append(line(cur, y, m, r))
            cur = []
    if len(cur) > 2: out.append(line(cur, y, m, r))
    return out
def sh(pts, d): return [(u + d, v) for u, v in pts]
def pcut(ob, pts, y0=-60, y1=60):                                  # plain prism cutter (the stock one collapses on short edges)
    bm = bmesh.new(); H = [P(*q) for q in pts]; A = [bm.verts.new((x, y0, z)) for x, z in H]; B = [bm.verts.new((x, y1, z)) for x, z in H]; n = len(H)
    for k in range(n): bm.faces.new((A[k], A[(k + 1) % n], B[(k + 1) % n], B[k]))
    bm.faces.new(A[::-1]); bm.faces.new(B); bmesh.ops.recalc_face_normals(bm, faces=bm.faces); cut(ob, mk('pc', bm)); return ob
def xprism(name, prof, u0, u1, m=None, bv=0.3):                    # half section [(half-width mm, V px)...] top->bottom, mirrored, run along the bore
    f0 = u0 if callable(u0) else (lambda v: u0); f1 = u1 if callable(u1) else (lambda v: u1)
    full = list(prof) + [(-w, v) for w, v in reversed(prof) if abs(w) > 1e-6]; bm = bmesh.new()
    A = [bm.verts.new((X(f0(v)), w, Z(v))) for w, v in full]; B = [bm.verts.new((X(f1(v)), w, Z(v))) for w, v in full]; n = len(full)
    for k in range(n): bm.faces.new((A[k], A[(k + 1) % n], B[(k + 1) % n], B[k]))
    bm.faces.new(A[::-1]); bm.faces.new(B); bmesh.ops.recalc_face_normals(bm, faces=bm.faces); o = mk(name, bm)
    if bv: bevel(o, bv, 1)
    return mat(o, m) if m else o
def stroke(path, w, n=5):                                          # outline of a round-ended channel along a path (px)
    L, R = [], []
    for i, (u, v) in enumerate(path):
        a, b = path[max(i - 1, 0)], path[min(i + 1, len(path) - 1)]; d = math.hypot(b[0] - a[0], b[1] - a[1]); nx, ny = -(b[1] - a[1]) / d, (b[0] - a[0]) / d
        L.append((u + nx * w, v + ny * w)); R.append((u - nx * w, v - ny * w))
    def cap(p, q, s): t = math.atan2(q[1] - p[1], q[0] - p[0]); return [(q[0] + w * math.cos(t + math.pi / 2 - math.pi * k / n), q[1] + w * math.sin(t + math.pi / 2 - math.pi * k / n)) for k in range(1, n)]
    return L + cap(path[-2], path[-1], 1) + R[::-1] + cap(path[1], path[0], 1)
def tilt(o, f):                                                    # lean a side plate: y += f(u, V) outward
    for w in o.data.vertices:
        s = 1 if w.co.y > 0 else -1; w.co.y += s * f(PX0 - w.co.x / MMPX, BV - w.co.z / MMPX)
    return o
def vine(Pts, Q, y, r, w=0.46, gap=2.1, m=None, d0=1, turns=1.3):     # acanthus vine: spine, alternating volutes, leaf pairs
    m = m or M['gld']; C = cr2(Pts, 10); out = clipl(C, Q, y, m, w); acc = r * gap * 0.6; side = d0; gap *= 0.74; out += clipl([(u + 1.6, v + 1.6) for u, v in C], Q, y, m, w * 0.55)
    for i in range(1, len(C) - 1):
        (a, b), (c, d) = C[i - 1], C[i + 1]; L = math.hypot(c - a, d - b) or 1; tx, ty = (c - a) / L, (d - b) / L; acc += math.hypot(C[i][0] - a, C[i][1] - b)
        if acc < r * gap: continue
        acc = 0; nx, ny = -ty * side, tx * side; cu, cv = C[i][0] + nx * r + tx * r * 0.5, C[i][1] + ny * r + ty * r * 0.5
        a0 = math.atan2(C[i][1] - cv, C[i][0] - cu); V_ = curl(cu, cv, r, a0, side, turns)
        out += clipl(V_, Q, y, m, w); out += clipl(curl(cu, cv, r * 0.76, a0, side, 0.6), Q, y, m, w * 0.6); out += clipl(curl(cu, cv, r * 1.22, a0 + side * .5, side, 0.3), Q, y, m, w * 0.7)
        for k, q in ((1.1, 1.3),):                       # leaf blades thrown off the outside of each volute
            e = a0 + side * 6.2832 * 0.3 * k; s0 = (cu + r * math.cos(e), cv + r * math.sin(e)); s2 = (cu + r * (1 + 0.75 * q) * math.cos(e + side * 0.75), cv + r * (1 + 0.75 * q) * math.sin(e + side * 0.75)); s1 = (cu + r * 1.35 * math.cos(e + side * 0.15), cv + r * 1.35 * math.sin(e + side * 0.15))
            out += clipl(cr2([s0, s1, s2], 5), Q, y, m, w * 0.85)
        side = -side
    return out
def strokes(L, y, m): return [line(cr2(p, 6), y, m, w) for p, w in L]

def build_muzzle():
    S_ = [(0, 275), (9, 278.5), (15, 288), (18, 305), (21, 335), (24.4, 362), (25, 382), (23, 402), (17, 420), (9, 434), (0, 445)]
    S_ = cr2(S_, 3); O_ = [(0, 286), (6, 289), (10, 298), (13, 325), (16, 352), (16.4, 366), (9, 377), (0, 383)]
    O_ = cr2(O_, 3)
    f = xprism('Muzzle', S_, 248, 258); cut(f, xprism('o', O_, 240, 270, bv=0)); p = [mat(bevel(f, 0.9, 1), M['gld'])]
    rim = xprism('rm', [(w * 1.05, 360 + (v - 360) * 1.03) for w, v in S_], 252, 262); cut(rim, xprism('o', O_, 240, 270, bv=0)); p.append(mat(bevel(rim, 0.5, 1), M['gld']))
    tb = lambda pts, r, m: p.append(mat(tube_path('cr', [Vector((X(u), y, Z(v))) for y, v in pts for u in (247.2,)], r, m, 6), m))
    for k in range(3):                                             # crescent folds + drip studs on the lower shield
        tb(cr2([(-17.5 - k, 366 + k * 7), (-9, 384 + k * 5.5), (0, 390 + k * 5.5), (9, 384 + k * 5.5), (17.5 + k, 366 + k * 7)], 6), 0.75 - k * 0.15, M['gld'] if k != 1 else M['brd'])
    for y, v, r in ((0, 424, 2.0), (-9.5, 413, 1.7), (9.5, 413, 1.7), (-17, 395, 1.5), (17, 395, 1.5)):
        o = blob('st', 248, v, y, 1.3, r, r * 1.5, M['brd'], 10); p.append(o)
    SL = [(0, 281), (8, 283), (14, 291), (17, 306), (19.5, 340), (21, 375), (20, 396), (12, 405), (0, 408)]; SI = [(w * 0.84, 345 + (v - 345) * 0.88) for w, v in SL]
    s = xprism('sl', SL, 257, 300); cut(s, xprism('si', SI, 240, 310, bv=0)); pcut(s, [(262, 331), (266, 329), (271, 332), (280, 365), (279, 373), (274, 374), (270, 370), (263, 344)]); p.append(mat(bevel(s, 0.4, 1), M['gld']))
    p.append(xprism('bk', [(w * 1.02, v) for w, v in SI], 292, 299, M['drk'], 0))
    p.append(mat(bevel(lat('bl', [(270, 7.0), (270, 10.2), (296, 10.2), (296, 0), (288, 0), (288, 7.0)], 28), 0.3, 1), M['gun2']))
    for q in (1, -1):
        GP.append(slab('gs', [(263, 335), (270, 335), (278, 366), (271, 366)], 0.8, 0.3, M['vg'], 1, q * 14.6)); p.append(loopl([(261, 330), (266, 327), (272, 331), (282, 365), (281, 375), (274, 376), (269, 371), (261, 345)], q * 20, M['gld'], 0.55))
    GP.append(mat(lat('hb', [(287, 0), (287, 6.8), (286, 6.8), (286, 0)], 20), M['cy']))
    return J('Muzzle', p)

POCK = [(320, 314), (326, 309), (505, 308), (525, 317), (545, 330), (565, 334), (600, 333), (640, 318), (665, 309), (690, 309), (705, 318), (766, 368), (763, 377), (480, 377), (455, 371), (380, 349), (368, 354), (346, 377), (328, 377), (320, 366)]
GLY = [([(327, 326), (342, 326), (349, 333)], 3.2), ([(324, 342), (331, 348), (339, 356)], 3.2), ([(369, 328), (425, 328), (437, 334), (455, 354)], 3.6), ([(400, 330), (400, 337)], 5.0), ([(464, 337), (465, 329), (474, 326), (497, 326), (505, 332), (506, 339)], 3.6),
       ([(501, 345), (507, 372)], 3.0), ([(549, 350), (553, 363), (623, 363), (628, 352)], 4.2), ([(605, 333), (628, 333)], 2.6), ([(667, 340), (669, 331), (676, 328), (700, 328)], 3.2), ([(684, 350), (714, 351)], 2.8)]
DOT = [(349, 335, 6.0), (339, 357, 6.4), (464, 337, 6.4), (533, 338, 6.6), (566, 341, 6.0), (601, 341, 6.2), (623, 353, 6.0), (668, 341, 6.6), (714, 351, 6.6)]
BAND = [(492, 291), (615, 291), (640, 283), (700, 255), (708, 300), (700, 310), (684, 303), (664, 303), (640, 313), (600, 327), (562, 328), (545, 323), (508, 302), (492, 301)]
LOWP = [(304, 388), (312, 352), (320, 378), (330, 386), (348, 385), (372, 357), (382, 355), (455, 377), (480, 383), (512, 384), (514, 389), (440, 391), (304, 391)]

def union_px(shapes, sc=2.0):                                       # polygon union: rasterise, follow the boundary, simplify
    us = [u for Q in shapes for u, v in Q]; vs = [v for Q in shapes for u, v in Q]; u0, v0 = min(us) - 3, min(vs) - 3; W, H = int((max(us) - u0 + 3) * sc), int((max(vs) - v0 + 3) * sc)
    g = [[any(inpoly((u0 + (i + .5) / sc, v0 + (j + .5) / sc), Q) for Q in shapes) for i in range(W)] for j in range(H)]
    nx = {}
    for j in range(H):
        for i in range(W):
            if not g[j][i]: continue
            if j == 0 or not g[j - 1][i]: nx[(i, j)] = (i + 1, j)
            if i == W - 1 or not g[j][i + 1]: nx[(i + 1, j)] = (i + 1, j + 1)
            if j == H - 1 or not g[j + 1][i]: nx[(i + 1, j + 1)] = (i, j + 1)
            if i == 0 or not g[j][i - 1]: nx[(i, j + 1)] = (i, j)
    out = []
    while nx:
        a = next(iter(nx)); L = []; p = a
        while p in nx: q = nx.pop(p); L.append(p); p = q
        n = len(L); S = [(sum(L[(k + d) % n][0] for d in range(-3, 4)) / 7, sum(L[(k + d) % n][1] for d in range(-3, 4)) / 7) for k in range(n)]
        V_ = _rdp([Vector((x, 0, y)) for x, y in S] + [Vector((S[0][0], 0, S[0][1]))], 0.28 * sc)
        if len(V_) > 4: out.append([(u0 + w.x / sc, v0 + w.z / sc) for w in V_[:-1]])
    return out
CHAN = [[0], [1, 'd1'], [2, 3], [4, 5], [6], [7], [8], [9]]
def csm(pts, n=4):                                                 # closed smooth curve through the points
    N = len(pts); out = []
    for i in range(N):
        a, b, c, d = pts[i - 1], pts[i], pts[(i + 1) % N], pts[(i + 2) % N]
        for k in range(n): t = k / n; out.append(tuple(0.5 * (2 * b[j] + (c[j] - a[j]) * t + (2 * a[j] - 5 * b[j] + 4 * c[j] - d[j]) * t * t + (3 * b[j] - a[j] - 3 * c[j] + d[j]) * t ** 3) for j in (0, 1)))
    return out

def build_body():
    b = tprism('Receiver', [P(*q) for q in [(306, 285), (615, 285), (638, 277), (752, 227), (800, 221), (848, 224), (850, 250), (824, 356), (812, 413), (306, 413)]], HB, top=3.2, bot=8.0, ends=1.0)
    pcut(b, POCK); pcut(b, [(636, 262), (758, 208), (758, 233), (644, 284)], -14, 14); bevel(b, 0.7, 1); p = [mat(b, M['stl'])]
    p.append(slab('core', [(316, 300), (690, 300), (780, 380), (316, 384)], HB - 10, 1.0, M['drk'], 1)); p.append(slab('trf', [(640, 287), (756, 235), (756, 262), (640, 300)], 14.2, 0.5, M['gun2'], 1))
    # collar: arched band round the front, hollow
    A_ = [(0, 248), (8, 249.5), (15, 255), (20, 265), (23.6, 280), (24.8, 300), (24.8, 392), (17, 413), (0, 413)]; I_ = [(0, 259), (7, 260.5), (13, 266), (17.5, 277), (20.4, 294), (20.6, 388), (14.5, 404), (0, 404)]
    c = xprism('col', A_, lambda v: 284 + (v - 250) * 0.085, lambda v: 309 + min(35, max(0, v - 250)) * 0.36); cut(c, xprism('ci', I_, 270, 301, bv=0)); p.append(mat(bevel(c, 0.7, 1), M['stl']))
    p.append(xprism('cb', [(w * 1.01, v) for w, v in I_], 299, 303, M['drk'], 0))
    # round top barrel with lit windows
    TV = 299; t = mat(bevel(lat('tube', [(300, 0), (300, 17.6), (735, 17.6), (735, 0)], 40, TV), 0.3, 1), M['stl']); cut(t, lat('ti', [(316, 0), (316, 15.4), (640, 15.4), (640, 0)], 32, TV))
    W = []
    for u0 in (348, 505):
        for s in (1, -1):
            w = _flat_prism('w', PP([(u0, TV - 15), (u0 + 70, TV - 15), (u0 + 84, TV - 12), (u0 + 87, TV - 5), (u0 + 80, TV), (u0 + 74, TV + 2), (u0 + 70, TV + 12), (u0 + 8, TV + 12)]), 'Y', 8.0, 40.0); W.append(rotX(w, s * 0.0 + (math.radians(48) if s > 0 else math.radians(132)), Z(TV)))
            R = [(u0 - 2, TV - 17), (u0 + 70, TV - 17), (u0 + 86, TV - 14), (u0 + 90, TV - 5), (u0 + 82, TV + 2), (u0 + 76, TV + 4), (u0 + 72, TV + 14), (u0 + 6, TV + 14)]
            a = math.radians(48) if s > 0 else math.radians(132); pts = []
            for (x0, v0), (x1, v1) in zip(R, R[1:] + R[:1]):
                for k in range(5):
                    q = k / 5; th = a + ((TV - (v0 + (v1 - v0) * q)) * MMPX) / 17.6; pts.append(Vector((X(x0 + (x1 - x0) * q), 17.7 * math.cos(th), Z(TV) + 17.7 * math.sin(th))))
            p.append(_ptube(pts + [pts[0]], 0.5, M['gld']))
    for w in W: cut(t, w)
    p.append(t); GP.append(mat(lat('hot', [(326, 0), (326, 13.2), (630, 13.2), (630, 0)], 28, TV), M['cy']))
    for k in range(4): th = math.radians(40 + k * 33.3); GP2.append(mat(tube_path('hr', [Vector((X(u), 12.4 * math.cos(th), Z(TV) + 12.4 * math.sin(th))) for u in (330, 420, 520, 625)], 2.1, M['tp'], 6), M['tp']))
    for u in (438, 598): p.append(mat(lat('cr', [(u, 13.0), (u, 15.6), (u + 26, 15.6), (u + 26, 13.0), (u, 13.0)], 28, TV), M['brd']))
    HOLES = union_px([stroke(q, w) for q, w in GLY] + [circ(u, v, r, 18) for u, v, r in DOT]); print('HOLES', len(HOLES), sum(len(h) for h in HOLES))
    for s in (1, -1):
        # recess floor pierced by gold-rimmed channels
        fl = slab('fl', [(316, 304), (690, 304), (770, 366), (770, 381), (316, 381)], 2.0, 0.2, M['lac2'], 1, s * (HB - 6.5)); p.append(fl); yy = s * (HB - 4.6)
        for Q in HOLES: pcut(fl, Q, 10 if s > 0 else -40, 40 if s > 0 else -10); p.append(_ptube([V3(u, v, s * (HB - 4.4)) for u, v in Q + [Q[0]]], 0.5, M['gld']))
        GP.append(slab('gl', [(322, 318), (700, 318), (726, 346), (726, 360), (640, 374), (324, 374)], 0.6, 0.2, M['cy'], 1, s * (HB - 10.2)))
        for q, w in (([(369, 328), (400, 328)], 1), ([(553, 364), (575, 364)], 1), ([(686, 350), (706, 350)], 1), ([(326, 343), (338, 355)], 1), ([(501, 345), (505, 360)], .8), ([(330, 326), (346, 328)], .8), ([(668, 338), (676, 329), (690, 328)], .8), ([(610, 333), (624, 333)], .7)): GP2.append(tube(cr2(q, 4), s * (HB - 9.2), M['tp'], w))
        for q, w in (([(438, 336), (456, 354), (472, 362), (500, 363), (549, 362)], 1.1), ([(546, 326), (552, 340), (558, 356), (566, 358), (612, 358), (622, 350)], 0.9), ([(664, 313), (650, 333), (633, 352)], 0.9), ([(628, 322), (641, 338)], 0.8), ([(633, 354), (700, 355)], 0.35), ([(502, 340), (503, 352), (508, 372)], 0.9), ([(672, 326), (706, 326)], 0.7), ([(576, 341), (594, 341)], 0.5), ([(608, 338), (626, 338), (632, 346)], 0.6)): p.append(tube(cr2(q, 5), yy + s * 0.5, M['gld'], w))
        y = s * HB; G = M['gld']
        # upper vine band on a darkened ground
        p.append(line([(474, 296), (492, 291), (615, 291), (640, 283), (757, 228), (816, 226), (832, 233), (866, 232), (906, 249)], y, G, 0.55)); p.append(line(cr2([(488, 302), (508, 303), (545, 325), (562, 329), (600, 328), (640, 314), (664, 304), (684, 304), (706, 318), (745, 345), (762, 351), (776, 347)], 5), y, G, 0.55))
        p += vine([(496, 297), (520, 300), (545, 312), (575, 318), (600, 312), (630, 298), (660, 288), (690, 282), (704, 300)], inset(BAND, 1.2), y, 8.0, 0.55, 1.9); p += vine([(540, 296), (580, 298), (612, 298), (650, 284), (690, 268)], inset(BAND, 1.2), y, 6.0, 0.45, 2.0, d0=-1)
        p += strokes([([(474, 296), (480, 292), (486, 298), (480, 300)], .4), ([(486, 294), (494, 299)], .35)], y, G)
        # acanthus bloom on the shoulder
        p += strokes([([(738, 263), (729, 254), (716, 260), (707, 280), (708, 304), (721, 322), (744, 331)], 1.15), ([(731, 262), (722, 262), (714, 276), (714, 297), (724, 313), (741, 320)], 0.85), ([(726, 270), (720, 280), (721, 298), (732, 310)], 0.6), ([(729, 272), (723, 268), (718, 274)], 0.5),
                      ([(716, 252), (734, 241), (755, 238), (776, 245), (793, 260), (797, 274)], 1.15), ([(728, 250), (748, 243), (765, 248), (778, 262), (775, 278)], 0.95), ([(740, 250), (756, 250), (765, 260), (757, 273)], 0.85), ([(770, 240), (790, 246), (808, 260), (803, 270)], 0.9), ([(784, 238), (804, 248), (823, 257), (816, 264)], 0.75), ([(745, 238), (770, 234), (800, 232)], 0.6),
                      ([(704, 296), (716, 320), (734, 341), (752, 350), (767, 351), (773, 338), (761, 325), (747, 322)], 0.95), ([(744, 318), (762, 322), (776, 334), (783, 344)], 0.8), ([(728, 334), (744, 342), (756, 340)], 0.7), ([(745, 310), (752, 296), (764, 300), (752, 302)], 0.65), ([(700, 290), (706, 312), (718, 328)], 0.6),
                      ([(690, 272), (684, 264), (690, 262)], 0.4), ([(692, 290), (684, 288), (690, 284)], 0.4), ([(776, 352), (780, 362), (774, 377), (784, 387), (793, 378), (785, 363)], 0.6), ([(780, 356), (770, 358), (776, 352)], 0.45)], y, G)
        p += [line(curl(736, 299, 8.5, 1.2, 1), y, G, 0.75), line(curl(752, 333, 7.5, 2.6, -1), y, G, 0.65), PL(circ(783, 377, 3.0, 12), s, HB, G, 0.6, 0.2)]
        # top vine running into the beak
        BK = [(806, 222), (866, 230), (908, 249), (899, 272), (886, 277), (862, 257), (848, 251), (826, 254)]; bp = slab('bk', BK, 1.6, 0.9, M['stl'], 4, s * (HB + 0.2)); p.append(bp); yb = s * (HB + 1.8); BI = inset(BK, 2.2)
        p.append(loopl(inset(BK, 1.6), yb, G, 0.55)); p += vine([(800, 236), (825, 236), (850, 243), (870, 244), (888, 258), (893, 268)], BI, yb, 7.0, 0.55, 1.7)
        p += strokes([([(790, 232), (808, 228), (820, 234), (816, 246), (804, 244)], .65), ([(796, 250), (812, 256), (826, 250)], .6), ([(806, 262), (818, 262), (826, 256)], .5)], y, G)
        # lower scroll along the recess edge + collar tracery
        p.append(PL(LOWP, s, HB - 0.75, M['lac2'], 0.9, 0.2)); p.append(line(cr2([(313, 320), (312, 350), (320, 378), (332, 385), (350, 384), (373, 356), (383, 354), (455, 376), (480, 382), (511, 384), (516, 389)], 5), y, G, 0.55))
        p += vine([(308, 384), (340, 389), (364, 380), (384, 368), (412, 376), (445, 384), (490, 387)], inset(LOWP, .8), y, 6.5, 0.5, 1.8); p += vine([(372, 364), (395, 364), (430, 378), (460, 384)], inset(LOWP, .8), y, 4.5, 0.4, 2.0, d0=-1)
        CQ = [(290, 262), (312, 262), (317, 285), (323, 300), (314, 316), (312, 388), (301, 388), (292, 320)]
        p.append(line(cr2([(310, 258), (314, 280), (323, 300), (314, 316), (312, 350)], 6), y, G, 0.55)); p.append(line([(288, 266), (293, 310), (302, 388)], y, G, 0.4)); p += vine([(298, 268), (304, 290), (303, 318), (306, 345), (305, 375), (308, 386)], inset(CQ, 1), y, 6.0, 0.5, 1.5)
        for k in range(3):                                          # tracery running over the arch
            th = [math.radians(a) for a in range(14, 80, 6)]; p.append(_ptube([Vector((X(292 + k * 7 + 2.5 * math.sin(a * 9 + k)), 24.2 * math.cos(a) if a < .7 else 24.4 * math.cos(a), 0)) for a in th], 0.4, G)) if False else None
        # inner engraved plate in front of the cylinder
        IP = [(852, 276), (858, 300), (862, 345), (856, 366), (842, 369), (830, 358), (827, 340)]; p.append(slab('ip', [(846, 268), (866, 272), (872, 372), (836, 380), (820, 352)], 2.0, 0.5, M['gun2'], 4, s * (HB - 6))); yi = s * (HB - 4)
        p.append(loopl(IP, yi, G, 0.5)); p += vine([(848, 284), (846, 310), (842, 335), (840, 362)], inset(IP, .8), yi, 6.5, 0.5, 1.5)
        p.append(PL(circ(811, 336, 7, 18), s, HB, M['gun2'], 0.7, 0.3)); p += dscrews([(811, 336)], s, HB + 0.5, 2.0, M['gun2'], 0.6)
    p.append(slab('hf', [(822, 250), (C0U - 1, 250), (C0U - 1, 292), (822, 292)], 15.0, 1.0, M['gun2'], 1))
    p.append(mat(bevel(plathe('hub', [(X(826), 0), (X(826), 19), (X(846), 25.0), (X(C0U - 2), 25.0), (X(C0U - 2), 0)], 40, Z(CV)), 0.3, 1), M['gun2']))
    for s in (1, -1):
        for a in (20, -22): q = math.radians(a); o = blob('cm', 874, CV, 0, 4.6, 1.2, 5.2, M['brd'], 14); g_ = blob('cg', 874, CV, 0, 3.4, 1.5, 4.0, M['vg'], 14); h_ = blob('ch', 876, CV, 0, 2.0, 1.8, 2.8, M['tp'], 12); [x.data.transform(Matrix.Translation((0, 0, Z(CV))) @ Matrix.Rotation(q, 4, 'X') @ Matrix.Translation((0, 25.0, -Z(CV)))) for x in (o, g_, h_)]; [x.data.transform(Matrix.Scale(s, 4, Vector((0, 1, 0)))) for x in (o, g_, h_)]; [x.data.flip_normals() for x in (o, g_, h_) if s < 0]; p.append(o); GP.append(g_); GP2.append(h_)
    # engraving on the shoulder's top channel (laid on the sloping floor)
    sl = lambda u: 286.2 - (u - 640) * 0.448
    for q in (1, -1):
        for a, w in ((11.5, .5), (4.0, .35)): p.append(mat(tube_path('tl', [Vector((X(u), q * a, Z(sl(u)) + 0.2)) for u in (646, 700, 748)], w, M['gld'], 5), M['gld']))
        for j in range(5):
            C = curl(0, 0, 5.4, -1.57 * q, q, 1.3); p.append(mat(tube_path('tc', [Vector((X(660 + j * 19 + a), q * 7.6 + b * 0.5, Z(sl(660 + j * 19 + a)) + 0.2)) for a, b in C], .42, M['gld'], 5), M['gld']))
    return J('Receiver', snap2(p))

def build_top():                                                   # strap over the cylinder, sight wedge, vents, under-frame
    p = [mat(bevel(tprism('Upper', [P(*q) for q in [(800, 221), (1000, 225), (1006, 236), (1008, 253), (800, 253)]], 23.0, top=3.0, bot=1.5, ends=1.5), 0.4, 1), M['stl']), slab('lr', [(846, 250), (1003, 250), (1003, 268), (846, 268)], 16.5, 1.5, M['gun2'], 1)]
    p.append(slab('wd', [(786, 214), (945, 203), (1004, 208), (1012, 230), (786, 230)], 12.5, 3.2, M['gun2'], 2)); p.append(slab('wd2', [(800, 219), (1006, 214), (1010, 228), (800, 228)], 17.0, 3.0, M['lac2'], 1))
    for s in (1, -1):
        VQ = [(946, 230), (986, 230), (994, 239), (990, 247), (952, 247)]; p.append(PL(VQ, s, 22.6, M['drk'], 0.7, 0.2)); p.append(loopl(VQ, s * 23.2, M['gld'], 0.5))
        for k in range(6): p.append(slab('vr', [(949 + k * 5.6, 231), (952 + k * 5.6, 231), (957 + k * 5.6, 246), (954 + k * 5.6, 246)], 0.8, 0.25, M['gld'], .3, s * 23.5))
        p.append(PL(ell(986, 238.5, 5.2, 7.2, 16), s, 23.0, M['brd'], 0.9, 0.3)); p.append(line([(832, 250), (1004, 250)], s * 23, M['drk'], 0.35))
    p.append(slab('uf', [(735, 408), (772, 446), (800, 449), (850, 464), (864, 440), (850, 405)], 15.0, 3.0, M['brd'], 3)); p.append(slab('lb', [(846, 423), (1052, 421), (1062, 440), (1000, 451), (905, 467), (860, 470), (846, 458)], 19.0, 3.5, M['gun2'], 3))
    for s in (1, -1):
        UQ = [(745, 412), (776, 443), (800, 446), (845, 458), (846, 412)]; p.append(loopl(inset(UQ, 1), s * 15, M['gld'], .45)); p += vine([(750, 414), (775, 428), (805, 430), (842, 445)], inset(UQ, 1.5), s * 15, 8, .55, 1.7)
        p.append(line([(905, 462), (1000, 446), (1056, 436)], s * 19, M['stl'], 0.4))
    # rear notch + gold post + halo reticle
    p.append(slab('rs', [(952, 203), (958, 198), (968, 202), (1000, 204), (1004, 198), (1014, 199), (1018, 212), (952, 211)], 9.0, 0.9, M['drk'], 1))
    for q in (1, -1): p.append(slab('rw', [(996, 206), (1000, 193), (1010, 193), (1016, 206)], 2.4, .6, M['drk'], 1, q * 7.0))
    p.append(slab('gp', [(968, 204), (970, 196), (982, 195), (986, 204)], 3.2, 0.8, M['gld'], 1))
    R = 8.6; zc = Z(181)
    GP2.append(mat(tube_path('halo', [Vector((X(992), R * math.cos(a), zc + R * math.sin(a))) for a in [2 * math.pi * k / 40 for k in range(41)]], 0.28, M['tp'], 5), M['tp']))
    for a, b in (((-R - 1.4, 0), (-2.0, 0)), ((2.0, 0), (R + 1.4, 0)), ((0, -R + .6), (0, -2.0)), ((0, 2.0), (0, R + 1.4))): GP2.append(mat(tube_path('hc', [Vector((X(992), a[0], zc + a[1])), Vector((X(992), b[0], zc + b[1]))], 0.2, M['tp'], 4), M['tp']))
    GP2.append(mat(tube_path('hs', [Vector((X(992), 0, Z(203))), Vector((X(992), 0, zc - R))], 0.35, M['tp'], 5), M['tp']))
    return J('Upper', snap2(p))

def build_cheek():                                                 # two-facet engraved shields over the cylinder
    A = [(801, 352), (812, 351), (836, 377), (850, 380), (862, 373), (876, 349), (890, 343), (906, 343), (906, 392), (868, 466), (852, 468), (838, 450), (820, 406), (801, 368)]; B = [(906, 343), (931, 342), (960, 382), (957, 398), (940, 440), (900, 458), (868, 466), (906, 392)]
    fa = lambda u, v: 5.0 + 3.0 * min(1, max(0, (u - 800) / 106)); fb = lambda u, v: 8.0 - 3.4 * max(0, (u - 906 + (v - 392) * (0.5 if v > 392 else 0)) / 54); p = []
    for s in (1, -1):
        for Q, f, n in ((A, fa, 'CheekA'), (B, fb, 'CheekB')):
            o = tilt(slab(n, Q, 2.6, 1.0, M['stl'], 1.2, s * 24.2), f); p.append(o); k = tilt(slab('in', inset(Q, 3.2), 0.5, 0.2, M['lac2'], 1.2, s * 26.9), f); p.append(k)
        yy = s * 33; G = M['gld']; a, b = inset(A, 3.6), inset(B, 3.6); p += [loopl(inset(A, 3.4), yy, G, .65), loopl(inset(B, 3.4), yy, G, .65)]
        p += vine([(812, 362), (834, 388), (862, 392), (890, 372), (896, 352)], a, yy, 10, .7, 1.45); p += vine([(838, 398), (850, 420), (866, 436), (862, 458)], a, yy, 10, .7, 1.4, d0=-1); p += vine([(880, 366), (884, 395), (868, 425), (856, 450)], a, yy, 8, .6, 1.6); p += vine([(822, 378), (832, 404), (844, 436)], a, yy, 6, .5, 1.6)
        p += vine([(914, 350), (928, 372), (934, 400), (920, 430), (892, 452)], b, yy, 10, .7, 1.45); p += vine([(946, 372), (948, 396), (936, 426), (910, 448)], b, yy, 7, .55, 1.6, d0=-1); p += vine([(912, 396), (900, 424), (884, 450)], b, yy, 7, .5, 1.6)
        p.append(tube([(906, 345), (906, 392), (869, 465)], s * 34.1, M['stl'], 1.0)); p.append(tube([(800, 352), (810, 350), (836, 377), (850, 380), (863, 373), (877, 348), (891, 342), (931, 341)], s * 31.0, M['stl'], 0.9) if False else None)
        p.append(slab('cs', [(815, 360), (900, 360), (900, 440), (862, 455), (835, 440)], 3.2, .4, M['gun2'], 2, s * 22.0))
    return J('Fore', [o for o in snap3(p)])
def snap3(p):                                                      # conform the strokes only (plates are placed exactly)
    p = [o for o in p if o]; rest = [o for o in p if 'eng' not in o]; t = _tree(rest); out = list(rest)
    for o in p:
        if 'eng' in o: out += conform(o, t)
    return out

def CY(u, deg, r=CR): a = math.radians(deg); return Vector((X(u), r * math.cos(a), Z(CV) + r * math.sin(a)))
def ctube(pts, r, m, rad=CR, n=4, closed=False):
    if closed: pts = list(pts) + [pts[0]]
    out = []
    for (u0, a0), (u1, a1) in zip(pts, pts[1:]): out += [CY(u0 + (u1 - u0) * k / n, a0 + (a1 - a0) * k / n, rad) for k in range(n)]
    return _ptube(out + [CY(*pts[-1], rad)], r, m)
WA = [(912, 8), (916, 13), (960, 13), (976, 10), (986, 2), (986, -8), (978, -13), (938, -13), (926, -8), (915, 2)]      # (u, degrees off the sector centre)
WB = [(922, 10), (956, 10), (968, 5), (972, 0), (966, -7), (956, -10), (936, -10), (922, -6)]
def build_spin():
    c = mat(bevel(plathe('SpinCore', [(X(u), r) for u, r in ((C0U, 0), (C0U, 24.5), (C0U + 8, CR), (C1U - 16, CR), (C1U - 4, 26.0), (C1U, 22.0), (C1U, 0))], 48, Z(CV)), 0.3, 1), M['stl'])
    cut(c, plathe('bc', [(X(C0U + 9), 0), (X(C0U + 9), 22.5), (X(C1U - 22), 22.5), (X(C1U - 22), 0)], 32, Z(CV)))
    def wcut(W, a0):
        bm = bmesh.new(); A = [bm.verts.new(CY(u, a0 + d, 18)) for u, d in W]; B = [bm.verts.new(CY(u, a0 + d, 36)) for u, d in W]; n = len(W)
        for k in range(n): bm.faces.new((A[k], A[(k + 1) % n], B[(k + 1) % n], B[k]))
        bm.faces.new(A[::-1]); bm.faces.new(B); bmesh.ops.triangulate(bm, faces=bm.faces); bmesh.ops.recalc_face_normals(bm, faces=bm.faces); return mk('wc', bm)
    for k in range(4): cut(c, wcut(WA, 36 + 90 * k)); cut(c, wcut(WB, -10 + 90 * k))
    for k in range(8): a = math.radians(13 + 45 * k); cut(c, plathe('ch', [(X(C0U - 10), 0), (X(C0U - 10), 5.6), (X(C0U + 16), 5.6), (X(C0U + 16), 0)], 18, Z(CV) + 16.5 * math.sin(a), 16.5 * math.cos(a)))
    p = [c]; GP.append(mat(plathe('fire', [(X(C0U + 11), 0), (X(C0U + 11), 21.2), (X(C1U - 24), 21.2), (X(C1U - 24), 0)], 40, Z(CV)), M['vg']))
    for k in range(8): a = math.radians(13 + 45 * k); GP2.append(mat(plathe('cf', [(X(C0U + 6), 0), (X(C0U + 6), 4.8), (X(C0U + 12), 4.8), (X(C0U + 12), 0)], 14, Z(CV) + 16.5 * math.sin(a), 16.5 * math.cos(a)), M['tp']))
    grow = lambda W, e: [(944 + (u - 944) * (1 + e * 0.9), d * (1 + e)) for u, d in W]
    for k in range(4):
        a, b = 36 + 90 * k, -10 + 90 * k
        p.append(ctube([(u, a + d) for u, d in grow(WA, .16)], 1.0, M['gld'], CR - .1, 4, True)); p.append(ctube([(u, a + d) for u, d in grow(WA, .34)], .35, M['brd'], CR, 4, True))
        GP.append(ctube([(u, b + d) for u, d in grow(WB, .22)], .9, M['tp'], CR - .1, 4, True))
        F = [(899, b + 60), (896, b + 34), (898, b + 24), (912, b + 13), (916, b - 10), (898, b - 24), (899, b - 30)]; R = [(1003, b + 60), (1004, b + 36), (998, b + 26), (981, b + 12), (981, b - 10), (1002, b - 25), (1003, b - 30)]
        for Q in (F, R): p.append(ctube(Q, 1.5, M['drk'], CR - 0.75)); GP.append(ctube(Q, 0.9, M['vg'], CR - 0.2)); GP2.append(ctube(Q, 0.28, M['tp'], CR + 0.6))
        GP2.append(mat(tube_path('wf', [CY(u, a + d, 20.8) for u, d in ((922, -6), (940, -8), (962, -5))], 2.0, M['tp'], 6), M['tp'])); GP2.append(mat(tube_path('wg', [CY(u, b + d, 20.8) for u, d in ((928, 0), (942, -1), (952, 0))], 2.0, M['tp'], 6), M['tp']))
    for k in range(8):                                             # small gold-rimmed notches round the rear rim
        a = 18 + 45 * k; p.append(ctube([(1012, a + 5), (1020, a + 4), (1020, a - 5), (1015, a - 4)], .4, M['gld'], CR - .1, 2, True)); p.append(ctube([(1015.5, a + 3), (1017.5, a - 3)], 1.0, M['drk'], CR - .6, 3))
    p.append(mat(plathe('ax', [(X(C0U - 46), 0), (X(C0U - 46), 5.5), (X(C1U + 8), 5.5), (X(C1U + 8), 0)], 18, Z(CV)), M['gun2']))
    return J('SpinCore', p)

def gear_(u, v, r, y, t, m, teeth=14):
    pts = []
    for k in range(teeth * 4): a = 2 * math.pi * k / (teeth * 4); q = r if k % 4 < 2 else r * 0.84; pts.append((u + q * math.cos(a), v + q * math.sin(a)))
    return mat(_flat_prism('ge', PP(pts), 'Y', y - t, y + t), m)
def build_frame():
    F = [(1036, 331), (1048, 337), (1070, 353), (1092, 359), (1112, 353), (1141, 331), (1152, 358), (1142, 384), (1122, 401), (1111, 425), (1107, 452), (1090, 447), (1062, 430), (1050, 410), (1036, 396)]
    WN = [(1014, 361), (1034, 359), (1050, 355), (1064, 362), (1070, 374), (1080, 372), (1092, 378), (1096, 392), (1088, 405), (1072, 405), (1058, 398), (1034, 398), (1014, 398)]
    WN = csm(WN, 3); F = F[:1] + csm(F, 3)[3:-3] + F[-1:]
    f = slab('Frame', F, 22.0, 2.2, M['stl'], 0.6)
    for s in (1, -1): pcut(f, WN, 14 if s > 0 else -60, 60 if s > 0 else -14)
    p = [f]; p.append(slab('cr', [(1038, 306), (1060, 309), (1142, 312), (1150, 345), (1150, 400), (1168, 452), (1150, 480), (1112, 470), (1040, 440)], 11.5, 2.0, M['gun2'], 3))
    cup = slab('cp', [(1040, 306), (1066, 314), (1130, 316), (1142, 330), (1112, 356), (1092, 361), (1068, 355), (1040, 336)], 18.5, 2.5, M['gun2'], 4); cut(cup, mat(gbox('cc', X(1138), X(1072), -12, 12, Z(330), Z(290)), M['drk'])); p.append(cup)
    p.append(mat(bevel(plathe('rs', [(X(C1U + 1), 0), (X(C1U + 1), 26.5), (X(C1U + 7), 27.5), (X(C1U + 16), 23.0), (X(C1U + 16), 0)], 40, Z(CV)), 0.4, 1), M['gun2'])); p.append(slab('rk', [(1004, 254), (1030, 254), (1046, 300), (1046, 330), (1034, 330), (1034, 300)], 17.0, 2.0, M['gun2'], 2))
    p.append(slab('hr', csm([(1122, 318), (1136, 299), (1150, 296), (1162, 304), (1172, 330), (1172, 362), (1160, 388), (1146, 404), (1148, 424), (1166, 452), (1200, 494), (1176, 486), (1128, 440), (1116, 420), (1124, 380), (1140, 340)], 3), 12.5, 1.1, M['stl'], 0.6))
    p.append(slab('blk', [(1014, 446), (1050, 437), (1112, 450), (1110, 498), (1092, 500), (1091, 540), (1080, 570), (1064, 578), (1030, 566), (1008, 548), (990, 549), (958, 539), (955, 526), (985, 524), (990, 513), (1026, 482)], 16.0, 1.8, M['gun2'], 3))
    p.append(slab('web', [(960, 446), (1030, 440), (1030, 500), (1000, 528), (985, 520), (992, 490), (980, 460)], 6.0, 0.6, M['drk'], 1))
    for s in (1, -1):
        p += [gear_(1053, 379, 15, s * 17.5, 1.8, M['gld'], 16), gear_(1083, 389, 12.5, s * 17.5, 1.8, M['gld'], 13), gear_(1056, 375, 18, s * 15.0, 1.1, M['drk'], 20)]
        for u, v, r in ((1053, 379, 5), (1083, 389, 5.5), (1060, 407, 6)): p.append(PL(circ(u, v, r + 2, 18), s, 19.0 if v < 400 else 22, M['gun2'], .7, .3)); p.append(blob('bs', u, v, s * (19.8 if v < 400 else 22.6), r * MMPX, 1.7, r * MMPX, M['stl'], 12))
        p.append(loopl([q for q in WN if q[0] > 1037], s * 22, M['gld'], .45)); y = s * 22; G = M['gld']; FI = inset(F, 2.2); p.append(line(F[1:6], y, G, .5) if False else None)
        p.append(line(cr2([(1040, 337), (1070, 358), (1093, 364), (1114, 357), (1140, 339), (1147, 358), (1137, 382), (1118, 399), (1107, 424), (1103, 447), (1090, 443), (1065, 428), (1054, 414)], 4), y, G, .5))
        p += vine([(1098, 368), (1120, 358), (1142, 346)], FI, y, 5.5, .5, 1.5); p += vine([(1122, 366), (1122, 384), (1108, 398)], FI, y, 6, .5, 1.5); p += vine([(1064, 418), (1082, 432), (1104, 442)], FI, y, 6, .5, 1.4); p += vine([(1038, 340), (1044, 350), (1040, 358)], FI, y, 4.5, .45, 1.4)
        z = slab('zp', [(1024, 396), (1038, 400), (1054, 426), (1036, 427)], 1.6, .3, M['gun2'], 1, s * 21.4); p.append(z)
        for k in range(7): p.append(slab('zr', [(1027 + k * 1.6, 399 + k * 3.9), (1040 + k * 1.8, 400 + k * 3.9), (1041 + k * 1.8, 402 + k * 3.9), (1028 + k * 1.6, 401 + k * 3.9)], .8, .15, M['slv2'], .1, s * 23.4))
        p.append(gear_(1006, 466, 13, s * 6.6, .8, M['brd'], 18)); p.append(line([(1060, 572), (1084, 556), (1091, 530)], s * 16, M['drk'], .4))
    return J('Frame', snap2(p))

def build_bolt():                                                  # hammer: dark block in a gold clasp on a curved neck
    p = [slab('RecoilBolt', [(1042, 258), (1060, 251), (1108, 256), (1108, 284), (1088, 287), (1080, 298), (1062, 301), (1062, 318), (1084, 344), (1056, 344), (1042, 318), (1042, 290)], 8.0, 2.0, M['gun2'], 4)]
    p.append(slab('c1', [(1100, 255), (1119, 256), (1119, 284), (1100, 285)], 9.6, 1.2, M['gld'], 3)); p.append(slab('c2', [(1040, 257), (1060, 249), (1086, 250), (1104, 256), (1104, 261), (1060, 257), (1042, 264)], 8.8, 0.9, M['gld'], 1))
    for s in (1, -1): p.append(line([(1046, 266), (1056, 272), (1060, 290), (1078, 296), (1086, 284), (1100, 282)], s * 8, M['gld'], .55)); p.append(loopl([(1066, 264), (1096, 264), (1096, 278), (1066, 280)], s * 8, M['gld'], .3)); p.append(PL(circ(1052, 284, 4, 14), s, 8, M['gld'], .8, .3))
    return J('RecoilBolt', [o for o in p if o])

GS = [((1096, 452), (1150, 432), 12.0), ((1088, 478), (1182, 470), 14.2), ((1076, 512), (1208, 502), 15.4), ((1070, 560), (1232, 545), 16.2), ((1080, 610), (1257, 590), 16.8), ((1096, 660), (1282, 637), 17.2), ((1112, 705), (1301, 678), 17.4), ((1122, 730), (1301, 692), 16.8), ((1132, 738), (1292, 701), 14.0)]
PNL = sh(cr2([(1132, 545), (1135, 520), (1143, 503), (1155, 495), (1167, 501), (1180, 521)], 3) + [(1246, 645), (1250, 657), (1243, 666), (1184, 679), (1176, 677), (1169, 666), (1135, 570)], 10)
def build_grip():
    p = [gloft('Grip', GS, M['bone'], 28)]
    p.append(slab('fs', [(1020, 548), (1048, 568), (1078, 572), (1136, 737), (1104, 730), (1086, 712), (1072, 685)], 14.5, 1.2, M['gun2'], 4))
    for s in (1, -1):
        p.append(tilt(slab('pn', PNL, 1.5, .5, M['lac2'], .8, s * 16.8), lambda u, v: 0)); y = s * 18.3; G = M['gld']; o = lambda q: sh(q, 10)
        p += [loopl(inset(PNL, 2.4), y, G, .65), loopl(inset(PNL, 5), y, G, .3)]; p += dscrews(o([(1154, 508), (1180, 666), (1233, 659)]), s, 18.0, 2.1, M['stl'], 1.0); p += [loopl(circ(u + 10, v, 8.5, 18), y, G, .4) for u, v in ((1154, 508), (1180, 666), (1233, 659))]
        # own crest: risen flame over a bell inside a beaded halo, wings above and below
        cu, cv = 1184, 590; p += [loopl(ell(cu, cv, 27, 33, 40), y, G, .55), loopl(ell(cu, cv, 20, 26, 36), y, G, .5)]; p += [PL(circ(cu + 23.5 * math.cos(2 * math.pi * k / 26), cv + 29.5 * math.sin(2 * math.pi * k / 26), 2.0, 8), s, 18.2, G, .55, .2) for k in range(26)]
        p += strokes([([(cu - 13, cv + 10), (cu - 9, cv + 2), (cu - 8, cv - 10), (cu, cv - 18), (cu + 8, cv - 10), (cu + 9, cv + 2), (cu + 13, cv + 10)], .6), ([(cu - 10, cv + 3), (cu, cv + 5), (cu + 10, cv + 3)], .4), ([(cu, cv - 14), (cu, cv + 8)], .3), ([(cu - 5, cv - 8), (cu - 5, cv + 2)], .3), ([(cu + 5, cv - 8), (cu + 5, cv + 2)], .3)], y, G); p += [line([(cu - 15, cv + 11), (cu + 15, cv + 11)], y, G, .6), PL(circ(cu, cv + 16, 3, 10), s, 18.2, G, .6, .2)]
        for q in (-1, 1):
            p += strokes([([(cu + q * 3, cv - 36), (cu + q * 12, cv - 42), (cu + q * 15, cv - 52)], .55), ([(cu + q * 2, cv - 38), (cu + q * 6, cv - 47), (cu + q * 7, cv - 55)], .5)], y, G)
            for k in range(4): p += strokes([([(1163 + q * 2, 546 - k * 4), (1163 + q * (9 + k), 543 - k * 5.5), (1163 + q * (15 - k), 533 - k * 5)], .42)], y, G)
            for k in range(5): p += strokes([([(1199 + q * 2, 650 - k * 4), (1199 + q * (11 + k), 648 - k * 5), (1199 + q * (19 - k), 636 - k * 4.4)], .45)], y, G)
        p += [line([(cu, cv - 37), (cu, cv - 58)], y, G, .5), line([(cu - 14, cv - 36), (cu + 14, cv - 36)], y, G, .7), line([(1199, 630), (1199, 658)], y, G, .45), line([(1163, 524), (1163, 550)], y, G, .4)]
        for q in ([(1116, 500), (1130, 525), (1138, 548)], [(1098, 570), (1110, 600), (1128, 640), (1146, 670)], [(1112, 548), (1118, 566)], [(1100, 600), (1120, 650), (1132, 700)], [(1128, 636), (1140, 628), (1152, 624)], [(1176, 690), (1186, 712), (1190, 728)], [(1206, 690), (1212, 712)], [(1140, 690), (1160, 715)], [(1104, 520), (1122, 570)], [(1090, 590), (1104, 640), (1120, 690)], [(1126, 600), (1140, 640)], [(1240, 600), (1262, 650), (1280, 680)], [(1216, 560), (1232, 590)], [(1230, 690), (1236, 705)], [(1256, 660), (1262, 690)], [(1114, 470), (1140, 492)], [(1130, 478), (1160, 490)]): p.append(line(cr2(q, 4), s * 17, M['crk'], .2))
    return J('Grip', snap2(p))

def build_all():
    materials(); brushed(M['stl'], 0.5); brushed(M['lac2'], 0.5); O = {}
    for n, f in (('Receiver', build_body), ('Muzzle', build_muzzle), ('Upper', build_top), ('Fore', build_cheek), ('SpinCore', build_spin), ('Frame', build_frame), ('RecoilBolt', build_bolt), ('Grip', build_grip)): O[n] = f()
    T_ = [(962, 458), (980, 454), (994, 468), (1001, 485), (990, 500), (986, 520), (976, 532), (960, 530), (952, 523), (960, 502), (957, 482)]; t = [slab('Trigger', csm(T_, 3), 5.0, 1.4, M['gld'], .5)]
    for s in (1, -1): t += [PL([(962, 484), (976, 482), (978, 505), (970, 526), (957, 523), (965, 502)], s, 4.9, M['brd'], .5, .2), mat(tube_path('ts', [V3(u, v, s * 5.5) for u, v in curl(971, 498, 6, 1, 1)], .4, M['gld'], 5), M['gld']), PL(circ(984, 474, 3.4, 12), s, 4.9, M['drk'], .5, .2)]
    O['Trigger'] = join('Trigger', t); conform_glow(O)
    O['OpticLens'] = mat(plathe('OpticLens', [(X(992.6), 0), (X(992.6), 8.4), (X(992), 8.4), (X(992), 0)], 32, Z(181)), M['lens'])
    O['GlowVents'] = join('GlowVents', [g for g in GP if g]); O['Glow2Fx'] = join('Glow2Fx', [g for g in GP2 if g]); tri_report(O)
    return finish(O, 'Rifle', {n: 'Receiver' for n in O if n != 'Receiver'}, {'Trigger': P3(976, 458), 'RecoilBolt': P3(1064, 336), 'SpinCore': P3(962, CV)})
