# SIDEARM.09 v2 parts (exec'd by build_sid.py), game id 'pistol'.  Ref: refs/weapons1/pistol.jpeg levelled by refs/myth/fit_side2.py (canvas
# sid_side.png, 2 px/mm).  Frame X = (700 - U) / 2, Z = (160 - V) / 2: the grip lands on the old palm (-11, -41), bore (suppressor axis) Z 0.
# Olive slide with lightening slots, rear serrations, a hooded red dot on a clamp plate, twisted copper cable in clips, stamped markings;
# two-tone frame (tan + olive) with a stippled grip, finger grooves, extended base pad; worn steel suppressor with knurled ends;
# bayonet module with our gear emblem and a clip-point blade.  The ref's grip logo is replaced by our own emblem (no real brand marks).
_mf = open(os.path.join(_d, 'fen_parts.py'), encoding='utf8').read(); exec(_mf.split('\ndef build_barrels')[0])
BA = 160; BB = 156; mir = (1, -1)
def ring_(u0, u1, r0, r, v, m, seg=32): return xtube('rg', [(u0, r0), (u0, r - .5), (u0 + 1, r), (u1 - 1, r), (u1, r - .5), (u1, r0), (u0, r0)], 0, v, m, seg)
HSL = [(8, 100), (12.5, 102.5), (15.4, 108), (16.2, 118), (16.2, 166), (15.4, 171)]
HFR = [(13, 166), (16, 170), (16.6, 186), (16, 202), (13.5, 212)]
def gear(u, v, r, s, y, m):
    o = []; N_ = 10; C_ = lambda a, q: (u + r * q * math.cos(a), v + r * q * math.sin(a))
    for k in range(N_):
        a0, a1 = 2 * math.pi * (k - .5) / N_, 2 * math.pi * (k + .5) / N_; am = (a0 + a1) / 2
        o.append(plt([C_(a0, .78), C_(am - .14, .78), C_(am - .1, 1), C_(am + .1, 1), C_(am + .14, .78), C_(a1, .78), C_(a1, .6), C_(am, .6), C_(a0, .6)], s, y, m, .12))
    o.append(plt([(u - r * .34, v + r * .3), (u, v - r * .4), (u + r * .34, v + r * .3)], s, y, m, .12)); return o

def build_slide():
    G, G2, D, S, W, B, E, CP, CL = M['ol'], M['ol2'], M['dk'], M['stl'], M['wh'], M['blk'], M['edg'], M['cop'], M['clip']; p = []
    SO = [(402, 110), (410, 101), (735, 100), (772, 103), (774, 166), (402, 171)]
    s_ = clip_(xpr(HSL, 398, 778, G, 0), SO, 1.2, G); xcut(s_, BB, 6.4, 396, 412)
    for s in mir:
        for a, b in ((455, 500), (515, 552)): sidecut(s_, rr(a, 110, b, 122, 6, 4), 12.0, s)
        for i in range(7): sidecut(s_, [(712 + 7 * i, 114), (716 + 7 * i, 114), (716 + 7 * i, 162), (712 + 7 * i, 162)], 15.0, s)
    sidecut(s_, rr(598, 103, 682, 130, 3, 3), 6.0, -1); p.append(s_)
    p += [bp([(420, 95), (440, 95), (443, 101), (417, 101)], 2.2, .4, D, 0), bp([(728, 86), (752, 86), (756, 101), (726, 101)], 9.0, .6, D, 0)]
    for s in mir: p += [gl([(404, 171), (774, 166)], s, 15.6, .45, E), gl([(410, 101), (735, 100)], s, 13.6, .35, E)]
    p += [btxt('AETHELRED FOUNDRY // SITE-07', 524, 140, 7.2, 1, 16.4, W, 0, .9, .02), btxt('SIDEARM.09', 690, 152, 13, 1, 16.4, W, 0, .9, .02), btxt('SR-V114389', 640, 150, 7, -1, 16.4, W, 0, .9, .02)]
    # red dot: clamp plate, hooded housing (open front/back), adjustment knobs, our triangle mark
    p.append(bp([(620, 94), (760, 94), (762, 101), (618, 101)], 12.0, .7, G2, 0))
    HO = [(625, 96), (625, 56), (638, 43), (690, 43), (700, 62), (704, 96)]; h = bp(HO, 11.5, 1.6, G, 0); cut(h, gbox('c', X(716), X(610), -8.6, 8.6, Z(90), Z(52))); p.append(h)
    p += [bp([(700, 76), (758, 80), (760, 96), (700, 96)], 10.0, 1.0, G2, 0), yc(683, 92, 5.2, 1, 9, 13.2, S, 18), yc(708, 90, 4.6, 1, 9, 12.6, S, 16), yc(740, 88, 5.0, 1, 9, 12.4, D, 16)]
    p += [plt(stroke([(683, 88), (683, 96)], 1.4), 1, 13.3, B, .2), plt([(678, 58), (690, 76), (666, 76)], 1, 11.6, W, .12), yc(640, 98, 2.2, 1, 11, 12.8, S, 12)]
    # copper cable: two twisted strands in clips along the left side
    P = [(404, 163), (440, 164), (470, 165), (505, 167), (540, 166), (565, 156), (600, 138), (630, 128), (670, 125), (710, 124), (735, 120), (748, 110)]
    for k, ph in ((0, 0), (1, math.pi)):
        st = [(u, v + 1.6 * math.sin(i * 1.7 + ph)) for i, (u, v) in enumerate(P)]; p.append(gl(st, 1, 17.2 + .9 * k, 1.05, CP))
    for u, v in ((470, 165), (540, 166), (628, 129), (722, 122)): p.append(bp(rr(u - 4, v - 7, u + 4, v + 5, 1, 2), 18.8, .5, CL, 0))
    return J('Slide', p)

