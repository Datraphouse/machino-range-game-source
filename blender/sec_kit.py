# sec_kit: chamfered bodies that follow a sloped side outline (exec after the b11 toolkit). Clipping a level xpr section with a sloped
# outline slices the corner chamfers off and leaves a slab - loft stations with sta() instead (found on P.E.B / All-Trusted, 2026-12-21).
def sec(vt, vb, w, c=13.0):
    c = min(c, (vb - vt) * .32); m = (vt + vb) / 2
    return [(w * .34, vt), (w * .68, vt + .3 * c), (w * .985, vt + c), (w, m), (w, vb - 1.1 * c), (w * .68, vb - .3 * c), (w * .34, vb)]
def at(S_, w, u):                                                       # interpolated (vtop, vbot, w) at u
    q = [(s[0], s[1], s[2], s[3] if len(s) > 3 else w) for s in S_]
    if u <= q[0][0]: return q[0][1:]
    for a, b in zip(q, q[1:]):
        if a[0] <= u <= b[0]: t = (u - a[0]) / (b[0] - a[0]); return tuple(a[i] + (b[i] - a[i]) * t for i in (1, 2, 3))
    return q[-1][1:]
def hull_loft(S_, w, m, c=13.0, ends=None, b=.8):                      # S_ = [(u, vtop, vbot[, w])]; ends = side outline trimming the ends only
    o = sta([(s[0], sec(s[1], s[2], s[3] if len(s) > 3 else w, c)) for s in S_], m, 0)
    return clip_(o, ends, b, m) if ends else mat(bevel(o, b, 1), m)
def yat(S_, w, c=13.0): return lambda u, v: sk(sec(*at(S_, w, u), c), v)   # half-width of the lofted skin at (u, v)
def gls(path, s, S_, w, c=13.0, r=.4, m=None, d=.15):                   # line laid on a lofted skin
    F = yat(S_, w, c); return strk([V3(u, v, s * (F(u, v) + d)) for u, v in dens(path, 6)], r, m or M['edg'])
def edges(S_, w, s, c=13.0, m=None, u0=None, u1=None):                  # highlight along both chamfer breaks of a loft
    us = [q[0] for q in S_]; us = [u for u in us if (u0 is None or u >= u0) and (u1 is None or u <= u1)]
    us = ([u0] if u0 is not None else []) + us + ([u1] if u1 is not None else [])
    T = [(u, at(S_, w, u)) for u in us]
    return [gls([(u, a[0] + min(c, (a[1] - a[0]) * .32)) for u, a in T], s, S_, w, c, .4, m), gls([(u, a[1] - 1.1 * min(c, (a[1] - a[0]) * .32)) for u, a in T], s, S_, w, c, .4, m)]
def belt(S_, w, u0, u1, m, g=1.0, c=13.0, b=.5):                        # raised wrap band that keeps the chamfered section
    A, B = at(S_, w, u0), at(S_, w, u1)
    return mat(bevel(sta([(u0, sec(A[0] - g / MMPX, A[1] + g / MMPX, A[2] + g, c)), (u1, sec(B[0] - g / MMPX, B[1] + g / MMPX, B[2] + g, c))], m, 0), b, 1), m)
def recess(o, pts, y, s, m=None, r=.45):                                # pocket + bright rim line on a flat flank
    sidecut(o, pts, y - 1.6, s); return [strk([V3(u, v, s * (y + .05)) for u, v in cl(pts)], r, m or M['edg'])]
def braid(path, y, r, m1, m2, turns=.09, n=5):                          # hose: core tube + crossed helix strands; path = [(u, v, y)]
    q = [Vector((p.x, p.y + y, p.z)) for p in rs(path, max(12, len(path) * 6))]; o = [mat(tube_path('hs', q, r, m1, 12), m1)]
    up = Vector((0, 0, 1)); L = [0.0]
    for a, b in zip(q, q[1:]): L.append(L[-1] + (b - a).length)
    F = []
    for k in range(len(q)):
        t = (q[min(k + 1, len(q) - 1)] - q[max(k - 1, 0)]).normalized(); e = t.cross(up); e = e.normalized() if e.length > .1 else Vector((0, 1, 0)); F.append((t, e, t.cross(e)))
    for sg in (1, -1):
        for j in range(n):
            P_ = []
            for i in range(int(L[-1] / 3.2) + 1):
                d = i * 3.2; k = max(0, min(len(q) - 2, sum(1 for x in L if x <= d) - 1)); f = (d - L[k]) / max(1e-6, L[k + 1] - L[k]); c = q[k].lerp(q[k + 1], f)
                a = sg * d * turns * 2.2 + j * 2 * math.pi / n; P_.append(c + (F[k][1] * math.cos(a) + F[k][2] * math.sin(a)) * (r + .1))
            o.append(mat(tube_path('hb', P_, .48, m2, 3), m2))
    return o
def wide(o, k):                                                          # widen a finished part (never a lathe-round one)
    for v in o.data.vertices: v.co.y *= k
    o.data.update(); return o
