# Trusted reference-style detail pass (px space). exec'd by build_trusted.py before build_all
_ts0, _tr0, _tf0, _tk0 = build_shroud, build_receiver, build_frame, build_stock

def build_shroud():
    o = _ts0(); ex = [o]
    for sgn in (1, -1):
        ex.append(kplate([(170, 250), (300, 246), (300, 290), (180, 294)], sgn, HW - 0.4, 2.4, M['olive2'], ch=5, rim=2.6))
        ex.append(kplate([(330, 360), (540, 356), (540, 388), (340, 392)], sgn, HW - 0.4, 2.0, M['dark'], ch=4))
        ex.append(kslot((420, 260), 90, 14, sgn, HW + 0.2, 1.6, M['steel']))
        for c in ((176, 380), (316, 300), (530, 240), (530, 376)):
            ex.append(kpin(c, sgn, HW + 0.2, 2.4, M['steel']))
    return join('Shroud', ex)

def build_receiver():
    o = _tr0(); ex = [o]
    for sgn in (1, -1):
        ex.append(kplate([(1060, 270), (1270, 266), (1270, 320), (1080, 322)], sgn, HW - 0.2, 2.6, M['olive2'], ch=6, rim=2.8))
        ex.append(kplate([(560, 228), (880, 220), (880, 236), (560, 244)], sgn, HW - 0.2, 1.8, M['steel'], ch=0))
        for c in ((1070, 280), (1260, 312), (900, 240), (1000, 300)):
            ex.append(kpin(c, sgn, HW + 0.6, 2.4, M['steel']))
        ex.append(kpin((950, 300), sgn, HW + 0.6, 6.0, M['dark'], 3.0))          # drum axle cap
    return join('Receiver', ex)

def build_frame():
    o = _tf0(); ex = [o]
    for sgn in (1, -1):
        ex.append(kplate([(560, 606), (890, 606), (890, 630), (570, 634)], sgn, 18.0, 2.0, M['olive2'], ch=4, rim=2.0))
        ex.append(kplate([(906, 470), (972, 470), (976, 540), (910, 540)], sgn, 18.0, 1.8, M['dark'], ch=4))
        for c in ((580, 620), (880, 620), (930, 520)):
            ex.append(kpin(c, sgn, 19.6, 2.2, M['steel']))
    return join('Frame', ex)

def build_stock():
    o = _tk0(); ex = [o]
    for sgn in (1, -1):
        ex.append(kplate([(1100, 350), (1270, 346), (1270, 440), (1110, 444)], sgn, HW - 2.2, 2.6, M['olive2'], ch=8, rim=3.0))
        ex.append(kslot((1190, 470), 70, 14, sgn, HW - 1.6, 1.6, M['dark']))
        for c in ((1110, 360), (1260, 360), (1110, 430), (1260, 430), (1280, 580)):
            ex.append(kpin(c, sgn, HW - 0.2, 2.4, M['steel']))
    return join('Stock', ex)
