# Shared hand-cannon parts for the HARROW-method remodels (exec after gun2_common.py).
# Weapon space: mm, x forward along the bore, z up, y across, grip socket near the origin (Weapon DNA blueprint numbers).

def gripmap(G0, ang):
    """grip axis from the top point G0 raked back by ang degrees from vertical; returns map(t along grip, s forward)"""
    a = radians(ang); d = (-sin(a), -cos(a)); f = (cos(a), -sin(a))
    return lambda t, s: (G0[0] + t * d[0] + s * f[0], G0[1] + t * d[1] + s * f[1])

def hc_grip(gm, L=132, front=24, back=22, hw=16.5, body=None, panel=None, style='square', grooves=0):
    """lofted grip + side panels + butt cap. style: square | bird (rounded, hooked butt)"""
    st = []
    for i in range(16):
        t = L * i / 15; k = t / L
        fr = front + 4 * sin(pi * k) + 2 * k + (3 * sin(pi * k * grooves * 2) if grooves else 0)
        bk = -back - 5 * k - 3 * sin(pi * k) - (10 * k * k if style == 'bird' else 0)
        st.append((t, fr, bk, hw + 1.8 * sin(pi * k)))
    g = loft('Grip', st, 26, 0.68)
    for v in g.data.vertices:
        x, z = gm(v.co.x, v.co.z); v.co.x, v.co.z = x, z
    parts = [mat(g, body)]
    if panel:
        for sgn in (1, -1):
            pts = [gm(t * L / 132, s) for t, s in ((12, -17), (12, 22), (46, 26), (80, 26), (112, 26), (118, -24), (80, -28), (34, -24))]
            parts.append(mat(bevel(prism('gp', pts, 'Y', *yy(sgn, hw + 0.9, hw + 2.7)), 0.8, 2), panel))
            parts.append(screw('gs', gm(66 * L / 132, -2), 2.8, *yy(sgn, hw + 2.3, hw + 3.9), M['dark']))
    if style == 'bird':
        cap = prism('gcap', smooth([gm(L - 6, -38), gm(L - 4, 30), gm(L + 10, 26), gm(L + 14, -44, )], 1), 'Y', -hw - 1, hw + 1)
    else:
        cap = prism('gcap', smooth([gm(L - 4, -32), gm(L - 4, 32), gm(L + 10, 30), gm(L + 12, -30)], 1), 'Y', -hw - 1.5, hw + 1.5)
    parts.append(mat(bevel(cap, 1.6, 3), panel or body))
    return join('Grip', parts)

def hc_cylinder(CYZ, CR, x0, x1, style='flute', m=None, n=48):
    """6-shot cylinder about the axis (0, CYZ). style: flute | hex | cells (energy: open windows with glowing cells)"""
    m = m or M['steel']
    if style == 'hex':
        c = prism('Cylinder', [(CR * cos(i * pi / 3), CYZ + CR * sin(i * pi / 3)) for i in range(6)], 'X', x0, x1)
    else:
        c = cyl('Cylinder', (0, CYZ), CR, x0, x1, 'X', n)
    cs = []
    for i in range(6):
        a = pi / 6 + i * pi / 3; ac = a - pi / 6
        if style == 'flute':
            cs.append(cyl('c', (CR * 1.02 * cos(a), CYZ + CR * 1.02 * sin(a)), CR * 0.23, x0 + 12, x1 - 12, 'X', 20))
        elif style == 'hex':
            cs.append(box('c', x0 + 14, x1 - 14, -40, 40, CYZ - 2.5, CYZ + 2.5))   # placeholder, replaced below
            cs.pop()
        elif style == 'cells':
            cs.append(cyl('c', (CR * 0.98 * cos(a), CYZ + CR * 0.98 * sin(a)), CR * 0.3, x0 + 10, x1 - 10, 'X', 20))
        cs.append(cyl('c', (CR * 0.58 * cos(ac), CYZ + CR * 0.58 * sin(ac)), CR * 0.21, x1 - 14, x1 + 6, 'X', 20))   # chamber mouths
    cut(c, *cs)
    parts = [mat(bevel(c, 0.9, 2), m)]
    if style == 'hex':                                       # engraved groove on each flat
        for i in range(6):
            a = pi / 6 + i * pi / 3; r = CR * cos(pi / 6) + 0.3
            g = box('g', x0 + 14, x1 - 14, -0.9 * CR * 0.5, 0.9 * CR * 0.5, -0.6, 0.6)
            for v in g.data.vertices:
                y, z = v.co.y, v.co.z + r
                v.co.y, v.co.z = y * cos(a - pi / 2) - z * sin(a - pi / 2), CYZ + y * sin(a - pi / 2) + z * cos(a - pi / 2)
            parts.append(mat(g, M['dark']))
    if style == 'cells':
        for i in range(6):
            a = pi / 6 + i * pi / 3
            parts.append(mat(cyl('cell', (CR * 0.98 * cos(a), CYZ + CR * 0.98 * sin(a)), CR * 0.22, x0 + 12, x1 - 12, 'X', 16), M['cyan']))
    parts.append(mat(cyl('ejector', (0, CYZ), CR * 0.2, x0 - 16, x0 + 2, 'X', 20), M['dark']))
    return join('Cylinder', parts)

def hc_guard(x0, x1, ztop, zbot, m, name='Lower'):
    go = smooth([(x1, ztop, 1), (x0 + 10, ztop, 1), (x0, ztop - 12), (x0 + 4, zbot + 10), (x0 + 20, zbot), (x1 - 16, zbot), (x1 - 2, zbot + 12), (x1 + 4, ztop - 14)], 2)
    g = prism(name, go, 'Y', -5.5, 5.5)
    cut(g, prism('c', smooth([(x1 - 8, ztop + 1), (x0 + 14, ztop + 1), (x0 + 8, ztop - 12), (x0 + 11, zbot + 14), (x0 + 24, zbot + 7), (x1 - 20, zbot + 7), (x1 - 10, zbot + 16), (x1 - 5, ztop - 12)], 2), 'Y', -8, 8))
    return mat(bevel(g, 1.4, 3), m)

def hc_hammer(px, pz, m, spur=1.0):
    P = [(-6, -6), (8, 4), (4, 22), (-20 * spur, 38), (-40 * spur, 40), (-38 * spur, 32), (-18 * spur, 26), (-8, 12)]
    return mat(bevel(prism('Hammer', smooth([(px + a, pz + b) for a, b in P], 1), 'Y', -4.2, 4.2), 0.6, 2), m)

def hc_trigger(px, pz, m):
    P = [(-4, 2), (-6, -12), (-8, -28), (-2, -32), (3, -26), (6, -10), (8, 2)]
    return mat(bevel(prism('Trigger', smooth([(px + a, pz + b) for a, b in P], 2), 'Y', -3.0, 3.0), 0.8, 3), m)

def hc_side_text(txt, w, cx, z, y):
    return [place(text_mesh(txt, w), lambda u, v: (cx - u, y, z + v)), place(text_mesh(txt, w), lambda u, v: (cx + u, -y, z + v))]

def hc_remap(O, origins, fn):
    """move every vertex (and the origin points) through fn((x, z)) -> (x, z); used to fit a new model into an old rig frame"""
    for o in O.values():
        for v in o.data.vertices:
            x, z = fn((v.co.x, v.co.z)); v.co.x, v.co.z = x, z
            if hasattr(fn, 'k'): v.co.y /= fn.k
    out = {}
    for n, p in origins.items():
        x, z = fn((p[0], p[2])); out[n] = Vector((x, p[1], z))
    return out