def build_barrel():
    S, D = M['stl'], M['dk']
    return J('Barrel', [xtube('br', [(396, 0), (396, 6.0), (690, 6.0), (690, 0)], 0, BB, S, 28), xtube('bo', [(395, 0), (395, 2.6), (410, 2.6), (410, 0)], 0, BB, M['blk'], 16),
                        bp(rr(602, 106, 680, 128, 2, 2), 7.0, .6, S, 0)])

def build_frame():
    T_, T2, G, G2, D, S, W, B, E, ST = M['tan'], M['tn2'], M['ol'], M['ol2'], M['dk'], M['stl'], M['wh'], M['blk'], M['edg'], M['stp']; p = []
    fu = clip_(xpr(HFR, 398, 784, T_, 0), [(402, 170), (774, 165), (782, 178), (760, 212), (654, 214), (552, 212), (402, 211)], 1.0, T_); p.append(fu)
    TG = [(548, 205), (660, 205), (662, 272), (566, 274), (548, 262)]; tg = bp(TG, 8.0, 1.6, T_, 0); pcut(tg, [(570, 212), (646, 212), (652, 228), (650, 258), (578, 260), (568, 240)]); p.append(tg)
    GS = [((655, 212), (777, 176), 14.6), ((652, 250), (779, 240), 15.6), ((660, 292), (781, 300), 16.0), ((666, 330), (782, 330), 16.0), ((672, 368), (781, 366), 15.6)]
    p.append(gloft('gr', GS, G, 26, .86, 4)); p.append(bp([(762, 164), (786, 168), (788, 182), (772, 184)], 13.6, 1.0, T_, 0))
    for s in mir:
        GP = [(694, 248), (770, 240), (774, 356), (700, 360), (684, 300)]; p.append(clip_(gloft('gp', [((a[0] - 1.4, a[1]), (c[0] + 1.4, c[1]), w + .8) for a, c, w in GS], ST, 26, .86, 4), GP, .3, ST))
        for k in range(3): p.append(clip_(gloft('gb', [((a[0] - 1.4, a[1]), (c[0] + 1.4, c[1]), w + .8) for a, c, w in GS], ST, 26, .86, 4), [(660, 286 + 30 * k), (690, 286 + 30 * k), (690, 296 + 30 * k), (662, 296 + 30 * k)], .3, ST))
        p += gear(742, 334, 9, s, 17.4, W)
        p += [gl([(404, 210), (552, 210)], s, 13.6, .4, E)]
        for i in range(8):
            for j in range(3): p.append(bp(rr(542 + 6 * i, 182 + 6 * j, 545.4 + 6 * i, 185.4 + 6 * j, .6, 1), 16.9, .3, T2, 0) if (s > 0 and i + j > -1) else None)
        for u, v in ((630, 193), (648, 180)): p += [yc(u, v, 2.8, s, 14, 17.0, S, 12)]
    p = [o for o in p if o is not None]
    p += [btxt('SR-V114389', 484, 192, 8, 1, 16.9, W, 0, .9, .02), bp([(600, 184), (607, 184), (609, 201), (602, 201)], 17.2, .4, D, 0)]
    for i in range(6): p.append(bp(rr(412 + 22 * i, 207, 426 + 22 * i, 214, 1, 2), 11.0, .4, T2, 0))
    return J('Frame', p)

def build_trigger():
    return J('Trigger', [bp([(604, 208), (612, 208), (618, 222), (620, 240), (614, 256), (606, 258), (608, 244), (606, 226)], 3.2, .8, M['dk'], 0), bp([(608, 226), (612, 226), (612, 246), (608, 246)], 1.0, .2, M['stl'], 0)])
def build_slidestop():
    return J('SlideStop', [bp([(668, 167), (698, 167), (700, 175), (672, 180)], 1.4, .5, M['dk'], 17.0), mat(cyl('pin', P3(694, 173)[0:1] + (0,) if False else (X(694), Z(173)), 2.2, -17.4, 17.4, 'Y', 12), M['stl'])])
