# PORTABLE ANTI-MATTER v2 parts (exec'd by build_pam.py), game id 'charge'.  Ref: refs/weapons1/charge.jpeg levelled by refs/myth/fit_side2.py
# (canvas pam_side.png, 2 px/mm).  Frame X = (845 - U) / 2, Z = (258 - V) / 2: the grip palm lands on the old gun's palm (-65, -66), bore ~0.
# Dark gunmetal shroud with a hammered-bronze skin, open coil window (8 glowing coils) in a lattice plate, X-braced vents, carbon handguard
# tiles, violet glow strip; bronze fin over the receiver, glowing chamber cell, rune labels; carbon grip on a skeleton foot frame with a
# loop; slanted crystal magazine in an engraved bronze cage; skeleton stock with strut and ribbed butt; red-dot hood on a rail.
_mf = open(os.path.join(_d, 'fen_parts.py'), encoding='utf8').read(); exec(_mf.split('\ndef build_barrels')[0])
BA = 255; mir = (1, -1)
def ring_(u0, u1, r0, r, v, m, seg=32): return xtube('rg', [(u0, r0), (u0, r - .7), (u0 + 1.4, r), (u1 - 1.4, r), (u1, r - .7), (u1, r0), (u0, r0)], 0, v, m, seg)
def off(p, d): return [(w + d, v) for w, v in p]
def skin(prof, poly, d, m, b=.7):
    us = [p[0] for p in poly]; return clip_(xpr(off(prof, d), min(us) - 2, max(us) + 2, m, 0), poly, b, m)
D_ = (-0.42, 0.907); N_ = (0.907, 0.42)                                   # magazine axis (canvas, down-forward) and its normal
def mp(t, w): return (770 + D_[0] * t + N_[0] * w, 300 + D_[1] * t + N_[1] * w)
def mquad(t0, t1, w0, w1): return [mp(t0, w0), mp(t0, w1), mp(t1, w1), mp(t1, w0)]
HS = [(12, 176), (20, 180), (25, 190), (27, 204), (27, 296), (25.5, 318), (24, 344), (24, 404), (21, 418), (16, 424)]
WIN = rr(218, 232, 446, 284, 8, 4)

