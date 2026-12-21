# THE OLDEN DAYS v2 parts (exec'd by build_old.py). Traced on the sheet's square-on side view, flipped muzzle-left (grids old_g1..g6); widths from the rear and muzzle views.
# Moving: SpinCoils (copper windings turn round the cells), RecoilBolt (top latch and long lever), Mag, Trigger.
_tf = open(os.path.join(_d, 'twl_parts.py'), encoding='utf8').read()
exec(_tf.split('\nCAP = [')[0])
K, BV = 0.0, 119
CV = 125                                                                    # cell axis
def vl(u, y, P_, m, n=20):                                                  # lathe about a vertical axis: [(v px, r px)]
    bm = bmesh.new(); R = [[bm.verts.new((X(u) + max(.02, r) * MMPX * math.cos(t), y + max(.02, r) * MMPX * math.sin(t), Z(v))) for t in [6.2832 * k / n for k in range(n)]] for v, r in P_]
    for A, B_ in zip(R, R[1:]):
        for k in range(n): bm.faces.new((A[k], A[(k + 1) % n], B_[(k + 1) % n], B_[k]))
    bm.faces.new(R[0]); bm.faces.new(R[-1]); bmesh.ops.recalc_face_normals(bm, faces=bm.faces); return mat(mk('vl', bm), m)
def rail(u0, u1, v0, v1, hw, st, m, up=1):                                  # toothed rail: base strip plus bevelled teeth
    h = (v1 - v0) * .5; o = [bp([(u0, v0 + h), (u1, v0 + h), (u1, v1), (u0, v1)] if up else [(u0, v0), (u1, v0), (u1, v0 + h), (u0, v0 + h)], hw * .8, .6, m, 0)]; n = int((u1 - u0) / st)
    for k in range(n): u = u0 + 1 + st * k; o.append(bp([(u, v0), (u + st * .52, v0), (u + st * .52, v0 + h + 1), (u, v0 + h + 1)] if up else [(u, v0 + h - 1), (u + st * .52, v0 + h - 1), (u + st * .52, v1), (u, v1)], hw, .7, m, 0))
    return o
def scroll_(P_, w, s, y, m, f=None):
    o = ribbon(cr2(P_, 5), w, s, 5 if f else y, m, .7, .5); return drape(o, f, 5) if f and o else o
def screw(u, v, r, s, y, m): return [yc(u, v, r * MMPX, s, y - 1.5, y + .9, M['drk'], 18), yc(u, v, r * .82 * MMPX, s, y - 1.5, y + 1.5, m, 18), ribbon([(u - r * .5, v + r * .35), (u + r * .5, v - r * .35)], .8, s, y + 1.5, M['drk'], .3)]

SW = [(9, 101), (17, 102.5), (23, 105), (26, 109), (26.2, 137), (22, 142), (13, 145)]                       # upper wood shroud
LW = [(13, 145.5), (24.5, 147.5), (30, 152), (30.4, 200), (25.5, 205.5), (14, 209)]                # lower wood handguard
fS = lambda u, v: sk(SW, v) + .25
fL = lambda u, v: sk(LW, v) + .25
def build_barrels():
    BL, BR, CO, N2, EB, RU = M['blu'], M['brs'], M['cop'], M['gy2'], M['drk'], M['rst']; p = []
    p += [lathe_('m1', [(462, 8), (453, 8), (452, 10), (453, 14), (457, 17), (460, 17.8), (470, 17.8), (470.5, 17), (472, 17), (472, 8)], BV, RU, 36), lathe_('m2', [(472, 10), (472, 18.8), (486, 18.8), (486, 10)], BV, BL, 36), lathe_('m3', [(485, 10), (485, 19.3), (487, 19.6), (497, 19.2), (501, 16), (503, 13), (503, 10)], BV, BR, 36), lathe_('m4', [(502, 0), (502, 13.2), (575, 13.2), (575, 0)], BV, BL, 32), lathe_('m5', [(462, 0), (462, 8.4), (464, 8.4), (464, 0)], BV, EB, 20)]
    for u in (463, 466.5): p.append(lathe_('mg', [(u, 17.4), (u, 18.3), (u + 1, 18.3), (u + 1, 17.4), (u, 17.4)], BV, EB, 30))
    # gas tube with knobbed brass plug on top, clamp block
    p += [lathe_('g1', [(513, 0), (513, 8), (514, 9), (522, 9), (523, 8), (528, 8), (531, 10), (534, 12.4), (538, 12.4), (541, 9.6), (545, 9.6), (546, 8.4), (552, 8.4), (553, 9.4), (558, 9.4), (559, 6.8), (702, 6.8), (702, 0)], 97, BR, 26)]
    p += [bp([(536, 102), (556, 102), (554, 110), (545, 117), (536, 119)], 10, 2, RU, 0), bp([(484, 137), (536, 137), (536, 146), (484, 146)], 13, 1.5, RU, 0), bp([(515, 131), (526, 131), (526, 139), (515, 139)], 8, 1, BL, 0), bp([(500, 130), (534, 130), (534, 134), (500, 134)], 5, .6, BL, 0)]
    # two-lobed steel underbarrel between handguard and receiver, toothed rail below
    p.append(xpr([(16, 144), (24, 147), (28, 154), (28, 160), (24, 167), (22.5, 172), (25, 178), (28.5, 185), (28.5, 192), (24, 200), (15, 205)], 744, 900, BL, .8)); p += rail(746, 896, 204, 215, 11, 11.8, N2, 0)
    for s in (1, -1): p += [ribbon([(752, 188), (892, 188)], .7, s, 28.5, M['sil'], .3)]
    return J('Barrels', [q for q in p if q])

