t=open('jrx_parts.py',encoding='utf8').read()
def r(a,b,n=1):
    global t
    if a not in t: print('MISS',a[:70]); return
    t=t.replace(a,b) if n==0 else t.replace(a,b,n)
# colours measured against the photo
for a,b in (("'#47535e', '#3f4a54'","'#707a82', '#656f77'"),("'#50617a', '#47566b'","'#6b7988', '#606d7b'"),("'#434a50', '#3b4147'","'#697177', '#5e666b'"),("'#3d3b36', '#35332f'","'#625f58', '#57544e'"),("'#3a3c40', '#323438'","'#64615a', '#595650'"),("'#a3a098', '#8d8a83'","'#929492', '#7f8180'"),("'#2b2a26', '#252420'","'#413f3a', '#383631'"),("'#1b1a18', '#161513'","'#302f2c', '#282724'"),("'#b56a45', '#94512f'","'#a0694f', '#80513b'"),("'#55524b', '#48453f'","'#6a6862', '#5a5852'"),("wear='#b8b4ac', edge=1.1, scratch=.6, dirt=.7, patch=.35","wear='#a3a19b', edge=1.1, scratch=.3, dirt=.8, patch=.2"),("'#5fe6e2', .9","'#35e0da', .9")): r(a,b)
# recessed sockets and open holes
r("(1, r * .55), (.45, r * .5), (.45, .3)], M['bol'], 32)); return p","(1, r * .62), (.4, r * .56), (.4, .3)], M['bol'], 32)); p.append(ycm(c[0], c[1], r * .55, s, Y, Y + .42, M['blk'], 6)); return p")
r("        for u, v in H: c = CAM.at_y(u, v, Y + .7); p.append(lathe3(at3(c[0], s * (Y - .2), c[1]), at3(c[0], s * (Y + .85), c[1]), [(0, 1.9), (0, 2.25), (1, 2.15), (1, 1.9)], E, 24))\n","")
r("cut(q, ycm(*CAM.at_y(u, v, Y + .7), 1.95, s, Y - 3, Y + 3, K, 24)) for u, v in H]; p.append(q)","cut(q, ycm(*CAM.at_y(u, v, Y + .7), 1.95, s, Y - 3, Y + 3, K, 24)) for u, v in H]; p.append(q); HO.append(joincopy([q]))")
r("    p.append(o); k_ = joincopy(p); T = tree(k_)","    for h_ in HO: dele(h_)\n    p.append(o); k_ = joincopy(p); T = tree(k_)"); r("    for s in (1, -1): q = cq(pl,","    HO = []\n    for s in (1, -1): q = cq(pl,")
# dark barrel, steel mouth
r("p.append(lx(0, 0, [(-2, 8.2), (0, 8.6), (0, 10.0), (-.8, 10.5), (-250, 10.5), (-250, 8.2)], L, 64))","p.append(lx(0, 0, [(-2, 8.2), (0, 8.6), (0, 10.0), (-.8, 10.5), (-14, 10.5), (-14, 8.2)], L, 64)); p.append(lx(0, 0, [(-13, 8.3), (-13, 10.3), (-250, 10.3), (-250, 8.3)], M['dk'], 64))")
# front plate screws sunk
r("[(xf - 1, 1.1), (xf - 1, 2.1), (xf + .8, 2.1), (xf + .8, 1.1)], G, 24)","[(xf - 1, .3), (xf - 1, 1.9), (xf + .32, 1.9), (xf + .32, .3)], G, 24), lx(y, z, [(xf - 1, .3), (xf - 1, 1.0), (xf + .4, 1.0), (xf + .4, .3)], K, 6)")
# fewer ruled lines
r("lnC(T, [(226, 608), (440, 578), (618, 555)], s, E, .3, .06, 5), ","lnC(T, [(226, 608), (440, 578), (618, 555)], s, E, .16, .04, 5), "); r("(622, 554)","(622, 554)") if "(622, 554)" in t else None
r("lnC(T, [(224, 708), (400, 684), (620, 650)], s, E, .24, .06, 5)","lnC(T, [(224, 708), (400, 684), (620, 650)], s, E, .14, .04, 5)")
r("lnC(Ta, [(759, 376), (758, 412), (753, 434), (743, 459), (738, 478), (749, 499), (758, 508)], s, E, .2, .05, 4), ","")
r("lnC(T, [(112, 428), (300, 414.5), (560, 396), (616, 392)], s, E, .28, .06, 5)","lnC(T, [(112, 428), (300, 414.5), (560, 396), (616, 392)], s, E, .2, .05, 5)")
# cylinder: broad ridges, stepped ring, 16 chambers in two rows
r("[(xa + 1, .3), (xa + 1, R - 1.2), (xa, R), (xs + 4, R), (xs - 1, 28.4),","[(xa + 1, .3), (xa + 1, R - 1.2), (xa, R), (xs + 7, R), (xs + 6, 28.4),"); r("R = 26.4","R = 27.2")
r("w = 4.3 if big else 3.5","w = 5.0 if big else 4.6"); r("q = pad(t, P, 24, 30.0, S)","q = pad(t, P, 24, 30.0, S, 1.7)")
i=t.index("    for i in range(8):\n        t = math.radians(-4 + 45 * i)"); j=t.index("    p.append(lx(0, ZA, [(xa + 6, .3)",i)
t=t[:i]+"""    for i in range(16):
        t = math.radians(-3.3 + 22.5 * i); q_, k_ = (19.4, 4.0) if i % 2 == 0 else (23.4, 3.0); y, z = q_ * math.cos(t), ZA + q_ * math.sin(t); p.append(lx(y, z, [(xa + 1.3, k_), (xa + 1.3, k_ + .9), (xa - 1, k_ + .9), (xa - 1, k_)], D, 28)); PL.append(lx(y, z, [(xa + 1.45, .3), (xa + 1.45, k_), (xa, k_), (xa, .3)], M['cyn'], 24))
"""+t[j:]
# ratchet hook on the skin, dark guard that ends at the grip, thicker tang block
i=t.index("        p.append(cq([(944, 292), (958, 303)"); j=t.index("\n",i); t=t[:i]+"        p.append(cq([(944, 282), (956, 294), (965, 303), (975, 304), (974, 314), (966, 318), (954, 311), (946, 298)], 26, 3.0, .6, L, r=1, y=s * 23.6))"+t[j:]
r("(940, 459), (985, 470), (985, 560), (968, 572)","(938, 459), (962, 466), (974, 500), (976, 556), (966, 572)"); r("(786, 513), (790, 500)], 12.0, 12.0, 1.0, B, r=1)","(786, 513), (790, 500)], 12.0, 12.0, 1.0, G, r=1)"); r("both(g, hole, 12.0, B)","both(g, hole, 12.0, G)")
# grip: strap colour, catch, finer hex lines
i=t.index("    xb_ = lambda z"); j=t.index("    p.append(o); T = tree(o); PN",i)
t=t[:i]+"    zz = [q[0] for q in GT][::-1]; bb = [q[2] for q in GT][::-1]; facemat(o, lambda nn, c: (lambda q: q[0] < float(np.interp(q[1], zz, bb)) + 7.5)(P3inv(c)), B); print('STRAP', sum(1 for f in o.data.polygons if f.material_index == len(o.data.materials) - 1), len(o.data.polygons), P3inv(o.data.polygons[0].center), GT[0])\n"+t[j:]
r("hxl(T, PN, s, M['rub2'], 5.2, .42)","hxl(T, PN, s, M['rub2'], 5.2, .3)"); r("12.5, 2.6, .7, M['dk'], r=1, y=s * 11)","15.6, 2.4, .6, M['dk'], r=1, y=s * 14.6)")
# rounder hood
r("[(863, 206), (873, 122), (880, 114), (897, 114), (908, 121), (916, 140), (925, 157), (946, 168), (945, 206)]","[(863, 206), (872, 127), (874, 120), (878, 115), (884, 113), (895, 113), (902, 115), (908, 120), (912, 128), (916, 140), (920, 149), (925, 157), (934, 163), (946, 168), (945, 206)]")
r("h = hs([(8.6, zt + .6), (12.0, zt - 2.6), (12.4, zb + 2.6), (10.6, zb)])","h = hs([(8.8, zt + .6), (10.8, zt - .2), (12.0, zt - 1.8), (12.3, zt - 3.8), (12.4, zb + 3), (11.9, zb + 1.1), (10.6, zb)])")
compile(t,'x','exec'); open('jrx_parts.py','w',encoding='utf8').write(t)