def build_shroud():
    G, G2, Z_, Z2, C, B, E, W, S = M['gm'], M['gm2'], M['brz'], M['brz2'], M['cf'], M['blk'], M['edg'], M['eng'], M['stl']; p = []
    OU = [(196, 178), (700, 176), (770, 198), (792, 262), (744, 350), (702, 390), (560, 390), (524, 424), (205, 424)]
    c_ = clip_(xpr(HS, 190, 800, G, 0), OU, 1.6, G); pcut(c_, WIN); xcut(c_, BA, 11.0, 190, 800); p.append(c_)
    BZ = [(200, 190), (705, 186), (766, 206), (788, 262), (748, 345), (702, 386), (560, 386), (522, 345), (205, 342)]
    bz = skin(HS, BZ, 1.4, Z_, 1.0); pcut(bz, WIN)
    for i in range(4): a = 228 + 92 * i; [sidecut(bz, [(a, 184 + 14), (a + 70, 198), (a + 62, 212), (a + 6, 212)], 26.0, s) for s in mir]; [sidecut(bz, [(a, 316), (a + 64, 316), (a + 72, 330), (a + 6, 330)], 26.0, s) for s in mir]
    p.append(bz)
    for s in mir:
        # lattice plate around the coil window: slot rows and the X-brace
        LT = rr(206, 206, 516, 304, 5, 3); lt = bp(LT, 1.4, .6, G2, s * 28.9); pcut(lt, WIN)
        for i in range(7): a = 232 + 27 * i; pcut(lt, rr(a, 212, a + 16, 224, 3, 2)); pcut(lt, rr(a, 288, a + 16, 299, 3, 2))
        for q in ([(456, 212), (506, 212), (481, 250)], [(456, 298), (506, 298), (481, 260)], [(452, 216), (452, 294), (476, 255)], [(510, 216), (510, 294), (486, 255)]): pcut(lt, q)
        p += [lt, gl(cl(WIN), s, 29.0, .8, E), yc(481, 255, 3.2, s, 27, 30.6, S, 14), yc(481, 255, 1.2, s, 27, 30.8, B, 6)]
        # hex panel, engraved border, rune band, screws
        HX = [(530, 232), (700, 226), (742, 262), (706, 336), (562, 336), (532, 308)]; p += [plt(HX, s, 28.0, G2, .5), gl(cl(HX), s, 28.6, .6, W), bp([(552, 246), (692, 242), (722, 264), (696, 322), (572, 322), (552, 302)], 1.0, .6, G, s * 28.9)]
        p += [gl([(520, 300), (560, 340), (700, 342)], s, 28.6, .6, W), gl([(526, 352), (562, 384), (702, 384)], s, 28.4, .5, W)]
        p += [btxt('YVM KIFF RHAW', 630, 198, 11, s, 28.6, W, 0, .9, .03), btxt('XNRSA VMR', 600, 360, 9, s, 28.4, W, 0, .9, .03)]
        for u, v in ((213, 210), (213, 292), (520, 300), (700, 352), (606, 343), (740, 262)): p += [yc(u, v, 3.6, s, 26, 29.6, S, 16), yc(u, v, 1.4, s, 26, 29.8, B, 6)]
        # carbon handguard tiles and the chin lip
        for i in range(6): a = 238 + 44 * i; p.append(bp(rr(a, 362, a + 38, 414, 4, 3), 1.2, .6, C, s * 25.6))
        p += [gl([(205, 346), (520, 346)], s, 26.6, .5, E), gl([(206, 419), (522, 419)], s, 19.6, .5, E)]
    # front cap with the badge and the muzzle hole
    CAP = [(92, 182), (190, 178), (214, 205), (214, 300), (205, 360), (186, 480), (162, 478), (150, 420), (110, 372), (100, 300), (92, 240)]
    cp = clip_(xpr([(17, 180), (26, 186), (30, 200), (30, 300), (27.5, 330), (23, 370), (16, 480)], 86, 220, G, 0), CAP, 2.4, G); xcut(cp, BA, 12.0, 80, 220); p.append(cp)
    for s in mir:
        p += [bp([(118, 228), (140, 216), (164, 228), (164, 268), (140, 280), (118, 268)], 1.4, .8, Z_, s * 30.6), gl(cl([(126, 236), (154, 236), (140, 262)]), s, 32.0, .7, W)]
        p += [bp([(196, 182), (214, 205), (214, 300), (196, 300)], 1.0, .6, S, s * 30.4), yc(176, 316, 3.0, s, 28, 31.6, S, 14), yc(184, 470, 2.6, s, 13, 17.6, S, 14)]
    # top rail with teeth
    r_ = bp([(190, 140), (692, 140), (692, 178), (190, 178)], 12.0, 1.0, G2, 0)
    cut(r_, *[gbox('c', X(u + 10), X(u), -14, 14, Z(146), Z(132)) for u in range(196, 684, 22)]); p.append(r_)
    # charging capsule under the handguard
    p += [xtube('cps', [(526, 0), (526, 13), (530, 15), (566, 15), (570, 13), (570, 0)], 0, 440, G2, 28), ring_(540, 548, 12, 16, 440, Z_, 28), bp([(520, 418), (560, 418), (560, 432), (520, 432)], 10, 1.0, G2, 0)]
    return J('Shroud', p)

def build_glowstrip():
    return J('GlowStrip', [gl([(208, 342), (520, 346), (560, 352), (640, 414), (664, 416)], s, 26.9, 1.3, M['glow']) for s in mir] + [gl([(700, 386), (748, 345)], s, 28.0, .9, M['glow']) for s in mir])

def build_barrel():
    S, G2, B = M['stl'], M['gm2'], M['blk']; p = []
    p.append(xtube('core', [(96, 0), (96, 9.4), (780, 9.4), (780, 0)], 0, BA, G2, 32))
    p += [xtube('mz', [(56, 9), (56, 15.2), (60, 16.4), (96, 16.4), (96, 9)], 0, BA, S, 36), xtube('fl', [(94, 9), (94, 21), (98, 22.4), (112, 22.4), (112, 9)], 0, BA, G2, 36), xtube('bo', [(55, 0), (55, 9.2), (70, 9.2), (70, 0)], 0, BA, B, 28)]
    for u in (226, 452): p.append(ring_(u - 6, u + 6, 9, 14, BA, S, 32))
    return J('Barrel', p)