def build_shroud():
    W, BR, EB, G, N2 = M['wod'], M['brs'], M['drk'], M['gld'], M['gy2']; p = []
    b = xpr(SW, 535, 971, W, 1.2)
    for u0, u1 in ((571, 588), (603, 618), (628, 644), (660, 676)):
        for v in (117, 133): pcut(b, arc(u1 - 2.6, v, 2.8, -90, 90, 5) + arc(u0 + 2.6, v, 2.8, 90, 270, 5))
    p += [clip_(b, [(540, 99), (971, 99), (971, 147), (535, 147), (535, 117), (546, 115), (556, 104)], 0, W), xpr([(8, 108), (17, 112), (19, 122), (17, 134), (8, 139)], 548, 968, EB, 0)]
    p += [xpr([(w + d, v + (v - 123) * .04) for w, v in SW], a, c, BR, .7) for a, c, d in ((967, 972, 1.6), (972, 979, 3.0), (979, 984, 1.4))]
    for s in (1, -1):
        D = lambda o: p.append(drape(o, fS, 5)) if o else None
        for P_ in ([(684, 108.5), (950, 108.5), (955, 111), (955, 138), (951, 137)], [(724, 135.5), (806, 135.5)], [(818, 135.5), (914, 135.5)], [(724, 135.5), (730, 127), (734, 120)]): D(ribbon(dens(P_, 6), .8, s, 5, G, .5))
        for e, c in ((1, 688), (-1, 944)):
            D(ribbon(cr2([(c + e * 27, 112), (c + e * 20, 118), (c + e * 8, 123), (c - e * 4, 121), (c - e * 7, 115), (c, 111.5), (c + e * 6, 115), (c + e * 2, 119), (c - e * 2, 117)], 5), 1.1, s, 5, G, .6, .5)); D(ribbon(cr2([(c + e * 22, 119), (c + e * 12, 124), (c + e * 2, 124)], 5), .8, s, 5, G, .5, .4)); D(ribbon(cr2([(c - e * 2, 133), (c - e * 4, 130), (c - e * 1, 128), (c + e * 1, 131), (c - e * 4, 137)], 5), .8, s, 5, G, .5, .5))
        D(btxt('SOLDIER ORDER', 819, 122, 20, s, 5, M['gdm'], 0, .94, .012))
    return J('Shroud', [q for q in p if q])

