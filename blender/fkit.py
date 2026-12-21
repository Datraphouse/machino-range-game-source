# mm-space detail kit for the first-series guns (build_gun.py helpers). exec'd by each <gun>_detail.py
def yy(sgn, a, b): return (a, b) if sgn > 0 else (-b, -a)
def mplate(pts, sgn, y0, t, m, ch=3.0, rim=0.0, depth=1.2, bev=0.5):
    q = chamfer_poly(pts, ch) if ch else pts
    pl = _flat_prism('kp', q, 'Y', *yy(sgn, y0, y0 + t))
    if rim: cut(pl, _flat_prism('c', _offset(q, rim), 'Y', *yy(sgn, y0 + t - depth, y0 + t + 3)))
    return mat(bevel(pl, bev, 2), m)
def mpin(c, sgn, y0, r, m, h=1.6):
    p = lathe('pin', [(0, 0), (0, r), (h * 0.6, r), (h, r * 0.6), (h, 0)], 16)
    for v in p.data.vertices:
        x, y, z = v.co.x, v.co.y, v.co.z
        v.co.x, v.co.y, v.co.z = c[0] + y, sgn * (y0 + x), c[1] + z
    return mat(p, m)
def mslot(c, ln, h, sgn, y0, t, m):
    o = _flat_prism('ks', stadium(c[0], c[1], ln, h), 'Y', *yy(sgn, y0, y0 + t))
    cut(o, _flat_prism('c', stadium(c[0], c[1], ln - 3, h - 3), 'Y', *yy(sgn, y0 + 0.6, y0 + t + 2)))
    return mat(bevel(o, 0.3, 1), m)
def wrap(fn, name, add):
    def f(*a, **k):
        o = fn(*a, **k); ex = [o]
        for sgn in (1, -1): ex += add(sgn)
        return join(name, ex)
    return f