def build_recv():
    G, G2, Z_, Z2, C, B, E, W, S = M['gm'], M['gm2'], M['brz'], M['brz2'], M['cf'], M['blk'], M['edg'], M['eng'], M['stl']; p = []
    HR = [(11, 170), (19, 174), (24, 184), (26, 200), (26, 296), (24.5, 316), (24, 376)]
    RO = [(700, 178), (800, 172), (1045, 178), (1062, 196), (1062, 332), (1002, 336), (1000, 376), (900, 380), (800, 378), (790, 380), (744, 352), (790, 262)]
    r_ = clip_(xpr(HR, 690, 1070, G, 0), RO, 1.4, G); xcut(r_, 228, 13.4, 848, 960); [sidecut(r_, rr(850, 200, 952, 256, 10, 4), 12.0, s) for s in mir]; p.append(r_)
    # bronze fin over the top, front rune plate, rear hammered plate
    p.append(bp([(790, 172), (1000, 166), (1064, 176), (1000, 194), (806, 198)], 22.0, 2.0, Z_, 0))
    for s in mir:
        FP = [(772, 198), (832, 188), (852, 202), (852, 262), (802, 264), (788, 232)]; p += [bp(FP, 1.6, 1.0, Z_, s * 26.4), gl(cl(rr(800, 200, 836, 252, 12, 4)), s, 28.2, .5, W), btxt('ARV', 818, 226, 9, s, 28.2, W, 70, .9, .03)]
        p += [bp([(965, 240), (1052, 240), (1052, 300), (935, 300)], 1.6, 1.0, Z_, s * 26.4)] + [yc(u, v, 2.6, s, 25, 28.6, S, 14) for u, v in ((975, 250), (1040, 250), (950, 290), (1040, 290))]
        p += [gl(cl(rr(850, 200, 952, 256, 10, 4)), s, 26.2, .7, E), bp([(855, 318), (1000, 318), (1000, 336), (845, 336)], 1.0, .6, Z_, s * 25.2), btxt('MRVS-I', 930, 327, 8, s, 27.6, W, 0, .9, .02)]
        for u in range(812, 1002, 30): p.append(yc(u, 296, 2.2, s, 24, 27.0, S, 12))
    # chamber cell and the bolt-tube end cap
    p += [ring_(938, 962, 12, 15, 228, S, 32), xtube('ec', [(1040, 0), (1040, 16), (1046, 17.4), (1092, 17.4), (1098, 14), (1098, 0)], 0, 222, G2, 32), ring_(1060, 1066, 15, 18.6, 222, S, 32)]
    # trigger guard + grip + foot frame with loop and rune bar
    p.append(bp([(785, 372), (800, 372), (800, 436), (890, 436), (902, 380), (912, 380), (900, 452), (785, 452)], 6.0, 1.4, G2, 0))
    GS = [((932, 342), (1000, 334), 15.0), ((944, 400), (1014, 400), 16.0), ((954, 460), (1020, 466), 16.0), ((962, 520), (1022, 522), 15.4), ((968, 560), (1018, 562), 14.0)]
    p.append(gloft('gr', GS, C, 26, .7, 4))
    for s in mir: p.append(clip_(gloft('gp', [((a[0] - 1.6, a[1]), (c[0] + 1.6, c[1]), w + .9) for a, c, w in GS], M['cf2'], 26, .7, 4), [(980, 380), (1014, 400), (1020, 520), (1016, 556), (990, 556)], .4, M['cf2']))
    FR = [(728, 543), (1046, 543), (1076, 560), (1076, 700), (1060, 708), (652, 708)]; fr = bp(FR, 14.0, 2.4, G, 0); pcut(fr, rr(972, 606, 1048, 688, 10, 4)); p.append(fr)
    for s in mir:
        p += [bp([(762, 563), (1040, 563), (1040, 604), (762, 604)], 1.4, .8, Z_, s * 14.4), btxt('PVNKIY DEM THERTO', 900, 584, 11, s, 15.9, W, 0, .9, .03), gl([(748, 546), (1044, 546)], s, 14.2, .5, E)]
        p += [bp([(880, 546), (1040, 546), (1040, 560), (880, 560)], .8, .4, S, s * 14.4)] + [yc(u, v, 3.0, s, 12, 15.6, S, 14) for u, v in ((790, 622), (1000, 610), (790, 690), (930, 690))]
    return J('Receiver', p)

