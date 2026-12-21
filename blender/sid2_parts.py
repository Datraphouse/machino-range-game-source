# SIDEARM.09 v2 parts, Speedster method (exec'd by build_sid.py). px = refs/myth/sid_side.png (2 px/mm), X = (700 - u) / 2, Z = (160 - v) / 2.
# Ref parts: olive slide (chamfered top, front taper, two lightening slots, rear serrations, ejection port, front sight) with stamped
# "AETHELRED FOUNDRY // SITE-07" + painted "SIDEARM.09" + serial; twisted copper cable in four clips; hooded red dot on a clamp plate with
# windage knobs and our triangle mark; tan frame / dust cover with serial and stippled pad, takedown lever, slide stop, pins; olive stippled
# grip with finger grooves, thumb rest and our gear emblem (the ref's maker logo is not copied); flared mag base pad with cut chevrons;
# worn steel suppressor (knurled front + rear collars, scratched/rusted tube, bore); bayonet module (screws, gear emblem, pivot) + clip-point
# blade with fuller.  Moving: Trigger, SlideStop, MagRelease, Magazine, Suppressor (attach).
exec(open(os.path.join(_d, 'spd_parts.py'), encoding='utf8').read().split('\ndef cp3')[0])
BV = 160
HS, HF, HG = 22.0, 23.5, 25.0                                     # slide / frame / grip half-widths (wide-not-flat rule)
def sl(pts, hw, ch, m, r=4, yc=0.0): return slab('s', pts, hw, ch, m, r, yc)
def knurlring(u0, u1, r, m, n=40, step=3):                          # knurled collar: alternating raised rings
    out = []
    for u in range(int(u0), int(u1), step):
        out.append(mat(plathe('kr', [(X(u), r - 1.2), (X(u), r), (X(u + step * .55), r), (X(u + step * .55), r - 1.2)], n, Z(BV)), m))
    return out
def gear2(u, v, R, s, y, m, teeth=10):                             # our own gear emblem (ring of teeth + centre wedge)
    o = []
    for k in range(teeth):
        a = 2 * math.pi * k / teeth; c, sn = math.cos(a), math.sin(a); t = 0.22
        P = [(u + R * .66 * math.cos(a - t), v + R * .66 * math.sin(a - t)), (u + R * math.cos(a - t * .6), v + R * math.sin(a - t * .6)),
             (u + R * math.cos(a + t * .6), v + R * math.sin(a + t * .6)), (u + R * .66 * math.cos(a + t), v + R * .66 * math.sin(a + t))]
        o.append(PL(P, s, y, m, 0.5, 0.1))
    o.append(loopl(circ(u, v, R * .58, 20), s * (y + .3), m, 0.55)); o.append(PL([(u - R * .3, v + R * .25), (u, v - R * .38), (u + R * .3, v + R * .25)], s, y, m, 0.5, 0.1))
    return o

