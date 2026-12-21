# Reissue reference-style detail pass (px space). exec'd by build_reissue.py before build_all
_rr0, _rl0, _rs0, _ru0, _rh0 = build_receiver, build_lower, build_stock, build_underbody, build_handguard

def build_receiver():
    o = _rr0(); ex = [o]
    for sgn in (1, -1):
        ex.append(kplate([(640, 216), (770, 214), (770, 244), (652, 246)], sgn, HW + 0.4, 2.4, M['olive2'], ch=4, rim=2.4))
        ex.append(kplate([(900, 170), (976, 168), (976, 198), (908, 200)], sgn, HW + 0.4, 2.0, M['dark'], ch=3))
        ex.append(kplate([(640, 160), (880, 156), (880, 166), (640, 172)], sgn, HW, 1.6, M['steel'], ch=0))
        ex.append(kslot((960, 236), 40, 9, sgn, HW + 0.6, 1.4, M['steel']))
        for c in ((648, 222), (762, 238), (648, 240), (912, 192), (970, 176), (1150, 238)):
            ex.append(kpin(c, sgn, HW + 0.6, 1.8, M['steel']))
        ex.append(kpin((800, 236), sgn, HW + 2.0, 4.2, M['dark'], 2.6))     # selector hub
    return join('Receiver', ex)

def build_handguard():
    o = _rh0(); ex = [o]
    for sgn in (1, -1):
        ex.append(kplate([(306, 272), (330, 272), (330, 350), (306, 350)], sgn, 19.2, 1.6, M['olive2'], ch=2))
        for c in ((318, 284), (318, 338)):
            ex.append(kpin(c, sgn, 20.6, 1.8, M['steel']))
    return join('Handguard', ex)

def build_underbody():
    o = _ru0(); ex = [o]
    for sgn in (1, -1):
        ex.append(kplate([(690, 376), (752, 372), (752, 404), (700, 408)], sgn, 21.6, 1.6, M['dark'], ch=3))
        ex.append(kslot((540, 400), 56, 9, sgn, 22.2, 1.2, M['steel']))
        for c in ((430, 426), (590, 426), (430, 446), (590, 446)):
            ex.append(kpin(c, sgn, 23.0, 1.6, M['steel']))
    return join('Underbody', ex)

def build_lower():
    o = _rl0(); ex = [o]
    for sgn in (1, -1):
        ex.append(kplate([(990, 372), (1076, 370), (1076, 396), (1000, 400)], sgn, 13.0, 1.8, M['olive2'], ch=3, rim=2.0))
        ex.append(kpin((1006, 384), sgn, 14.6, 1.8, M['steel']))
        ex.append(kpin((800, 372), sgn, 13.0, 2.4, M['dark'], 2.2))         # trigger pin
    return join('Lower', ex)

def build_stock():
    o = _rs0(); ex = [o]
    for sgn in (1, -1):
        ex.append(kplate([(1100, 318), (1200, 314), (1200, 348), (1110, 352)], sgn, 18.4, 2.0, M['olive2'], ch=4, rim=2.2))
        for c in ((1108, 326), (1192, 340)):
            ex.append(kpin(c, sgn, 20.2, 1.8, M['steel']))
    return join('Stock', ex)
