# Sundance helpers. Sheet scale: turn.jpg 545 px = 1.85 m; front centre x=201, back centre x=570, side y=0 at x=934, soles y=605
K = 1.85 / 545; X = lambda px: (px - 201) * K; Z = lambda py: (605 - py) * K; YS = lambda px: (px - 934) * K; XB = lambda px: -(px - 570) * K
def cords(nm, S, view, P, n, step, r, mat, region, smooth=5, closed=False, lift=.001, seg=5, stp=.008, dome=.0015, **k):
    """n parallel cords following a path: the ribbed gold strands of the sheets"""
    Q = [V((q.x, q.y)) for q in (catmull([(p[0], p[1], 0) for p in P], smooth, closed) if smooth else [V((p[0], p[1], 0)) for p in P])]; out = []
    for i in range(n):
        d = (i - (n - 1) / 2) * step; e = 1 - (2 * abs(i - (n - 1) / 2) / max(n, 1))**2
        if closed: R = inset(ccw(Q), d)
        else: R = offs(Q, d)
        L = line(S, view, R, lift + r * .5 + dome * e, stp, 0, closed); out.append(tube3(f'{nm}{i}', L, r, mat, region, seg, closed=closed, **k))
    return merge(nm + '_Cord', out)
def oval(c, rx, ry, ang=0., n=20): return [(c[0] + rx * math.cos(t) * math.cos(ang) - ry * math.sin(t) * math.sin(ang), c[1] + rx * math.cos(t) * math.sin(ang) + ry * math.sin(t) * math.cos(ang)) for t in [2 * pi * i / n for i in range(n)]]
def gemat(nm, M, rx, ry, h, region, bezel='cordg', br=.0018, seg=18, **k):
    vs, fs = [], []; prof = [(1.0, -.25), (1.0, .10), (.93, .45), (.76, .78), (.45, .96)]; m = len(prof)
    for s, z in prof: vs += [M @ V((rx * s * math.cos(2 * pi * i / seg), ry * s * math.sin(2 * pi * i / seg), h * z)) for i in range(seg)]
    fs = grid(seg, m); fs.append(tuple(range((m - 1) * seg, m * seg))); a = obj(nm, vs, fs, 'gem', region, sharp=60, **k)
    if bezel: tube3(nm + 'Bz', [M @ V(((rx + br * .5) * math.cos(2 * pi * i / seg), (ry + br * .5) * math.sin(2 * pi * i / seg), h * .10)) for i in range(seg)], br, bezel, region, 6, closed=True, **k)
    return a
def shell(nm, G, th, mat, region, flip=False, sharp=34, **k):
    """solid curved plate from a point grid G[j][i] with real thickness; returns (object, outer Surf)"""
    nv, nu = len(G), len(G[0]); vs = [V(p) for r in G for p in r]; F_ = grid(nu, nv, False); S = Surf(vs, F_); s = 1
    if flip: S.n = [-n for n in S.n]
    vs2 = [p - n * th * s for p, n in zip(S.v, S.n)]; N = nu * nv
    fs = [f if not flip else f[::-1] for f in F_] + [tuple(i + N for i in (f[::-1] if not flip else f)) for f in F_]
    b = [i for i in range(nu)] + [j * nu + nu - 1 for j in range(1, nv)] + [(nv - 1) * nu + i for i in range(nu - 2, -1, -1)] + [j * nu for j in range(nv - 2, 0, -1)]
    for a, c in zip(b, b[1:] + b[:1]): fs.append((c, a, a + N, c + N) if not flip else (a, c, c + N, a + N))
    return obj(nm, vs + vs2, fs, mat, region, sharp=sharp, **k), S, [vs[i] for i in b]
def keyblock(nm, M, kw, h, d, mat, region, t=.24, deep=.0045, kind=0, **k):
    """Greek-key block: thick box with a square channel and a raised inner bar, both faces"""
    def fr(s):     # s=+1 front (local -Y), -1 back
        y = -d / 2 * s; vs = []; m = min(kw, h)
        for q, yy in ((0, 0), (m * t, 0), (m * t * 1.12, deep), (m * t * 1.62, deep), (m * t * 1.75, deep * .15)):
            for sx, sz in ((-1, -1), (1, -1), (1, 1), (-1, 1)): vs.append(M @ V((sx * (kw / 2 - q), y + yy * s, sz * (h / 2 - q))))
        f = grid(4, 5); f.append((16, 17, 18, 19)); return vs, f
    a, f = fr(1); b, g = fr(-1); n = len(a); fs = f + [tuple(i + n for i in q) for q in g] + [(i, (i + 1) % 4, n + (i + 1) % 4, n + i) for i in range(4)]
    return obj(nm, a + b, fs, mat, region, sharp=25, **k)
def ridges(L):
    """carved relief for plate(hf=): L = [(points in plate coords, half width, height)], smoothed; crest profile, highest wins"""
    A = []
    for P, w, h in L:
        Q = catmull([(p[0], p[1], 0) for p in P], 5) if len(P) > 2 else [V((p[0], p[1], 0)) for p in P]; q = np.array([(p.x, p.y) for p in Q]); A.append((q[:-1], q[1:] - q[:-1], w, h, len(q) - 1))
    def f(u, v):
        m = 0.
        for a, d, w, h, n in A:
            t = np.clip(((u - a[:, 0]) * d[:, 0] + (v - a[:, 1]) * d[:, 1]) / np.maximum((d**2).sum(1), 1e-12), 0, 1); r = np.hypot(u - a[:, 0] - d[:, 0] * t, v - a[:, 1] - d[:, 1] * t); i = int(r.argmin()); s = (i + t[i]) / n; k = .35 + .65 * math.sin(pi * min(1, max(0, .08 + .84 * s))); m = max(m, h * k * max(0., 1 - (r[i] / (w * (.5 + .5 * k)))**1.6))
        return m
    return f
taper = lambda a=.35, b=.35: (lambda t: a + (1 - a) * min(1, t / .25) if t < .25 else b + (1 - b) * min(1, (1 - t) / .25) if t > .75 else 1.)
