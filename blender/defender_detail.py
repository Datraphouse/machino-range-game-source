# Defender reference-style detail pass (mm space: PX0=PY0=0, MMPX=-1 makes P(x,z) == (x,z)). exec'd by build_defender.py
PX0, PY0, MMPX = 0, 0, -1.0

def _tubex(name, x0, x1, z, r, m, y=0.0, n=20):
    return mat(lathe(name, [(x0, 0), (x0, r), (x1, r), (x1, 0)], n, (y, z)), m)

_dr0, _db0, _ds0, _df0, _dg0 = build_receiver, build_barrel, build_stock, build_forend, build_grip

def build_receiver():
    o = _dr0(); ex = [o]
    for sgn in (1, -1):
        ex.append(kplate([(-22, -14), (58, -14), (58, -46), (-14, -46)], sgn, HW + 0.8, 1.8, M['gun'], ch=3, rim=2.2))
        ex.append(kplate([(128, -6), (198, -6), (198, -34), (140, -34)], sgn, HW + 0.8, 1.6, M['dark'], ch=3))
        ex.append(kplate([(-30, 30), (60, 34), (60, 38), (-30, 36)], sgn, HW, 1.4, M['dark'], ch=0))
        ex.append(kslot((160, -20), 36, 7, sgn, HW + 2.4, 1.2, M['steel']))
        for c in ((-24, -40), (50, -40), (-24, -20), (70, -8), (120, -8), (186, -10)):
            ex.append(kpin(c, sgn, HW + 0.8, 2.0, M['steel']))
        ex.append(kpin((84, -38), sgn, HW + 0.8, 4.0, M['dark'], 2.6))          # bolt release button
    ex.append(mat(bevel(box('collar', 196, 210, -21, 21, -30, 34), 1.0, 2), M['dark']))
    return join('Receiver', ex)

def build_barrel():
    o = _db0()
    # drilled vent holes along both upper flanks of the shroud (ref Stubborn Oak style)
    cut(o, *[cyl('c', (x, 16), 4.2, -40, 40, 'Y', 16) for x in range(232, 520, 28)])
    ex = [o]
    for sgn in (1, -1):
        ex.append(kplate([(220, 2), (520, 0), (520, -10), (220, -8)], sgn, 21.0, 1.4, M['dark'], ch=2))
        for x in (224, 516):
            ex.append(kpin((x, -14), sgn, 20.6, 2.0, M['steel']))
    ex.append(mat(bevel(box('ftop', 220, 520, -6, 6, 29, 32), 0.6, 2), M['dark']))
    return join('Barrel', ex)

def build_forend():
    o = _df0(); ex = [o]
    for x in (160, 418):
        ex.append(_tubex('fcap', x, x + 12, MZ, 27.5, M['dark'], 0.0, 32))
    return join('Forend', ex)

def build_stock():
    o = _ds0(); ex = [o]
    for sgn in (1, -1):
        ex.append(kplate([(-40, 10), (-86, 12), (-86, 20), (-40, 20)], sgn, 18.4, 1.6, M['dark'], ch=0))
        ex.append(kslot((-130, -40), 30, 7, sgn, 22.6, 1.2, M['dark']))
        for c in ((-46, -30), (-46, 12), (-178, 14), (-178, -62)):
            ex.append(kpin(c, sgn, 21.0, 2.2, M['steel']))
    sw = lathe('swivel', [(0, 6), (0, 8.5), (3, 8.5), (3, 6)], 20)
    for v in sw.data.vertices:
        x, y, z = v.co.x, v.co.y, v.co.z
        v.co.x, v.co.y, v.co.z = -160 + y, x - 1.5, -66 + z
    ex.append(mat(sw, M['steel']))
    return join('Stock', ex)

def build_grip():
    o = _dg0(); ex = [o]
    ex.append(mat(bevel(box('gstrap', -30, -6, -15, 15, -60, -50), 1.0, 2), M['dark']))
    return join('Grip', ex)
