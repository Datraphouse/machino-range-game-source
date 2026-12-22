s=open('hbg_parts.py',encoding='utf8').read()
def R(a,b,n=1):
    global s
    assert s.count(a)>=1,a[:90]
    s=s.replace(a,b) if n==0 else s.replace(a,b,n)
guard='''_cut0 = cut
def _vol(o):
    co = [v.co for v in o.data.vertices]; V = 0.0
    for p in o.data.polygons:
        q = [co[k] for k in p.vertices]
        for k in range(1, len(q) - 1): V += q[0].dot(q[k].cross(q[k + 1])) / 6
    return abs(V)
def cut(o, *cs, op='DIFFERENCE'):                                                         # guarded cut: a boolean may never remove more than its cutter holds
    if op != 'DIFFERENCE': return _cut0(o, *cs, op=op)
    for c in cs:
        v0, vc = _vol(o), _vol(c); keep = o.data.copy(); base = c.data.copy()
        for t in range(6):
            k = c.copy(); k.data = base.copy(); bpy.context.collection.objects.link(k)
            if t: k.data.transform(Matrix.Translation((.013 * t, .017 * t * (1 if t % 2 else -1), .011 * t)) @ Matrix.Rotation(.0006 * t, 4, 'Y'))
            _cut0(o, k)
            if v0 - _vol(o) <= vc * 1.03 + 2: break
            o.data = keep.copy()
        else: print('CUT SKIPPED', o.name, round(v0), round(vc), flush=True)
        bpy.data.objects.remove(c)
    return o
def sidecut(o, pts, y, s): return cut(o, mat(yprism([P(*q) for q in pts], *yb(s, y, 90), M['blk']), M['blk']))
def vprism(P_, hf, m, b=2.0):                                                            # near face on the traced outline, half width varies along the outline
    H = [(u, v, hf(u, v)) for u, v in P_]; Q = [(CAM.at_y(u, v, h), h) for u, v, h in H]; n = len(Q)
    o = fix_(_mesh('vp', [tuple(at3(q[0], h, q[1])) for q, h in Q] + [tuple(at3(q[0], -h, q[1])) for q, h in Q], [tuple(range(n)), tuple(range(n, 2 * n))] + [(i, (i + 1) % n, n + (i + 1) % n, n + i) for i in range(n)], m)); return bevel(o, b, 1)
'''
R("def Zn(px, py, y)",guard+"def Zn(px, py, y)")
# chips: finer
R("n = 13; o.append","rx, ry = rx * .72, ry * .72; n = 15; o.append"); R("for _ in range(4): a = rn.random() * 6.28; u, v = cx + rx * 1.35","for _ in range(9): a = rn.random() * 6.28; u, v = cx + rx * (1.2 + .8 * rn.random())"); R("ov(u, v, 1.1, .8, 5)","ov(u, v, .5 + .7 * rn.random(), .5 + .4 * rn.random(), 5)")
# shroud
R("c = 7.5; pr = lambda i: [(x0 - i, zt - c), (x0 - c * .9 - i * .4, zt - i), (x1, zt - i), (x1, zb + i), (x0 - c * 1.5 - i * .4, zb + i), (x0 - i, zb + c * 1.5)]","c = 5.6; pr = lambda i: [(x0 - i, zt - c), (x0 - c * .8 - i * .4, zt - i), (x1, zt - i), (x1, zb + i), (x0 - c * .8 - i * .4, zb + i), (x0 - i, zb + c * .9)]")
R("ys = [(-Y0, 4.4), (-Y0 + 4.6, 0), (Y0 - 4.6, 0), (Y0, 4.4)]","ys = [(-Y0, 3.0), (-Y0 + 3.6, 0), (Y0 - 3.6, 0), (Y0, 3.0)]")
R("        w2 = rsq(120, 141, 238, 319, 11, -.03); p.append(Lz(w2 + [w2[0]], Y0 - .2, s, E, .55))\n","        w2 = rsq(121, 142, 237, 318, 11, -.03); p.append(Lz(w2 + [w2[0]], Y0 - .35, s, B2, .5))\n")
R("zc, zr, zl = Zn(560, 74, hwT)","zc, zr, zl = Zn(560, 74, hwT) - .6"); R("(Xn(1003, 60, 8), sc(zc)), (Xn(1045, 72, 8), sc(zd))","(Xn(985, 60, 8), sc(zc)), (Xn(1032, 72, 8), sc(zd))")
R("Y0, 2.6, .8, B1, r=1, y=s * (Y0 - 2.6)))","Y0 + 1.0, 2.6, .8, B1, r=1, y=s * (Y0 - 1.6)))")
R("    p.append(rl); p.append(xprism","    p.append(cq([(1036, 92), (1128, 87), (1129, 123), (1122, 126), (1062, 129.4), (1046, 112.6), (1036, 113)], Y0, Y0, .6, B1, r=1)); p.append(rl); p.append(xprism")
R("(200, 124), (420, 115), (660, 105.6), (1046, 88)], s, E, .4)","(200, 124), (420, 115), (660, 105.6), (1046, 88)], s, E, .2)"); R("(1000, 58)], s, E, .25)","(980, 59)], s, E, .16)")
# armour
R("[(345, 262), (349, 262)","[(346, 267), (350, 267)"); R("[(582, 243), (586, 243)","[(582, 249), (586, 249)"); R("1, E, .28)","1, E, .18)")
# body
R("s, Y - 6.4, K, .2), plt(RP(st, Y - 1.8), s, Y - 1.8, M['gun'], .2)","s, Y - 6.4, O2, .2), plt(RP(st, Y - 1.8), s, Y - 1.8, O2, .2)")
R("Y - .1, s, M['edg'], .45)","Y - .25, s, E, .35)"); R("Y - .2, s, M['edg'], .75)); p.append(Lz(i0 + [i0[0]], Y - 1.6, s, D, .7))","Y - .3, s, M['stl'], .5))")
R("s, K, 1.5)); p.append(Lz([(a + 2.4, b) for a, b in P_], Y - .1, s, M['edg'], .3))","s, K, .8)); p.append(Lz([(a + 2.0, b) for a, b in P_], Y - .1, s, E, .22))")
# fold
R("s, T2, .35)); p += [Lz([(212 + 5.2 * k, 300 + 15 * k), (214.6 + 5.2 * k, 307 + 15 * k)], Y0 + 1.42, s, D, .3) for k in range(10)]","s, T_, .3)); rq = random.Random(3 + s); p += [plt(RP(ov(212 + 58 * t + rq.uniform(-4, 5), 300 + 160 * t, .5 + rq.random(), .5 + 1.2 * rq.random(), 6), Y0 + 1.4), s, Y0 + 1.4, D, .1) for t in [rq.random() for _ in range(26)]]")
R("Y0 + 1.4, 2.6, 1.3, T_, r=2","Y0 + 1.4, 2.6, .9, T_, r=2")
R("Lz([(230, 380), (180, 437), (146, 475), (127, 497), (121, 513)], Y - .6, s, TE, .55), Lz([(268, 501), (225, 552), (153, 563)], Y - .4, s, TE, .25)","lnC(T, [(232, 384), (182, 440), (148, 478), (129, 500), (123, 516)], s, TE, .3)")
R("G, 7.4, 1.75, .85)","G, 6.4, 1.3, .45)"); R("p.append(pip_(at3(xx, y, z), .72, G))","p.append(pip_(at3(xx, y, z), .5, G))"); R("z = zt - .7 - 1.35 * j","z = zt - .7 - 1.1 * j"); R("int((zt - zb) / 1.35)","int((zt - zb) / 1.1)")
R("p.append(Lz(sl + [sl[0]], Yg - .2, s, BE, .4))","p.append(Lz(sl + [sl[0]], Yg - .3, s, BE, .25))")
# cage carrier
R("p.append(cq([(372, 455), (640, 425), (640, 470), (600, 478), (470, 500), (372, 512)], 11, 11, 2, M['dk'], r=2))","p.append(cq([(384, 455), (640, 425), (640, 440), (572, 452), (566, 516), (470, 530), (384, 538)], 11, 11, 2, M['dk'], r=2))")
# cylinder
i=s.index("            for o_ in (p[0], p[2]): pass\n"); j=s.index("        # chambers in the face")
s=s[:i]+'''            tgt = bars if u0 > -215 else band; wd = lambda r0, r1, x0, x1, t, m: fix_(_mesh('rw', [tuple(at3(x, r * math.cos(b + q), ZC + r * math.sin(b + q))) for x in (x0, x1) for r, q in ((r0, -t), (r1, -t), (r1 + .3, 0), (r1, t), (r0, t))], [(0, 1, 2, 3, 4), (5, 6, 7, 8, 9)] + [(k, (k + 1) % 5, 5 + (k + 1) % 5, 5 + k) for k in range(5)], m))
            cut(tgt, wd(23.0, 28, u0, u1, .15, K)); p.append(wd(22.6, 23.3, u0 - .1, u1 + .1, .15, M['gun']))
'''+s[j:]
R("    p.append(fr); p.append(xprism([(17.8","    bars = fr; p.append(fr); p.append(xprism([(17.8")
R("    p.append(bevel(rloft([(xh + .1,","    band = bevel(rloft([(xh + .1,"); R("O_), .3, 1)); p.append(rloft([(xh + 2,","O_), .3, 1); p.append(band); p.append(rloft([(xh + 2,")
R("at3(xf + .6, 23 * math.cos(b + da * 1.7), ZC + 23 * math.sin(b + da * 1.7))","at3(xf + 1.2, 19.6 * math.cos(b + da * 1.7), ZC + 19.6 * math.sin(b + da * 1.7))")
i=s.index("        p.append(strk([at3(xf - .6, 23.6"); j=s.index("\n",i); s=s[:i]+"pass"+s[j:]
# frame
i=s.index("    fr = cq(sm([(783, 384)"); j=s.index("    ho = sm(",i)
s=s[:i]+'''    fr = cq(sm([(783, 384), (800, 384), (802, 409), (868, 402), (872, 378), (878, 372), (1076, 346), (1088, 340), (1092, 332), (1093, 318), (1140, 270), (1150, 200), (1158, 205), (1176, 196), (1196, 182), (1238, 212), (1249, 228), (1240, 240), (1230, 276), (1206, 322), (1168, 364), (1131, 392), (1126, 412), (1116, 452), (1106, 468), (1101, 440), (1097, 412), (1086, 392), (1070, 382), (960, 396), (930, 407), (912, 420), (896, 424), (884, 414), (868, 411), (800, 421), (791, 414)], 30, 30, 3), Y, Y, 2.0, O_, r=2); p.append(fr); gd_ = [(884, 380), (1076, 352), (1116, 392), (1116, 452), (1103, 474), (1090, 498), (1062, 523), (1018, 537), (985, 535), (950, 525), (924, 509), (910, 510), (904, 497), (899, 440), (896, 424), (884, 414)]; yg = 5.9
'''+s[j:]
R("cut(fr, yprism(mx(ho, Y), -60, 60, O2)); bevel(fr, .7, 2); p.append(fr)","g_ = cq(sm(gd_, 4, 14, 3), yg, yg, 1.4, O_, r=2); cut(g_, yprism(mx([q[:2] for q in ho], yg), -60, 60, O2)); bevel(g_, .5, 2); p.append(g_); TG = tree(g_)")
i=s.index("    p.append(cq([(874, 409), (886, 414), (897, 424), (901, 498)"); j=s.index("\n",i)+1; s=s[:i]+s[j:]
R("gl = [q[:2] for q in ho]; p.append(Lz(gl[4:-4], Y - .8, s, M['edg'], .4)); p += [Lz([(884, 414), (896, 424), (899, 440), (902, 497), (910, 510)], Y - .4, s, M['edg'], .4), Lz([(924, 509), (950, 526), (986, 536), (1016, 538), (1062, 524)], Y - .6, s, E, .35), Lz(","p += [lnC(TG, [(901, 444), (906, 495), (926, 507), (952, 522), (986, 532), (1016, 534), (1060, 520), (1086, 497)], s, M['edg'], .16), Lz(")
R("Y - .5, s, M['edg'], .45), Lz([(802, 410), (868, 403)], Y - .2, s, M['edg'], .3)]","Y - .7, s, E, .25)]")
R("(1101, 440, 1.6, 10), (900, 465, 1.6, 9), ","")
# grip + butt
import re
i=s.index("    ST = ["); j=s.index("\n",i)
s=s[:i]+"    ST = [((1222, 240), (1244, 234), 6.5), ((1207, 292), (1243, 283), 8.5), ((1172, 345), (1260, 330), 11), ((1134, 393), (1280, 367), 12.6), ((1120, 440), (1296, 412), 13.6), ((1112, 474), (1302, 460), 14), ((1126, 508), (1306, 502), 14), ((1137, 542), (1308, 545), 14), ((1144, 575), (1309, 580), 14.2), ((1144, 615), (1308, 610), 14.6), ((1143, 648), (1305, 638), 15), ((1153, 668), (1298, 652), 14.4), ((1196, 686), (1262, 672), 12)]"+s[j:]
R("    bt = cq([(1139, 692)","    bt = vprism([(1139, 692)"); R("(1172, 719), (1140, 700)], 14.0, 14.0, 3.0, S2, r=2); p.append(bt)","(1172, 719), (1140, 700)], lambda u, v: 3.5 + 10.5 * min(1, max(0, (u - 1140) / 75)), S2, 1.6); p.append(bt)")
R("[p.append(Lz([(1178, 710), (1212, 695), (1250, 678), (1306, 648)], 12.6, s, M['edg'], .4)) for s in (1, -1)]; ","")
R(" + [Lz([(1024, 398), (1038, 430), (1038, 462), (1023, 508)], 3.2, s, E, .3) for s in (1, -1)]","")
# colours
for a,b in (("'#737f89', '#65717b'","'#737c82', '#666e74'"),("'#7b7759', '#6c694d'","'#74705a', '#67634e'"),("'#bd9a66', '#aa8856'","'#b2966c', '#9f845c'"),("'#c0893e', '#a5702f'","'#a88a58', '#8f7144'"),("'#4f6370', '#445763'","'#525f68', '#47535b'"),("'#cfccc4', edge=1.4","'#cfccc4', edge=1.1")): R(a,b)
open('hbg_parts.py','w',encoding='utf8').write(s)