def build_slide():
    p = []
    S = OL('Slide', [(400, 106, 171, HS - 4, 5, 2), (408, 101, 171, HS - 1.5, 7, 2.5), (430, 100, 171, HS, 8, 3), (700, 100, 168, HS, 8, 3),
                     (735, 100, 166, HS, 8, 3), (768, 102, 166, HS - 1, 7, 3), (776, 108, 166, HS - 3, 5, 2.5)], M['ol'], 0.5)
    through(S, rrect(396, 150, 414, 168, 6), ch=0.6, hw=7)      # muzzle opening in the slide nose
    for s in (1, -1):
        dside_slots(S, s, HS, [(455, 110, 500, 122), (515, 110, 552, 122)], depth=3.0, r=5)
        dside_slots(S, s, HS, [(708 + 7 * i, 118, 712 + 7 * i, 160) for i in range(7)], depth=1.6, r=1.5)
    pocket(S, rrect(600, 101, 684, 128, 3), HS, depth=4.0, sides=(-1,), ch=0.6)  # ejection port (right side)
    p.append(S)
    p.append(sl([(418, 94), (442, 94), (446, 101), (414, 101)], 2.4, 0.6, M['dk'], 2))                      # front sight
    p.append(sl([(728, 88), (754, 88), (758, 101), (724, 101)], 9.0, 1.0, M['dk'], 2))                       # rear sight
    for s in (1, -1):
        y = s * HS
        p.append(line([(404, 170), (774, 166)], y, M['ol2'], 0.5))                                             # slide/frame parting line
        for a, b in ((455, 500), (515, 552)): p.append(loopl(rrect(a - 2, 108, b + 2, 124, 6), y, M['ol2'], 0.35))
        p += dscrews([(420, 160)], s, HS, 1.6, M['stl'], 0.8)
    p.append(text_plate('AETHELRED FOUNDRY // SITE-07', 525, 140, 8, 1, HS + .05, M['wh']))
    p.append(text_plate('SIDEARM.09', 662, 152, 15, 1, HS + .05, M['wh']))
    p.append(text_plate('SR-V114389', 640, 150, 8, -1, HS + .05, M['wh']))
    # red dot: clamp plate, hooded housing with an open window, knobs, triangle mark
    p.append(sl([(618, 93), (762, 93), (764, 101), (616, 101)], 13.0, 1.4, M['ol2'], 2))
    h = sl([(625, 96), (625, 56), (638, 43), (690, 43), (700, 62), (704, 96)], 12.5, 2.4, M['ol'], 4); through(h, rrect(633, 52, 678, 90, 6), ch=0.8, hw=40); p.append(h)
    p.append(sl([(700, 74), (756, 80), (760, 96), (700, 96)], 10.5, 1.6, M['ol2'], 3))
    for u, v, r in ((684, 90, 5.2), (708, 88, 4.6), (740, 86, 5.0)):
        p.append(mat(bevel(cyl('kn', (X(u), Z(v)), r * MMPX * 2, 10.0, 13.6, 'Y', 18), 0.4, 1), M['stl'] if u < 730 else M['dk']))
        p.append(line([(u, v - r + 1), (u, v + r - 1)], 13.7, M['blk'], 0.35))
    p.append(PL([(690, 56), (698, 72), (682, 72)], 1, 12.5, M['wh'], 0.4, 0.1))
    p += dscrews([(640, 97), (748, 97)], 1, 13.0, 2.0, M['stl'], 1.0)
    # twisted copper cable in clips on the near side
    P = [(404, 163), (440, 164), (470, 165), (505, 167), (540, 166), (565, 156), (600, 138), (630, 128), (670, 125), (710, 124), (735, 120), (748, 110)]
    for k, ph in ((0, 0), (1, math.pi)): p.append(line([(u, v + 1.8 * math.sin(i * 1.7 + ph)) for i, (u, v) in enumerate(P)], HS + 1.3 + .9 * k, M['cop'], 1.05))
    for u, v in ((470, 165), (540, 166), (628, 129), (722, 122)): p.append(PL(rrect(u - 4, v - 8, u + 4, v + 6, 1), 1, HS + 2.6, M['clip'], 0.9, 0.2))
    return J('Slide', snap2(p))

def build_barrel():
    return J('Barrel', [mat(plathe('br', [(X(396), 0), (X(396), 6.0), (X(690), 6.0), (X(690), 0)], 20, Z(156)), M['stl']), mat(plathe('bo', [(X(395), 0), (X(395), 2.6), (X(410), 2.6), (X(410), 0)], 14, Z(156)), M['blk'])])