def build_glowcham():
    return J('GlowChamber', [xtube('gc', [(852, 0), (852, 11.6), (936, 11.6), (936, 0)], 0, 228, M['glow'], 32)] + [ring_(860 + 12 * i, 864 + 12 * i, 11, 12.6, 228, M['gm2'], 28) for i in range(6)])
def build_glowtext():
    o = []
    for s in mir: o += [bp(rr(792, 270, 856, 282, 6, 4), .5, .2, M['glow'], s * 26.6), btxt('VAP RTY', 818, 323, 12, s, 27.8, M['glow'], 0, .9, .03)]
    return J('GlowText', o)

def build_mag():
    G, G2, Z_, W, S, B = M['gm'], M['gm2'], M['brz'], M['eng'], M['stl'], M['blk']; p = []
    MG = [mp(0, -62), mp(0, 62), mp(396, 62), mp(420, 40), mp(426, -20), mp(410, -62)]
    m_ = bp(MG, 17.0, 2.4, G, 0)
    for t0, t1 in ((150, 270), (290, 390)): pcut(m_, mquad(t0, t1, -36, 30))
    p.append(m_)
    for s in mir:
        for t0, t1 in ((150, 270), (290, 390)):
            CG = mquad(t0 - 14, t1 + 14, -50, 44); cg = bp(CG, 1.6, .8, Z_, s * 17.6); pcut(cg, mquad(t0, t1, -36, 30)); p.append(cg)
            for k in range(3): tt = t0 + (t1 - t0) * (k + 1) / 4; p.append(bp(mquad(tt - 5, tt + 5, -36, 30), 1.0, .4, Z_, s * 16.4))
        p += [gl([mp(120, -56), mp(404, -56)], s, 17.8, .6, W), gl([mp(120, 56), mp(392, 56)], s, 17.8, .6, W)] + [yc(*mp(t, w), 2.4, s, 16, 19.2, S, 12) for t, w in ((140, -46), (140, 40), (400, -46), (282, -46))]
    p.append(bp([mp(392, -66), mp(392, 66), mp(428, 44), mp(432, -24), mp(420, -66)], 19.0, 2.0, Z_, 0))
    return J('Magazine', p)
def build_cell():
    o = []
    for t0, t1 in ((150, 270), (290, 390)):
        c = [mp(t0 + 6, -4), mp(t0 + 20, -26), mp(t1 - 20, -26), mp(t1 - 6, -4), mp(t1 - 20, 20), mp(t0 + 20, 20)]; o.append(bp(c, 9.0, 3.0, M['cry'], 0))
    o.append(bp([mp(130, -6), mp(130, 2), mp(410, 2), mp(410, -6)], 4.0, 1.0, M['cry'], 0))
    return J('GlowCell', o)

def build_stock():
    G, G2, Z_, C, W, S, B, R = M['gm'], M['gm2'], M['brz'], M['cf'], M['eng'], M['stl'], M['blk'], M['rub']; p = []
    p += [xtube('tb', [(1040, 0), (1040, 12.6), (1300, 12.6), (1300, 0)], 0, 284, G2, 32), ring_(1100, 1110, 12, 14.4, 284, S, 32)]
    COL = [(1040, 262), (1110, 262), (1136, 330), (1090, 346), (1050, 330)]; co = bp(COL, 20.0, 2.0, Z_, 0); [sidecut(co, rr(1062, 268, 1076, 304, 4, 2), 16, s) for s in mir]; p.append(co)
    p.append(bp([(1120, 262), (1300, 270), (1324, 300), (1180, 302), (1134, 284)], 18.0, 3.2, C, 0))
    p.append(bp([(1176, 262), (1252, 264), (1300, 270), (1324, 300), (1270, 302)], 18.6, 2.6, Z_, 0))
    ST = [(1135, 292), (1186, 292), (1292, 470), (1342, 470), (1342, 506), (1256, 506), (1140, 322)]; p.append(bp(ST, 14.0, 3.2, Z_, 0))
    for s in mir: p += [plt([(1160, 316), (1180, 316), (1272, 470), (1252, 470)], s, 14.2, G2, .6), gl(cl(ST), s, 14.2, .5, W), yc(1300, 490, 3.0, s, 12, 15.8, S, 14), yc(1094, 300, 3.0, s, 18, 21.6, S, 14), btxt('K', 1288, 278, 12, s, 18.8, W, 0, .9, .03)]
    BT = [(1282, 296), (1370, 298), (1388, 318), (1388, 506), (1300, 508), (1302, 470), (1302, 330)]; p.append(bp(BT, 20.0, 3.6, G, 0))
    for i in range(9): p.append(bp(rr(1378, 330 + 18 * i, 1392, 340 + 18 * i, 2, 2), 14, .6, R, 0))
    for s in mir: p += [plt(rr(1318, 340, 1350, 480, 6, 3), s, 20.2, G2, .5), yc(1310, 320, 3.0, s, 18, 21.6, S, 14)]
    return J('Stock', p)