def build_magrel():
    return J('MagRelease', [bp(rr(662, 233, 690, 253, 3, 2), 17.4, .6, M['dk'], 0)])
def build_mag():
    D, S, B = M['dk'], M['stl'], M['blk']; p = [bp([(684, 176), (766, 176), (770, 370), (688, 370)], 12.6, 1.0, D, 0)]
    BP = [(674, 368), (790, 366), (794, 378), (786, 418), (690, 418), (678, 404)]; p.append(bp(BP, 17.6, 2.0, D, 0))
    for s in mir:
        for q in ([(700, 384), (720, 384), (712, 408), (694, 408)], [(728, 384), (748, 384), (740, 408), (722, 408)], [(756, 384), (776, 384), (768, 408), (750, 408)]): p.append(plt(q, s, 17.7, S, .5))
    return J('Magazine', p)
def build_supp():
    S, D, B = M['stl'], M['dk'], M['blk']; p = [xtube('sp', [(140, 7), (140, 22), (143, 24.6), (180, 24.6), (183, 26.4), (330, 26.4), (333, 24.8), (395, 24.8), (398, 20), (410, 18), (410, 7), (140, 7)], 0, BA, S, 48)]
    p.append(xtube('bo', [(139, 0), (139, 7.2), (175, 7.2), (175, 0)], 0, BA, B, 24))
    for u in list(range(146, 178, 5)) + list(range(338, 393, 5)): p.append(ring_(u, u + 2.4, 23, 25.3 if u < 200 else 25.5, BA, D, 40))
    for k in range(3): p.append(ring_(252 + 10 * k, 254 + 10 * k, 25, 26.9, BA, M['rst'], 40))
    return J('Suppressor', p)
def build_bayo():
    G, G2, D, S, W = M['ol'], M['ol2'], M['dk'], M['stl'], M['wh']; p = []
    BO = [(420, 232), (440, 214), (540, 212), (552, 222), (552, 290), (530, 302), (470, 302), (432, 312), (420, 300)]; p.append(bp(BO, 17.0, 2.4, G, 0))
    for s in mir:
        p += gear(505, 258, 18, s, 17.6, W) if s > 0 else []
        p += [plt([(446, 222), (530, 220), (540, 232), (446, 232)], s, 17.5, G2, .5), yc(455, 222, 3.0, s, 15, 18.6, S, 14), yc(500, 220, 3.0, s, 15, 18.6, S, 14), yc(445, 250, 8.4, s, 15, 19.8, D, 20), yc(445, 250, 3.6, s, 15, 20.4, S, 12), yc(430, 282, 6, s, 15, 19.0, D, 18)]
        p.append(plt(rr(450, 270, 490, 292, 3, 3), s, 17.4, G2, .5))
    p.append(bp(rr(536, 226, 557, 266, 3, 2), 18.6, .6, D, 0))
    return J('BayoModule', p)
def build_blade():
    BL = [(225, 257), (300, 247), (380, 241), (442, 240), (442, 298), (330, 311), (262, 292), (236, 270)]; b = bp(BL, 2.2, .8, M['bl'], 0); pcut(b, rr(320, 251, 372, 262, 5, 3))
    return J('Blade', [b, bp([(236, 270), (262, 292), (330, 311), (442, 298), (442, 302), (330, 315), (258, 296), (232, 272)], 1.0, .3, M['edg'], 0)])

def fat(O):
    for n, k in dict(Slide=1.3, Frame=1.32, Magazine=1.3, MagRelease=1.3, SlideStop=1.3, Trigger=1.2, Barrel=1.0, BayoModule=1.15).items():
        for v in O[n].data.vertices: v.co.y *= k
def build_all():
    materials(); O = {}
    for n, f in (('Slide', build_slide), ('Barrel', build_barrel), ('Frame', build_frame), ('Trigger', build_trigger), ('SlideStop', build_slidestop), ('MagRelease', build_magrel),
                 ('Magazine', build_mag), ('Suppressor', build_supp), ('BayoModule', build_bayo), ('Blade', build_blade)):
        O[n] = f(); O[n].name = n; print('BUILT', n, len(O[n].data.polygons), flush=True)
    O['OpticLens'] = join('OpticLens', [bp([(658, 52), (662, 52), (662, 90), (658, 90)], 8.6, .2, M['lens'], 0)])
    O['OpticDot'] = J('OpticDot', [blob('od', 659, 71, 0, .9, .9, .9, M['dot'], 8)])
    fat(O); tri_report(O)
    return finish(O, 'Sidearm09', {'OpticLens': 'Slide', 'OpticDot': 'Slide'},
                  {'Trigger': P3(608, 208), 'SlideStop': P3(698, 173), 'MagRelease': P3(676, 243), 'Magazine': P3(728, 184), 'Suppressor': P3(408, 160)})