def build_frame():
    p = []
    F = OL('fr', [(402, 168, 211, HF - 3, 2, 4), (420, 168, 212, HF - 1, 2, 5), (548, 168, 212, HF, 2, 5), (700, 168, 214, HF, 2, 5), (782, 166, 186, HF - 2, 2, 4)], M['tan'], 0.3)
    through(F, [(560, 212), (652, 212), (654, 232), (650, 258), (582, 262), (562, 240)], ch=0.8, hw=60); p.append(F)
    tg = sl([(548, 206), (662, 206), (664, 272), (566, 276), (548, 262)], 9.0, 2.0, M['tan'], 6); through(tg, [(570, 212), (648, 212), (652, 230), (650, 260), (578, 262), (568, 240)], ch=0.6, hw=30); p.append(tg)
    for i in range(6): p.append(sl(rrect(412 + 22 * i, 208, 426 + 22 * i, 215, 2), HF - 1.5, 1.0, M['tan'], 2))                 # rail slots underneath
    GS = [((654, 214), (772, 178), HG - 3), ((648, 246), (775, 236), HG), ((660, 276), (777, 270), HG + .5), ((652, 302), (778, 300), HG + .5), ((664, 330), (778, 330), HG + .5), ((660, 352), (776, 352), HG), ((672, 372), (773, 370), HG - .5)]
    p.append(gloft('Grip', GS, M['ol'], 26, .84, 4)); p.append(sl([(760, 166), (782, 168), (784, 182), (770, 186)], HF - 4, 2.0, M['tan'], 3))     # beavertail
    for s in (1, -1):
        y = s * HF
        k_ = dknurl(542, 590, 182, 200, s, HF, 8, M['tan'], vertical=True, t=1.0, rib=0.6); p += k_ if isinstance(k_, list) else [k_]
        p += dscrews([(630, 193), (648, 180), (520, 196)], s, HF, 1.6, M['stl'], 0.8)
        p.append(line([(404, 210), (548, 210)], y, M['ol2'], 0.4))
        p.append(sl([(600, 182), (607, 182), (609, 202), (602, 202)], HF + 1.0, 0.6, M['dk'], 1))                                 # takedown lever
        for P_ in ([(692, 250), (764, 240), (768, 356), (700, 360), (684, 300)],):
            p.append(PL(P_, s, HG + .4, M['stp'], 1.2, 0.4)); p.append(loopl(inset(P_, -1.5), s * (HG + 1.2), M['ol2'], 0.5))
        p += gear2(738, 334, 9, s, HG + 1.7, M['wh'])
        p.append(sl([(724, 236), (748, 230), (752, 248), (728, 252)], HG + 2.0, 0.8, M['dk'], 2))                                  # thumb rest
    p.append(text_plate('SR-V114389', 484, 192, 9, 1, HF + .05, M['wh']))
    return J('Frame', snap2(p))

def build_trigger():
    return J('Trigger', [sl([(604, 208), (612, 208), (618, 222), (620, 240), (614, 256), (606, 258), (608, 244), (606, 226)], 3.2, 0.9, M['dk'], 3),
                         sl([(608, 226), (612, 226), (612, 246), (608, 246)], 1.0, 0.2, M['stl'], 1)])
def build_slidestop():
    p = [sl([(668, 166), (698, 166), (700, 175), (672, 180)], 1.6, 0.5, M['dk'], 2, HF + 0.6), sl([(668, 166), (698, 166), (700, 175), (672, 180)], 1.6, 0.5, M['dk'], 2, -(HF + 0.6))]
    p.append(mat(bevel(cyl('pin', (X(694), Z(172)), 2.0, -HF - 1.6, HF + 1.6, 'Y', 12), 0.3, 1), M['stl']))
    return J('SlideStop', p)
def build_magrel():
    return J('MagRelease', [sl(rrect(662, 232, 690, 254, 4), HG + 1.0, 1.0, M['dk'], 3)])
def build_mag():
    p = [sl([(682, 176), (758, 176), (762, 372), (686, 372)], HG - 5, 1.5, M['dk'], 4)]
    bp_ = sl([(672, 368), (774, 366), (778, 378), (770, 420), (686, 420), (676, 404)], HG + 1.5, 3.0, M['dk'], 5); p.append(bp_)
    for s in (1, -1):
        for q in ([(700, 384), (720, 384), (712, 408), (694, 408)], [(728, 384), (748, 384), (740, 408), (722, 408)], [(756, 384), (776, 384), (768, 408), (750, 408)]):
            p.append(PL(q, s, HG + 1.5, M['stl'], 0.6, 0.2))
        p.append(line([(678, 380), (792, 378)], s * (HG + 1.5), M['stl'], 0.4))
    return J('Magazine', snap2(p))
def build_supp():
    S_, D = M['stl'], M['dk']; p = []
    p.append(mat(plathe('sp', [(X(140), 7), (X(140), 22), (X(143), 24.6), (X(180), 24.6), (X(184), 26.2), (X(330), 26.2), (X(334), 24.8), (X(395), 24.8), (X(398), 20), (X(410), 18), (X(410), 7), (X(140), 7)], 40, Z(BV)), S_))
    p.append(mat(plathe('bo', [(X(139), 0), (X(139), 7.2), (X(175), 7.2), (X(175), 0)], 20, Z(BV)), M['blk']))
    p += knurlring(146, 178, 25.6, D); p += knurlring(338, 394, 26.0, D)
    for u in (250, 262, 274): p.append(mat(plathe('rr', [(X(u), 26.0), (X(u), 26.8), (X(u + 2), 26.8), (X(u + 2), 26.0)], 40, Z(BV)), M['rst']))
    for u, a in ((300, .4), (226, -.6), (282, 2.3)): p.append(mat(plathe('sc', [(X(u), 26.0), (X(u), 26.5), (X(u + 14), 26.5), (X(u + 14), 26.0)], 40, Z(BV)), M['rst'])) if False else None
    return J('Suppressor', p)