def build_glowstock():
    return J('GlowStock', [bp(rr(1324, 360, 1344, 460, 6, 3), .5, .2, M['glow'], s * 20.8) for s in mir])

def build_sight():
    G, G2, S, B = M['gm'], M['gm2'], M['stl'], M['blk']; p = []
    p.append(bp([(662, 148), (832, 148), (832, 166), (662, 166)], 14.0, 3.0, G2, 0))
    HO = [(655, 52), (663, 44), (735, 44), (762, 100), (762, 150), (655, 150)]; h = bp(HO, 15.0, 4.6, G, 0)
    cut(h, gbox('c', X(740), X(640), -11.5, 11.5, Z(138), Z(56))); p.append(h)
    p.append(bp([(758, 124), (826, 124), (834, 134), (834, 150), (758, 150)], 12.0, 3.2, G, 0))
    for s in mir: p += [yc(u, 157, 2.6, s, 12, 15.6, S, 14) for u in (680, 815)] + [yc(785, 138, 5.0, s, 11, 15.4, S, 18), yc(785, 138, 2.0, s, 11, 15.8, B, 8), yc(812, 138, 4.0, s, 11, 15.0, S, 16)]
    return J('Sight', p)

def fat(O):
    for n, k in dict(Shroud=1.12, Receiver=1.12, Stock=1.08, Magazine=1.1, GlowStrip=1.12, GlowText=1.12, GlowCell=1.1, GlowStock=1.08, GlowChamber=1.12, Safety=1.12).items():
        for v in O[n].data.vertices: v.co.y *= k
def build_all():
    materials(); O = {}
    for n, f in (('Shroud', build_shroud), ('Barrel', build_barrel), ('Receiver', build_recv), ('Magazine', build_mag), ('Stock', build_stock), ('Sight', build_sight),
                 ('GlowStrip', build_glowstrip), ('GlowChamber', build_glowcham), ('GlowText', build_glowtext), ('GlowCell', build_cell), ('GlowStock', build_glowstock)):
        O[n] = f(); O[n].name = n; print('BUILT', n, len(O[n].data.polygons), flush=True)
    for i in range(8): u = 240 + 26 * i; O['GlowCoil%d' % (i + 1)] = J('GlowCoil%d' % (i + 1), [bp(rr(u - 7, 236, u + 7, 280, 6, 3), 19.0, 2.0, M['glow'], 0)])
    O['Trigger'] = J('Trigger', [bp([(876, 374), (888, 374), (892, 400), (888, 420), (880, 432), (874, 430), (880, 414), (880, 398)], 3.4, 1.0, M['stl'], 0)])
    O['Safety'] = J('Safety', [bp([(1004, 300), (1030, 300), (1034, 308), (1030, 316), (1004, 316)], 27.6, .6, M['brz'], 0)])
    O['OpticLens'] = join('OpticLens', [bp([(698, 60), (702, 60), (702, 134), (698, 134)], 11.4, .3, M['lens'], 0)])
    O['OpticDot'] = J('OpticDot', [blob('od', 701, 97, 0, 1.4, 1.4, 1.4, M['dot'], 8)])
    fat(O); tri_report(O)
    par = dict(GlowStock='Stock', OpticLens='Sight', OpticDot='Sight', GlowStrip='Shroud', GlowChamber='Receiver', GlowText='Receiver', GlowCell='Magazine')
    for i in range(8): par['GlowCoil%d' % (i + 1)] = 'Barrel'
    O = finish(O, 'AntiMatter', par, {'Trigger': P3(882, 384), 'Safety': P3(1017, 308), 'Magazine': P3(757, 335)})
    for c, pn in (('GlowCell', 'Magazine'),):                      # finish() parents without an inverse: put the child back under its parent
        pl = O[pn].location.copy()
        for v in O[c].data.vertices: v.co -= pl
    return O