def cloth(P_, w, f, s, h, sd):                                              # torn linen draped on the gun: broad overlapping plies, wandering folds, ragged edges and threads
    r = random.Random(sd); q = dens(P_, 40 // (len(P_) - 1)); n = len(q); o = []; C = M['clo']; D_ = M['cl2']
    def wob(a): z = [r.uniform(-a, a) for _ in range(n // 4 + 3)]; return [z[k // 4] + (z[k // 4 + 1] - z[k // 4]) * (k % 4) / 4 for k in range(n)]
    for e, g, m, t, a in ((-.30, .44, C, 1.0, .9), (.30, .44, C, 1.15, .9), (.0, .50, C, 1.4, .8), (-.18, .16, C, 1.95, 1.8), (.20, .13, C, 1.85, 1.8), (.09, .018, D_, 1.5, 1.4), (-.22, .10, C, 2.2, 2.4), (.34, .09, C, 1.7, 1.6)):
        x = ribbon([(u + k, v) for (u, v), k in zip(offs(q, w * e), wob(a))], w * g * MMPX, s, 5, m, t); o.append(drape(x, f, 5 - h) if x else None)
    for k in range(14): c = q[r.randrange(2, n - 2)]; e = r.choice((-1, 1)); x = ribbon([(c[0] + e * w * .46, c[1]), (c[0] + e * w * r.uniform(.53, .62), c[1] + r.uniform(1, 7))], r.uniform(.3, .9), s, 5, C, .8, .3); o.append(drape(x, f, 5 - h) if x else None)
    return [x for x in o if x]
WR = [(8.5, 89), (11, 95), (18, 100), (25, 106), (27.4, 113), (27.6, 134), (28.4, 144), (31, 153), (31.8, 176), (31.4, 198), (26.5, 206), (16, 211)]
def build_guard():
    W, BR, EB, G, N2, RU = M['wod'], M['brs'], M['drk'], M['gld'], M['gy2'], M['rst']; p = [xpr(LW, 500, 748, W, 1.2), xpr([(w + 1.6, v + (v - 177) * .04) for w, v in LW], 484, 503, BR, 1.6), xpr([(w + .4, v) for w, v in LW], 500, 506, EB, .4), xpr([(w - 4, 177 + (v - 177) * .84) for w, v in LW], 479, 486, BR, 1.0)]
    for s in (1, -1):
        D = lambda o: p.append(drape(o, fL, 5)) if o else None
        for k in range(14):                                                 # rows of recessed cooling ports
            u = 563 + 11.8 * k; D(plt([(u, 163), (u + 6, 163), (u + 6, 189), (u, 189)], s, 5, EB, .35)); D(plt([(u + .9, 164), (u + 4.4, 164), (u + 4.4, 185), (u + .9, 185)], s, 5, W, .8)); D(ribbon([(u - 1, 189.5), (u + 7, 189.5)], .6, s, 5, N2, .7))
        # brass vine inlay
        for P_, w in (([(518, 166), (516, 162.5), (511, 164.5), (511, 170), (517, 173), (527, 171), (540, 161.5), (553, 157.5), (580, 157.5)], 1.5), ([(514, 168), (520, 169.5), (529, 167), (541, 158.5)], .8), ([(543, 165), (546, 161), (544, 158)], .9), ([(580, 157.5), (618, 157.5)], 1.2), ([(621, 152), (627, 153), (625, 157), (632, 157), (648, 158)], 1.3), ([(690, 158.5), (699, 158.5), (708, 153), (718, 149.5), (726, 151), (728, 155), (724, 156.5)], 1.5), ([(702, 156.5), (718, 156)], .8),
                      ([(518, 182), (514, 185.5), (510, 182), (512, 177), (519, 175.5), (528, 179), (540, 188), (553, 193.5), (580, 194)], 1.5), ([(514, 181), (521, 179), (530, 182), (541, 190.5)], .8), ([(542, 186), (546, 183.5), (545, 189)], .9), ([(580, 194), (650, 193), (694, 192.5)], 1.2), ([(694, 192.5), (702, 194), (712, 200), (722, 202), (728, 198), (726, 194.5), (722, 196)], 1.5)): D(ribbon(cr2(P_, 5), w, s, 5, G, .7, .6))
        D(plt(circ2(668, 178, 2.2, 10), s, 5, G, .6)); D(plt(circ2(668, 184, 2.2, 10), s, 5, G, .6))
        f = lambda u, v: sk(WR, v)
        for P_, w, h, sd in (([(590, 88.5), (591, 211)], 21, 0, 2), ([(602, 112), (616, 160), (630, 211)], 18, 1.0, 5), ([(656, 145), (649, 178), (650, 211)], 17, .4, 7), ([(636, 88.5), (644, 112), (668, 152)], 19, .5, 9), ([(665, 88.5), (673, 120), (680, 170), (687, 211)], 20, 1.3, 11)): p += cloth(P_, w, f, s, h, sd)
        p += screw(493, 186, 4.6, s, 31.4, BR)
    for u, w in ((590, 21), (636, 19), (665, 20)): p.append(xpr([(3, 86.5), (7, 87.2), (9.8, 90), (12, 95), (9, 97)], u - w / 2, u + w / 2, M['clo'], .4))
    for u, w in ((591, 21), (630, 18), (650, 17), (687, 20)): p.append(xpr([(22, 206), (18.5, 210), (13, 212), (5, 212)], u - w / 2, u + w / 2, M['clo'], .4))
    return J('Handguard', [q for q in p if q])

def build_blade():                                                          # diamond-ground double-edged bayonet with a through fuller
    ST, BR, G, EB, BL = M['rst2'], M['brs'], M['gld'], M['drk'], M['blu']; v0 = 180; p = []; bm = bmesh.new(); R = []
    for u, a, b, c in ((20, .4, .4, .5), (40, 5.5, 5.5, 1.7), (62, 12, 12.5, 3.0), (84, 18.5, 18, 4.0), (108, 23, 23.5, 4.8), (118, 23, 23.5, 4.9), (460, 22.5, 22.5, 5.4)):
        R.append([bm.verts.new((X(u), y, Z(v0 + z))) for y, z in ((0, -a), (c * .78, -a * .52), (c, -min(a * .36, 7.5)), (c, min(b * .36, 7.5)), (c * .78, b * .52), (0, b), (-c * .78, b * .52), (-c, min(b * .36, 7.5)), (-c, -min(a * .36, 7.5)), (-c * .78, -a * .52))])
    for A, B_ in zip(R, R[1:]):
        for k in range(10): bm.faces.new((A[k], A[(k + 1) % 10], B_[(k + 1) % 10], B_[k]))
    bm.faces.new(R[0]); bm.faces.new(R[-1]); bmesh.ops.recalc_face_normals(bm, faces=bm.faces); b = mat(mk('bd', bm), ST); pcut(b, [(448, 175), (448, 185)] + arc(118.5, 180, 5, 90, 270, 8)); p.append(b); p.append(bp([(122, 176), (450, 176), (450, 184), (122, 184)], 1.6, .4, EB, 0))
    for s in (1, -1):
        p += [ribbon(arc(118.5, 180, 6.2, 270, 90, 8)[::1] and ([(450, 173.8)] + arc(118.5, 180, 6.2, 270, 90, 8) + [(450, 186.2)]), .6, s, 4.6, M['sil'], .5)]
        fb = lambda u, v: 4.1 - .205 * max(0, abs(v - 180) - 8) * 1.0
        for P_, w in (([(318, 193), (350, 191.5), (420, 191.5), (428, 197), (436, 199)], .8), ([(310, 161), (322, 166), (340, 168), (418, 168), (426, 163), (432, 160)], .8), ([(412, 162), (418, 166)], .6), ([(330, 163), (412, 163)], .4)): x = ribbon(dens(P_, 8), w, s, 5, G, .5); p.append(drape(x, fb, 5) if x else None)
        p += [drape(x, fb, 5) for x in runes('oagdthoruf', 340, 428, 196, 6.5, s, 5, G, .7)]
        p += [bp([(454, 173.5), (412, 173.5), (407, 177), (407, 183), (412, 186.5), (454, 186.5)], 1.5, .6, BR, s * 6.2)] + [yc(u, v0, 2.4 * MMPX, s, 6, 8.6, G, 12) for u in (417, 439)]
    # crossguard, hub, collar
    p += [bp([(452, 139), (467, 139), (467, 222), (453, 222), (453, 219), (458, 214), (460, 204), (459, 194), (455, 188), (450, 186), (450, 174), (455, 171), (460, 163), (460, 152), (457, 144)], 8.5, 1.6, BR, 0), lathe_('h1', [(466, 0), (466, 21), (471, 21), (472, 14), (477, 14), (478, 21), (484, 21), (484, 0)], 180, BL, 28)]
    for s in (1, -1): p += [plt([(455, 180), (461, 175.5), (467, 180), (461, 184.5)], s, 8.5, G, .6), plt([(458, 180), (461, 177.8), (464, 180), (461, 182.2)], s, 9.1, EB, .3)]
    return J('Blade', [q for q in p if q])

def build_frame():
    BL, BR, N2, RU, EB, G, SI, CO = M['blu'], M['brs'], M['gy2'], M['rst'], M['drk'], M['gld'], M['sil'], M['cop']; p = []
    p.append(bp([(898, 143), (1002, 143), (1002, 224), (990, 226), (900, 215), (896, 208), (896, 147)], 29, 3, BL, 0)); p.append(bp([(998, 150), (1096, 150), (1101, 156), (1101, 214), (1099, 252), (1095, 254), (998, 224)], 27.5, 2.5, RU, 0)); p.append(bp([(996, 219), (1094, 243), (1093, 249), (994, 226)], 30, 1.2, SI, 0))
    p.append(xpr([(19, 141), (26, 144), (29.5, 150), (29.5, 160), (27, 171)], 996, 1259, BL, 1.2)); p.append(bp([(1096, 168), (1250, 168), (1264, 176), (1266, 182), (1262, 206), (1170, 206), (1120, 203), (1108, 207), (1101, 216), (1096, 216)], 23, 2, N2, 0))
    p.append(bp([(1100, 180), (1236, 180), (1236, 192), (1230, 196), (1104, 196)], 25.5, 1.5, BL, 0)); p.append(bp([(1236, 173), (1264, 173), (1266, 182), (1262, 184), (1238, 184)], 25, 1, RU, 0)); p.append(bp([(1170, 203), (1182, 203), (1180, 250), (1171, 250)], 13, 1.5, N2, 0))
    for s in (1, -1):
        Y = 29
        p += [mat(tube_path('rd', [Vector((X(a), s * Y, Z(170.5))) for a in (902, 999)], 1.9, BR, 8), BR), ribbon([(899, 177), (998, 177)], .9, s, Y, EB, .4), ribbon([(1002, 146), (1002, 222)], 1.0, s, 27.5, EB, 1.8), btxt('R.8', 912, 197, 9, s, Y, SI, 0, .9), btxt('No.8', 912, 186, 6.5, s, Y, SI, 0, .9), mat(tube_path('re', [Vector((X(a), s * 27.6, Z(169))) for a in (1088, 1150)], 2.0, BR, 8), BR)]
        p += screw(1250, 171, 3.6, s, 27, RU) + screw(1226, 187, 3.2, s, 25.5, RU) + screw(1178, 210, 2.4, s, 13, RU)
        p += [plt([(1103, 148), (1112, 148), (1112, 154), (1103, 154)], s, 29.3, EB, .4), ribbon([(1104, 178.5), (1150, 178.5)], .8, s, 23.2, RU, 1.0)]
        # selector thumb-lever
        p += [yc(1117, 185, 8.6 * MMPX, s, 20, 29, G, 24), yc(1117, 185, 6 * MMPX, s, 20, 30.2, BR, 24), bp([(1120, 178), (1132, 176.5), (1133, 182), (1124, 190)], 1.6, .6, G, s * 28), ribbon([(1112, 188), (1121, 181)], 1, s, 30.2, EB, .3)]
        # pressure gauge
        c, d = 1172, 159; p += [yc(c, d, r * MMPX, s, 26, h, m, 40) for r, h, m in ((21.5, 34, BR), (20, 36, BR), (18.2, 36.2, EB))] + [yc(c, d, 17.6 * MMPX, s, 26, 36.6, M['dial'], 36)]
        for r_, y_, w_ in ((19.6, 37.2, 1.5), (18.2, 37.9, .7)): p.append(mat(tube_path('bz', [Vector((X(c + r_ * math.cos(t)), s * y_, Z(d + r_ * math.sin(t)))) for t in [6.2832 * k / 40 for k in range(41)]], w_, BR, 8), BR))
        for k in range(25): t = math.radians(140 + 260 * k / 24); r0 = 12.4 if k % 4 == 0 else 14; p.append(ribbon([(c + r0 * math.cos(t), d + r0 * math.sin(t)), (c + 16 * math.cos(t), d + 16 * math.sin(t))], .75 if k % 4 == 0 else .4, s, 36.6, EB, .2))
        for k in range(7): t = math.radians(140 + 260 * k / 6); p.append(btxt(str(k), c + 9.8 * math.cos(t), d + 9.8 * math.sin(t), 4, s, 36.6, EB))
        p += [btxt('PSI', c, d + 10, 3.4, s, 36.6, EB), ribbon([(c - 8, d + 5.6), (c + 11, d - 7.7)], 1.3, s, 36.9, M['red'], .5, .2), yc(c, d, 2 * MMPX, s, 36, 38, BR, 14)]
        # glow-cell ammunition capsules in their brass clip
        p += [plt([(996, 165), (1092, 165), (1092, 170), (996, 170)], s, 29.0, RU, 2.2)]
        for u in (1013, 1043, 1073):
            y = s * 35.5; p += [vl(u, y, [(143, 5), (143, 9.5), (145, 10), (147, 9), (149, 9), (150, 10), (157, 10.2), (160, 9), (160, 4)], BR), vl(u, y, [(197, 6), (197, 9.2), (200, 9.2), (206, 6.8), (209, 4.2), (211, 4), (211, 1)], CO), vl(u, y, [(170, 8), (170, 10.8), (181, 10.8), (181, 8)], BR)]
            p += [vl(u, y, [(a, 5), (a, 9.1), (a + 1.2, 9.1), (a + 1.2, 5)], CO, 16) for a in (190,)] + [bp([(u - 5, 168), (u + 5, 168), (u + 5, 183), (u - 5, 183)], 3, .5, RU, s * 29.5)]
    # long glow-cell gallery: cups, rings, tie rods
    LA = lambda q, m, n=30: p.append(lathe_('cl', [(q[0][0], 2)] + q + [(q[-1][0], 2)], CV, m, n))
    for a, b in ((983, 1000), (1070, 1082), (1093, 1102), (1183, 1195), (1206, 1217), (1297, 1312)): LA([(a, 14.5), (a + 1, 15.4), (b - 2, 15.4), (b - 1, 14.6), (b, 14.6)], BR)
    for a in (1081, 1194): LA([(a, 16), (a, 18.6), (a + 1.5, 19.6), (a + 10.5, 19.6), (a + 12, 18.6), (a + 12, 16)], BL)
    for a, b in ((1057, 1070), (1166, 1183), (1282, 1297)): LA([(a, 11.5), (b, 11.5)], N2)
    for a, b in ((1057, 1070), (1166, 1183)):
        for k in range(12): t = .5236 * k; p.append(mat(tube_path('cr', [Vector((X(u), 13 * MMPX * math.sin(t), Z(CV) + 13 * MMPX * math.cos(t))) for u in (a, b)], .9, SI, 5), SI))
    for t in (.62, 2.52, 3.76, 5.66): p.append(mat(tube_path('tr', [Vector((X(u), 18.2 * MMPX * math.sin(t), Z(CV) + 18.2 * MMPX * math.cos(t))) for u in (978, 1314)], 1.5, SI, 7), SI))
    p.append(bp([(984, 141), (1312, 141), (1312, 145), (984, 145)], 6, .8, N2, 0)); p.append(mat(tube_path('br', [Vector((X(u), 0, Z(149))) for u in (1255, 1314)], 3.2, BR, 10), BR))
    for k in range(12): t = .5236 * k; p.append(mat(tube_path('cb', [Vector((X(u), 14.6 * MMPX * math.sin(t), Z(CV) + 14.6 * MMPX * math.cos(t))) for u in (1216, 1262)], .8, CO, 5), CO))
    for u in (1268, 1276): LA([(u, 12), (u, 15), (u + 3, 15), (u + 3, 12)], CO)
    return J('Frame', [q for q in p if q])

def build_optic():                                                          # brass rail tube, teeth, flip-up ring sight
    BR, N2, EB, BL, G = M['brs'], M['gy2'], M['drk'], M['blu'], M['gld']; p = [xpr([(5, 88.5), (9, 90), (11, 95), (9.6, 101), (6, 104)], 698, 1262, BR, .8)] + rail(698, 1254, 84.5, 91, 8.6, 11.8, N2) + [bp([(806, 82), (829, 82), (831, 85), (830, 91), (807, 91)], 10.5, 1.5, BL, 0)]
    p += [bp([(1063, 93), (1060, 86), (1061, 78), (1067, 70), (1074, 68), (1088, 71), (1113, 77), (1116, 80), (1116, 93)], 10.5, 1.8, N2, 0), bp([(1069, 64), (1085, 64), (1086, 78), (1068, 78)], 6.5, 1, BR, 0)]
    p += [lathe_('rg', [(1069, 8.8), (1069, 12.6), (1070.5, 13.4), (1083, 13.4), (1084.5, 12.6), (1084.5, 8.8), (1069, 8.8)], 58, BR, 32), lathe_('rh', [(1073, 8.0), (1073, 8.9), (1081, 8.9), (1081, 8.0), (1073, 8.0)], 58, EB, 32)]
    for s in (1, -1): p += [yc(1077, 75, r * MMPX, s, 5, h, m, 22) for r, h, m in ((6.4, 12, BR), (4.6, 13, G), (2.2, 13.4, EB))] + screw(1106, 85, 2.8, s, 10.5, BR) + [plt(circ2(1088, 86, 1.6, 8), s, 10.5, M['sil'], .3)]
    p += [bp([(1260, 93), (1264, 89), (1276, 89), (1282, 93), (1282, 108), (1260, 108)], 12, 2, BR, 0), bp([(1261, 83), (1272, 83), (1272, 92), (1261, 92)], 7, 1, EB, 0)]
    for s in (1, -1): p += [yc(1270, 108, 4 * MMPX, s, 9, 15.5, M['sil'], 18), ribbon([(1270, 84), (1270, 97)], .8, s, 12, G, .4)]
    return J('Optic', [q for q in p if q])

def build_bolt():
    BR, EB, N2, SI = M['brs'], M['drk'], M['gy2'], M['sil']; p = [bp([(1285, 93), (1290, 89), (1300, 89), (1308, 93), (1308, 108), (1285, 108)], 12.6, 2, BR, 0), bp([(1286, 83), (1303, 83), (1303, 92), (1286, 92)], 7, 1, EB, 0)]
    p += [mat(tube_path('lv', [Vector((X(u), 0, Z(v))) for u, v in ((1300, 85), (1330, 85), (1347, 84.5), (1352, 83))], 2.2, N2, 8), N2), bp([(1346, 85.5), (1352, 80), (1357, 81), (1357, 84.5), (1351, 87)], 5, 1.2, BR, 0)]
    for s in (1, -1): p += [yc(1298, 108, 4 * MMPX, s, 9, 16, SI, 18), ribbon([(1297, 84), (1297, 97)], .8, s, 12.6, M['gld'], .4)]
    return J('RecoilBolt', [q for q in p if q])

def build_stock():
    W, BL, BR, RU, EB, N2, SI, G = M['wod'], M['blu'], M['brs'], M['rst'], M['drk'], M['gy2'], M['sil'], M['gld']; p = []
    st = bp([(1255, 153), (1308, 153), (1318, 149), (1323, 141), (1330, 130), (1480, 130), (1485, 134), (1485, 173), (1480, 180), (1325, 180), (1313, 186), (1302, 195), (1289, 195), (1285, 191), (1285, 176), (1262, 176), (1255, 172)], 25, 2.4, BL, 0); pcut(st, arc(1463, 169, 4.6, -90, 90, 7) + arc(1414, 169, 4.6, 90, 270, 7)); p += [st, bp([(1404, 160), (1474, 160), (1474, 177), (1404, 177)], 22, 1, W, 0)]
    p += [xpr([(17, 105), (24, 108), (27, 115), (27, 126), (25.6, 130)], 1322, 1485, BL, 1.4), xpr([(10, 89.5), (14.5, 92), (16, 97), (16, 101), (14.5, 106)], 1319, 1457, BL, 1.2), bp([(1456, 94), (1462, 94), (1464, 97), (1464, 104), (1461, 107), (1456, 107)], 9, 1.2, N2, 0), lathe_('sc', [(1310, 0), (1310, 22), (1313, 24), (1322, 24), (1322, 0)], 122, N2, 30), lathe_('sd', [(1300, 0), (1300, 9), (1320, 9), (1320, 0)], 99, N2, 16)]
    p += [bp([(1324, 121), (1328, 118), (1333, 118), (1333, 142), (1329, 142), (1324, 139)], 27.6, .9, SI, 0)]
    OUT = [(1280, 180), (1286, 184), (1289, 198), (1303, 198), (1316, 188), (1328, 183), (1482, 184), (1491, 178), (1492, 112), (1500, 103), (1514, 97), (1529, 93.5), (1526, 170), (1525, 253), (1420, 238), (1300, 220), (1286, 217), (1280, 210)]
    p += [bp(OUT, 22, 6, W, 0), bp([(1300, 176), (1495, 176), (1495, 200), (1306, 200)], 19, 1, EB, 0), bp([(1484, 110), (1494, 110), (1494, 180), (1484, 180)], 21, 1.5, EB, 0), bp([(1262, 176), (1284, 176), (1284, 186), (1262, 186)], 14, 1, EB, 0)]
    p += [bp([(1528, 93.5), (1550, 89), (1554, 92), (1554, 99), (1545, 126), (1540.5, 160), (1540.5, 198), (1545, 232), (1549, 248), (1545, 255), (1525, 253.5), (1526, 170)], 24.5, 5, BR, 0)]
    for s in (1, -1):
        p += [mat(tube_path('sr', [Vector((X(u), s * 25.6, Z(129.5))) for u in (1334, 1482)], 1.9, BR, 8), BR)]
        for u, v in ((1311, 162), (1294, 179), (1425, 151), (1457, 142)): p += screw(u, v, 4.4, s, 25, RU)
        p += screw(1474, 119, 4.6, s, 27, RU) + screw(1332, 198, 5.6, s, 22, BR) + screw(1466, 204, 5.6, s, 22, BR) + [ribbon(cl(arc(1463, 169, 5.6, -90, 90, 7) + arc(1414, 169, 5.6, 90, 270, 7)), .7, s, 25, SI, .5)]
        p += [plt(arc(1367, 170, 5.4, 0, 180, 8) + arc(1367, 160, 5.4, 180, 360, 8), s, 25, EB, .5), ribbon(cl(arc(1367, 170, 5.4, 0, 180, 8) + arc(1367, 160, 5.4, 180, 360, 8)), .8, s, 25, RU, 1.0)] + screw(1367, 159.5, 3.6, s, 25.3, SI) + screw(1367, 170, 3.2, s, 25.3, SI)
        p += [btxt('A.1943', 1330, 99.5, 5.4, s, 16, EB, 0, .9), scroll_([(1508, 123), (1504, 125), (1508, 129), (1503, 131), (1506, 135), (1510, 131)], .9, s, 22, G), ribbon(dens([(1497, 168), (1508, 166), (1516, 170), (1524, 172)], 3), .7, s, 22, EB, .3), ribbon(dens([(1340, 209), (1420, 212), (1500, 206)], 8), .4, s, 22, EB, .3), ribbon([(1428, 190), (1428, 208)], .4, s, 22, EB, .3)]
        p += [ribbon([(1324, 95), (1454, 95)], .7, s, 15.6, EB, .5)]
    for k, u in enumerate((1436, 1444)): p.append(bp([(u, 238), (u + 4, 238), (u + 4, 250), (u, 250)], 3, .8, N2, 0))
    p.append(mat(tube_path('lp', [Vector((X(1442) + 7 * MMPX * math.sin(t), 0, Z(258) + 11 * MMPX * math.cos(t))) for t in [6.2832 * k / 22 for k in range(23)]], 2.2, N2, 8), N2))
    return J('Stock', [q for q in p if q])

def build_grip():
    W, BR, EB, G = M['wod'], M['brs'], M['drk'], M['gld']; p = [bp([(1181, 204), (1258, 204), (1250, 212), (1241, 222), (1238, 236), (1242, 248), (1272, 304), (1270, 310), (1226, 318), (1216, 318), (1211, 311), (1213, 301), (1190, 256), (1180, 248)], 16, 5, W, 0)]
    for s in (1, -1):
        Q = [(1200, 248), (1220, 237), (1225, 240), (1256, 296), (1224, 303)]; p += [plt(Q, s, 16, M['bz2'], .9), ribbon(cl(Q), .7, s, 16.9, G, .4)]
        for P_, w in (([(1219, 256), (1213, 259), (1210, 254), (1212, 248), (1219, 247), (1226, 254), (1228, 268), (1228, 282), (1234, 293), (1243, 296), (1245, 291), (1240, 290)], 1.5), ([(1216, 249), (1223, 256), (1225, 270), (1225, 284), (1231, 296), (1237, 298)], .7), ([(1222, 247), (1219, 242), (1223, 239)], .8), ([(1229, 270), (1234, 268)], .8)): p.append(ribbon(cr2(P_, 5), w, s, 16.9, G, .6, .5))
        p += [ribbon([(1182, 246), (1196, 212)], .8, s, 16, EB, .3)]
    return J('Grip', [q for q in p if q])

def build_mag():
    BL, EB, N2, RU, SI = M['blu'], M['drk'], M['gy2'], M['rst'], M['sil']; L = lambda a, t: (a[0] - 14.5 * t, a[1] + 0 * t)
    p = [bp([(1003, 205), (1088, 205), (1086, 250), (1077, 352), (1072, 356), (988, 352), (985, 347), (997, 225)], 13, 2.5, BL, 0)]
    f = lambda q, t: (999 + 86 * q - (13 - 4 * q) * t, 232 + 118 * t + 3 * q)
    for s in (1, -1):
        for a, b, m, h in ((.02, .13, BL, 2.0), (.29, .50, BL, 2.2), (.56, .74, BL, 2.2), (.80, .97, BL, 2.0)): p.append(bp([f(a, -.05), f(b, -.05), f(b, .96), f(a, .96)], 1.6, 1.0, m, s * (12.4 + h * .5)))
        for a, b in ((.15, .27), (.51, .55), (.75, .79)): p += [plt([f(a, -.05), f(b, -.05), f(b, .95), f(a, .95)], s, 13, EB, .25), ribbon([f(a, .955), f(b, .955)], .9, s, 13, SI, .6)]
        p.append(ribbon([f(.02, 0), f(.02, .95)], .6, s, 14.9, SI, .3))
    p.append(bp([(985, 344), (1077, 350), (1076, 357), (1070, 359), (988, 355), (984, 350)], 15, 1.6, N2, 0))
    return J('Mag', [q for q in p if q])

def build_coils():                                                          # copper windings that turn round the hot cells
    CO = M['cop']; p = []
    for a, b, n in ((1001, 1056, 4), (1103, 1165, 4.5)):
        N_ = int(n * 22)
        for ph in (0, 3.1416): p.append(mat(tube_path('cx', [Vector((X(a + (b - a) * k / N_), 15.2 * MMPX * math.sin(ph + 6.2832 * n * k / N_ * .5), Z(CV) + 15.2 * MMPX * math.cos(ph + 6.2832 * n * k / N_ * .5))) for k in range(N_ + 1)], 1.25, CO, 7), CO))
        for k in range(6): t = 1.0472 * k; p.append(mat(tube_path('cy', [Vector((X(u), 15.6 * MMPX * math.sin(t), Z(CV) + 15.6 * MMPX * math.cos(t))) for u in (a - 1, b + 1)], .7, CO, 5), CO))
        for u in (a, b - 2): p.append(lathe_('cz', [(u, 14), (u, 16), (u + 2, 16), (u + 2, 14), (u, 14)], CV, CO, 30))
    return J('SpinCoils', p)

def build_all():
    materials(); O = {}
    tiled('wod', 'tile_wood.png', (.009, .0042, .0026), (.060, .0215, .0090), .22, 190, (.58, .36)); nt = M['wod'].node_tree; mp = next(n for n in nt.nodes if n.type == 'MAPPING'); tc = next(n for n in nt.nodes if n.type == 'TEX_COORD'); sp = nt.nodes.new('ShaderNodeSeparateXYZ'); cb = nt.nodes.new('ShaderNodeCombineXYZ'); ad = nt.nodes.new('ShaderNodeMath'); ad.operation = 'ADD'
    im = next(n for n in nt.nodes if n.type == 'TEX_IMAGE'); im.projection = 'FLAT'; nt.links.new(tc.outputs['Object'], sp.inputs[0]); ay = nt.nodes.new('ShaderNodeMath'); ay.operation = 'ABSOLUTE'; nt.links.new(sp.outputs[1], ay.inputs[0]); nt.links.new(sp.outputs[2], ad.inputs[0]); nt.links.new(ay.outputs[0], ad.inputs[1]); nt.links.new(sp.outputs[0], cb.inputs[0]); nt.links.new(ad.outputs[0], cb.inputs[1]); nt.links.new(cb.outputs[0], mp.inputs['Vector'])
    tiled('clo', 'tile_carbon.png', (.135, .110, .070), (.255, .215, .145), .18, 6, (.95, .85)); tiled('cl2', 'tile_carbon.png', (.075, .06, .04), (.19, .16, .11), .2, 7, (.95, .9))
    plasma('pls', ((.30, (.55, .075, .004)), (.44, (1.0, .24, .01)), (.56, (1.0, .50, .035)), (.70, (1.0, .86, .25))), 26)
    for n, f in (('Barrels', build_barrels), ('Shroud', build_shroud), ('Handguard', build_guard), ('Blade', build_blade), ('Frame', build_frame), ('Optic', build_optic), ('RecoilBolt', build_bolt), ('Stock', build_stock), ('Grip', build_grip), ('Mag', build_mag), ('SpinCoils', build_coils)): O[n] = f(); O[n].name = n; print('BUILT', n, len(O[n].data.polygons), flush=True)
    P_ = M['pls']; c = [lathe_('pc', [(a, 0), (a, 13.2), (b, 13.2), (b, 0)], CV, P_, 30) for a, b in ((998, 1058), (1100, 1168), (1215, 1264))] + [lathe_('pc', [(1262, 0), (1262, 10), (1284, 10), (1284, 0)], CV, P_, 24)]
    for s in (1, -1):
        for u in (1013, 1043, 1073): c.append(vl(u, s * 35.5, [(159, 2), (159, 8.4), (198, 8.4), (198, 2)], P_))
    O['PlasmaCells'] = join('PlasmaCells', c)
    H = M['hot']; h = []                                                    # bright filaments inside the third cell and the capsules
    for k in range(8): t = .3927 + .7854 * k; h.append(mat(tube_path('hf', [Vector((X(u), 13.6 * MMPX * math.sin(t), Z(CV) + 13.6 * MMPX * math.cos(t))) for u in (1219, 1258)], 1.1, H, 6), H))
    O['GlowFil'] = join('GlowFil', h)
    O['Trigger'] = limb([(1158, 198, 7, 4.5), (1162, 209, 5.6, 4.5), (1162, 221, 4.2, 4.2), (1158, 231, 3, 4), (1151, 239, 2, 3.4), (1148, 239, .8, 2.4)], M['brs'], 12, 0, 4)
    O['OpticLens'] = lathe_('ln', [(1076.5, 0), (1076.5, 8.4), (1077.5, 8.4), (1077.5, 0)], 58, M['lens'], 28)
    for n in ('Barrels', 'Shroud', 'Handguard', 'Frame', 'Stock', 'PlasmaCells'):
        for v in O[n].data.vertices:
            a = abs(v.co.y); t = min(1, max(0, (a - 17) / 4)); v.co.y += math.copysign(4.5 * t * t * (3 - 2 * t), v.co.y)
    tri_report(O); par = {n: 'Frame' for n in O if n != 'Frame'}
    return finish(O, 'Rifle', par, {'Trigger': P3(1160, 203), 'SpinCoils': P3(1082, CV), 'Mag': P3(1045, 225), 'RecoilBolt': P3(1296, 98)})