def build_bayo():
    p = []
    B_ = sl([(420, 232), (440, 214), (540, 212), (552, 222), (552, 290), (530, 302), (470, 302), (432, 312), (420, 300)], 18.0, 3.0, M['ol'], 5)
    p.append(B_)
    p.append(sl([(440, 214), (540, 212), (546, 220), (440, 222)], 15.0, 1.0, M['ol2'], 2))                                       # rail clamp lip
    for s in (1, -1):
        y = s * 18.0
        p.append(PL([(446, 222), (530, 220), (540, 232), (446, 232)], s, 18.0, M['ol2'], 1.0, 0.3))
        p += dscrews([(455, 224), (500, 222), (530, 296)], s, 18.0, 3.0, M['stl'], 1.2)
        p.append(mat(bevel(cyl('pv', (X(445), Z(250)), 4.2, s * 18.0, s * 21.0, 'Y', 20), 0.5, 1), M['dk']))
        p.append(mat(bevel(cyl('pc', (X(445), Z(250)), 1.8, s * 20.5, s * 22.0, 'Y', 12), 0.3, 1), M['stl']))
        p.append(mat(bevel(cyl('pr', (X(430), Z(282)), 3.0, s * 18.0, s * 20.2, 'Y', 16), 0.4, 1), M['dk']))
        p.append(loopl(inset([(420, 232), (440, 214), (540, 212), (552, 222), (552, 290), (530, 302), (470, 302), (432, 312), (420, 300)], 4), y, M['ol2'], 0.4))
    p += gear2(505, 258, 18, 1, 18.3, M['wh'], 12)
    p.append(sl(rrect(536, 226, 557, 266, 3), 19.5, 1.0, M['dk'], 2))
    return J('BayoModule', snap2(p))
def build_blade():
    BL = [(225, 257), (300, 247), (380, 241), (442, 240), (442, 298), (330, 311), (262, 292), (236, 270)]
    b = sl(BL, 2.6, 1.0, M['bl'], 1)
    e = sl([(236, 270), (262, 292), (330, 311), (442, 298), (442, 303), (330, 316), (258, 297), (231, 272)], 1.0, 0.5, M['bl'], 1)
    f_ = [PL(rrect(320, 251, 372, 262, 5), sg, 2.6, M['dk'], 0.4, 0.15) for sg in (1, -1)]
    return J('Blade', f_ + [b, e, line([(300, 250), (380, 245)], 2.7, M['stl'], 0.3), line([(300, 250), (380, 245)], -2.7, M['stl'], 0.3)])

def build_all():
    materials(); brushed(M['stl']); brushed(M['bl'], 0.7); O = {}
    for n, f in (('Slide', build_slide), ('Barrel', build_barrel), ('Frame', build_frame), ('Trigger', build_trigger), ('SlideStop', build_slidestop),
                 ('MagRelease', build_magrel), ('Magazine', build_mag), ('Suppressor', build_supp), ('BayoModule', build_bayo), ('Blade', build_blade)):
        O[n] = f(); O[n].name = n
    O['OpticLens'] = mat(gbox('OpticLens', X(660), X(656), -9.5, 9.5, Z(90), Z(52)), M['lens'])
    O['OpticDot'] = join('OpticDot', [blob('od', 657, 71, 0, .9, .9, .9, M['vg'], 8)])
    tri_report(O)
    return finish(O, 'Sidearm09', {'OpticLens': 'Slide', 'OpticDot': 'Slide'},
                  {'Trigger': P3(608, 208), 'SlideStop': P3(698, 173), 'MagRelease': P3(676, 243), 'Magazine': P3(728, 184), 'Suppressor': P3(408, 160)})
