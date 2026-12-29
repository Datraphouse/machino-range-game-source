# UNDERSUIT, BREASTPLATE, MANTLE, BACK MEDALLION, WAIST WRAP, BELT
TW = 'auto:torso'; T = dict(region='torso', w=TW); CH = dict(region='torso', w='mixamorig:Spine2'); BW = 'mixamorig:Hips'
ta = sp([1.00, 1.08, 1.14, 1.20, 1.27, 1.34, 1.41, 1.47, 1.52, 1.56, 1.60], [.150, .142, .137, .138, .148, .160, .168, .164, .138, .092, .060])
tf = sp([1.00, 1.08, 1.14, 1.20, 1.27, 1.34, 1.41, 1.47, 1.52, 1.56, 1.60], [-.100, -.100, -.098, -.100, -.106, -.112, -.112, -.098, -.074, -.052, -.040])
tb = sp([1.00, 1.08, 1.14, 1.20, 1.27, 1.34, 1.41, 1.47, 1.52, 1.56, 1.60], [.112, .102, .098, .100, .108, .118, .126, .127, .120, .108, .092])
def tds(th, z, x, y): return .0016 * np.sin(z * 170 + 4 * np.sin(2 * th)) * gs(z, 1.15, .07) + np.where(np.cos(th) < 0, 1, 0) * (-.008 * np.exp(-((np.abs(np.arctan2(np.sin(th), -np.cos(th)))) / .22)**2) * gs(z, 1.33, .16) + .006 * np.exp(-((np.abs(np.arctan2(np.sin(th), -np.cos(th))) - .8) / .4)**2) * gs(z, 1.44, .07))
P, Fc = loftz(np.linspace(1.00, 1.545, 32), ta, tf, tb, 2.35, nu=72, disp=tds); obj('Suit', P, Fc, 'suit', sharp=70, **T); TS = Surf(*loftz(np.linspace(.99, 1.60, 70), ta, tf, tb, 2.35, nu=128, disp=tds))
def tv(p): a = p[0] / .15; d = V((math.sin(a), -math.cos(a), 0)); return V((0, 0, p[1])) + d * .5, -d
tv.R0 = .15
def _t(q): return (math.atan2(q.x, -q.y) * .15, q.z)
Vf = lambda px, py: _t(TS.ray((X(px), -1, Z(py)), (0, 1, 0))[0]); Vb = lambda px, py: _t(TS.ray((XB(px), 1, Z(py)), (0, -1, 0))[0]); Vs = lambda px, py: _t(TS.ray((1, YS(px), Z(py)), (-1, 0, 0))[0])
# overlapping diagonal straps of the undersuit
for i, (a, b, c) in enumerate((((228, 172), (240, 180), (250, 193)), ((216, 180), (236, 192), (249, 206)), ((236, 199), (246, 212), (249, 226)))): strap(f'SuitStrap{i}', TS, tv, [Vf(*a), Vf(*b), Vf(*c)], .030, .0034, 'suit2', 'torso', smooth=4, bev=.0014, lift=.0012 * i, w=TW, mir=True)
for i, y in enumerate((212, 226)): strap(f'SuitBack{i}', TS, tv, [Vb(612, y - 14), Vb(596, y), Vb(582, y + 9)], .032, .0032, 'suit2', 'torso', smooth=4, bev=.0014, lift=.0010 * i, w=TW, mir=True)
for i, y in enumerate((204, 219)): strap(f'SuitSide{i}', TS, tv, [Vs(925, y + 4), Vs(945, y), Vs(966, y - 5)], .030, .0030, 'suit2', 'torso', smooth=4, bev=.0014, lift=.0010 * i, w=TW, mir=True)
# ---- breastplate: its own convex shell (side sheet: 20 mm to 50 mm proud of the suit)
by = [188, 191, 196, 202, 209, 217, 226, 236, 246, 256, 266, 276, 284, 287.5]
bw = [22, 30, 37.5, 43, 47.5, 50, 50, 47, 41, 34, 27, 20.5, 17, 18.5]; bfy = [901, 897, 893.5, 891, 889.5, 888.4, 888, 888.6, 889.6, 891, 892.4, 893.6, 894, 893]; bsy = [907, 910, 913, 915.5, 919, 923.5, 926, 922, 916, 911, 906.5, 903.5, 902, 901]
zz = [Z(v) for v in by]; bpw = sp(zz, [v * K for v in bw]); bpf = sp(zz, [YS(v) for v in bfy]); bps = sp(zz, [YS(v) for v in bsy]); sline = sp([Z(v) for v in (207, 214, 220, 226, 234, 245, 262, 287)], [v * K for v in (47, 37, 26, 18, 12.5, 10, 9.5, 12.5)])
G = []
for z in np.r_[np.linspace(Z(188), Z(200), 6)[:-1], np.linspace(Z(200), Z(280), 26), Z(284), Z(287.5)]:
    row = []
    for u in np.linspace(-1, 1, 41):
        ph = u * pi / 2; s, c = math.sin(ph), math.cos(ph); w_, f_, s_ = float(bpw(z)), float(bpf(z)), float(bps(z)); x = w_ * math.copysign(abs(s)**.90, s); y = s_ + (f_ - s_) * abs(c)**.78
        lift_ = .0042 * float(ss(abs(x) - float(sline(z)), -.001, .010)) * float(ss(Z(205) - z, 0, .02)); n = V((x / (w_ + .02), -1, 0)).normalized(); row.append(V((x, y, z)) + n * lift_)
    G.append(row)
bp, BP, edge_ = shell('Breastplate', G, .0060, 'copper', flip=True, sharp=50, **CH); BP = Surf([p for r in G for p in r], [f[::-1] for f in grid(len(G[0]), len(G), False)])
tube3('BreastRim', resample(edge_, .010, True), .0030, 'silver', 'torso', 6, closed=True, w=CH['w'])
f2 = lambda px, py: (X(px), Z(py))
def bl(nm, P, r=.0021, sm=5, mat='silver', mir=True): return tube3(nm, line(BP, vfront, [f2(*p) for p in P], r * .25, .007, sm), r, mat, 'torso', 6, w=CH['w'], mir=mir)
bl('BpS', [(247, 208.5), (238, 214), (227, 219.5), (219, 226), (213.5, 234), (211, 245), (210.6, 262), (213.2, 286)], .0026); bl('BpF', [(208, 188.5), (210, 200), (212.5, 212), (214.4, 222)], .0017); bl('BpV', [(214, 210), (211.5, 221), (206, 233), (201.6, 242)], .0014, 3)
bl('BpH', [(188, 209), (194, 207)], .0010, 0) if False else None
# amber sun-washed centre panel between the S lines
cp = [(0, 191), (6.5, 190.5), (8.6, 201), (11, 212), (9.5, 221), (4.5, 232), (0, 240)]; plate('BpAmber', BP, vfront, mirh([(a * K, Z(b)) for a, b in cp]), .0012, 'amber', 'torso', bev=.0008, res=.014, edge=.010, w=CH['w'])
# ---- medallion in gold cords under the collar
mc = Vf(203, 173); 
for nm, rx, ry in (('MedC', .050, .0285),): cords(nm, TS, tv, oval(mc, rx, ry, 0, 22), 5, .0044, .0026, 'cordg', 'torso', 0, True, lift=.012, dome=.002, w=CH['w'])
plate('MedBase', TS, tv, oval(mc, .058, .036, 0, 24), .013, 'bronze', 'torso', bev=.002, edge=.012, res=.016, w=CH['w']); gemat('MedGem', frame(TS, tv, mc, 0, .0135), .0385, .0185, .0085, 'torso', 'cordg', .0020, seg=24, w=CH['w'])
# left pectoral loop (character's left only) + cords running from the medallion
lc = Vf(236, 183); plate('PecBase', TS, tv, oval(lc, .030, .043, .30, 20), .008, 'bronze', 'torso', bev=.002, edge=.012, res=.016, w=CH['w']); cords('PecC', TS, tv, oval(lc, .0245, .038, .30, 20), 5, .0042, .0024, 'cordg', 'torso', 0, True, lift=.008, dome=.002, w=CH['w']); gemat('PecGem', frame(TS, tv, lc, .30, .0095), .0135, .0255, .0080, 'torso', 'cordg', .0018, w=CH['w'])
cords('PecTail', TS, tv, [Vf(204, 187), Vf(217, 187.5), Vf(229, 193), Vf(238, 202)], 4, .0042, .0023, 'cordg', 'torso', lift=.004, w=CH['w']); cords('PecTail2', TS, tv, [Vf(243, 172), Vf(247, 184), Vf(245, 198), Vf(239, 209)], 4, .0042, .0023, 'cordg', 'torso', lift=.005, w=CH['w'])
# ---- mantle: winged gold collar. Columns front -> back on the left half: inner ring, body, outer edge
MC = [((0, -.082, 1.511), (0, -.094, 1.503), (0, -.110, 1.494)),
      ((.040, -.074, 1.512), (.050, -.096, 1.500), (.055, -.120, 1.486)),
      ((.066, -.052, 1.517), (.092, -.092, 1.500), (.112, -.128, 1.458)),
      ((.078, -.030, 1.523), (.118, -.080, 1.508), (.168, -.126, 1.4260)),
      ((.085, -.006, 1.530), (.146, -.052, 1.525), (.205, -.090, 1.480)),
      ((.090, .020, 1.538), (.162, -.008, 1.543), (.243, -.036, 1.532)),
      ((.094, .046, 1.548), (.168, .036, 1.550), (.277, .040, 1.578)),
      ((.102, .074, 1.570), (.164, .078, 1.548), (.238, .092, 1.530)),
      ((.098, .098, 1.594), (.152, .112, 1.546), (.190, .138, 1.476)),
      ((.084, .116, 1.616), (.126, .138, 1.556), (.139, .174, 1.4320)),
      ((.064, .129, 1.635), (.092, .154, 1.574), (.092, .187, 1.478)),
      ((.034, .137, 1.6485), (.048, .163, 1.586), (.045, .192, 1.518)),
      ((0, .140, 1.6520), (0, .167, 1.592), (0, .194, 1.532))]
def mpt(col, t):      # col float along the columns; inner/body smooth, outer edge straight with cusps at the lobes and the tip
    i = min(int(col), len(MC) - 2); f = col - i; n = len(MC)
    def cat(r):
        g = lambda j: V(MC[j][r]) if 0 <= j < n else (lambda q: V((-q[0], q[1], q[2])))(MC[-j if j < 0 else 2 * (n - 1) - j][r])
        a, b, c, d = g(i - 1), g(i), g(i + 1), g(i + 2); return .5 * ((2 * b) + (c - a) * f + (2 * a - 5 * b + 4 * c - d) * f * f + (3 * b - a - 3 * c + d) * f**3)
    I_, B_m = cat(0), cat(1); O_ = V(MC[i][2]).lerp(V(MC[i + 1][2]), f); return (I_ * (1 - t)**2 + (B_m * 2 - (I_ + O_) * .5) * 2 * t * (1 - t) + O_ * t * t)
cols = np.linspace(0, 12, 49); full = [(-1, c) for c in cols[::-1]] + [(1, c) for c in cols[1:]]
full = [(1, c) for c in cols] + [(-1, c) for c in cols[::-1][1:-1]]; nr = 13; nc = len(full); G = [[(lambda q, s=s: V((q.x * s, q.y, q.z)))(mpt(c, t)) for s, c in full] for t in np.linspace(0, 1, nr)]
vs = [p for r in G for p in r]; MS = Surf(vs, grid(nc, nr)); up_ = 1 if MS.n[nc * 6 + 3].z > 0 else -1; low_ = [p - n * up_ * .0055 for p, n in zip(MS.v, MS.n)]; N = len(vs)
fs = grid(nc, nr) + [tuple(i + N for i in f[::-1]) for f in grid(nc, nr)] + [(a, (a + 1) % nc, (a + 1) % nc + N, a + N) for a in range(nc)] + [((nr - 1) * nc + (a + 1) % nc, (nr - 1) * nc + a, (nr - 1) * nc + a + N, (nr - 1) * nc + (a + 1) % nc + N) for a in range(nc)]
mt = obj('Mantle', vs + low_, fs, 'amber', sharp=50, **CH)
pass
tube3('MantleRim', G[-1], .0036, 'silver', 'torso', 6, closed=True, w=CH['w']); tube3('MantleIn', G[0], .0040, 'copper_lt', 'torso', 6, closed=True, w=CH['w'])
def onm(p, h=.0): q, n = MS.near(p); return q + n * up_ * h
def ml(nm, P, r=.0022, mat='silver', h=.0014, mir=True): return tube3(nm, [onm(p, h) for p in resample(catmull(P, 5), .010)], r, mat, 'torso', 5, w=CH['w'], mir=mir)
ml('MantleRing', [mpt(c, .42) for c in np.linspace(1.2, 8.2, 12)]); ml('MantleRing2', [mpt(1.2, .42), mpt(1.1, .7), mpt(1.0, 1.)]); ml('MantleLobeF', [mpt(1.75, 1.), mpt(2.4, .72), mpt(3.1, .62), mpt(3.8, .74), mpt(4.35, 1.)]); ml('MantleLobeB', [mpt(7.75, 1.), mpt(8.4, .74), mpt(9., .64), mpt(9.6, .72), mpt(10.2, 1.)])
ml('MantleSeamB', [mpt(7.4, .30), mpt(9, .55), mpt(10.6, .82), mpt(12, .96)])
# copper inner ring, gem lobes and high back plate: thin fitted plates whose borders are the traced lines
def patch(nm, c0, c1, lo_, hi_, n, m, mat, h=.0016, mir=True):
    vs = [onm(mpt(c0 + (c1 - c0) * i / n, lo_(c0 + (c1 - c0) * i / n) + (hi_(c0 + (c1 - c0) * i / n) - lo_(c0 + (c1 - c0) * i / n)) * j / m), h) for j in range(m + 1) for i in range(n + 1)]; return obj(nm, vs, grid(n + 1, m + 1, False), mat, 'torso', w=CH['w'], mir=mir, sharp=60)
cF = sp([1.75, 2.4, 3.1, 3.8, 4.35], [1., .72, .62, .74, 1.]); cB = sp([7.75, 8.4, 9., 9.6, 10.2], [1., .74, .64, .72, 1.]); cH = sp([7.4, 9., 10.6, 12.], [.30, .55, .82, .96]); one = lambda c: .985
patch('LobeF', 1.80, 4.30, lambda c: float(cF(c)), one, 18, 4, 'copper_lt'); patch('LobeB', 7.80, 10.15, lambda c: float(cB(c)), one, 18, 4, 'copper_lt'); patch('CollarRing', 0, 7.4, lambda c: .02, lambda c: .42 if c > 1.2 else .97, 40, 4, 'copper_lt'); patch('CollarBack', 7.4, 12., lambda c: .02, lambda c: float(cH(c)), 24, 8, 'copper_lt')
for o_ in ('MantleRing', 'MantleRing2', 'MantleLobeF', 'MantleLobeB', 'MantleSeamB'): pass
def mfr(p, h):
    q, n = MS.near(p); n = n * up_; x = V((0, 0, 1)).cross(n).normalized(); y = n.cross(x); q = q + n * h; return Matrix(((x.x, y.x, n.x, q.x), (x.y, y.y, n.y, q.y), (x.z, y.z, n.z, q.z), (0, 0, 0, 1)))
gemat('MantleGemF', mfr(mpt(3.02, .82), .0012), .0165, .0125, .0065, 'torso', 'copper', .0018, mir=True, w=CH['w']); gemat('MantleGemB', mfr(mpt(9.0, .82), .0012), .0155, .0125, .0065, 'torso', 'copper', .0018, mir=True, w=CH['w'])
# ---- back: copper arch, sun-dial medallion, gem column
b2 = lambda dx, py: (-dx * K, Z(py)); arch_ = [(0, 154), (15, 158), (27, 169), (37.5, 183), (33, 193), (24, 200), (13, 206), (9.5, 214), (9, 232), (0, 232.5)]; mh = lambda H: mirh([(a * K, Z(b)) for a, b in H])
plate('BackArch', TS, vback, mh(arch_), .0220, 'bronze', 'torso', bev=.0035, seg=2, edge=.012, res=.018, w=CH['w']); BAS = surf_of(bpy.data.objects['BackArch'])
M = frame(TS, vback, (0, Z(181)), 0, .0230); rg = lambda nm, r0, r1, h, mat, z0=0.: lathe(nm, M, [(r1, z0 - .004), (r1, z0 + h * .7), (r1 - .002, z0 + h), (r0 + .002, z0 + h), (r0, z0 + h * .7), (r0, z0 - .004)], mat, 'torso', 36, w=CH['w'])
def ringl(nm, r0, r1, h, mat):
    o = rg(nm, r0, r1, h, mat); bm = bmesh.new(); bm.from_mesh(o.data); bmesh.ops.delete(bm, geom=[f for f in bm.faces if len(f.verts) > 8], context='FACES'); bm.to_mesh(o.data); bm.free(); return o
ringl('DialO', 18.5 * K, 22.5 * K, .0085, 'cordg'); ringl('DialM', 15.8 * K, 17.6 * K, .0060, 'halo'); ringl('DialI', 9.6 * K, 12 * K, .0085, 'cordg'); lathe('DialBack', M, [(18 * K, .0005), (0, .0012)], 'cavity', 'torso', 30, w=CH['w']); gemat('DialGem', M @ Matrix.Translation((0, 0, .004)), 8.4 * K, 8.4 * K, .012, 'torso', 'cordg', .0024, seg=24, w=CH['w'])
for i in range(4): fbox(f'DialSp{i}', M @ Matrix.Rotation(i * pi / 2, 4, 'Z') @ Matrix.Translation((14.8 * K, 0, 0)), 6.5 * K, 2.6 * K, .0065, 'cordg', 'torso', bev=.0008, w=CH['w'])
for s in (-1, 1): fbox(f'DialBar{s}', M @ Matrix.Translation((s * 29.5 * K, 0, -.002)), 14 * K, 3 * K, .0060, 'cordg', 'torso', bev=.001, w=CH['w']); keyblock(f'BackKey{s}', frame(TS, vback, (s * 24.5 * K, Z(208)), 0, .008) @ Matrix.Rotation(rad(s * 38), 4, 'Z') @ Matrix.Rotation(pi / 2, 4, 'X'), 12.5 * K, 10 * K, .016, 'bronze', 'torso', t=.2, w=CH['w'])
SPW = lambda z: TW
for i, (py, hw, hh) in enumerate(((237, 17.5, 15), (257, 17.5, 15))): plate(f'SpineD{i}', TS, vback, mh([(0, py - hh), (6, py - hh * .62), (hw, py), (6, py + hh * .62), (0, py + hh)]), .0100, 'bronze', 'torso', bev=.0028, seg=2, edge=.010, res=.016, w=TW)
plate('SpineBar', TS, vback, mh([(0, 230), (8, 230), (8.5, 274), (0, 274)]), .0115, 'bronze', 'torso', bev=.0022, edge=.012, res=.018, w=TW)
for i, py in enumerate((224.5, 244, 264.5)): M_ = frame(TS, vback, (0, Z(py)), 0, .0110 if i else .0150); lathe(f'SpineDisc{i}', M_, [(8.2 * K, -.003), (8.2 * K, .0030), (7.2 * K, .0045), (5.4 * K, .0045), (5.0 * K, .0020)], 'halo', 'torso', 22, w=TW); gemat(f'SpineGem{i}', M_ @ Matrix.Translation((0, 0, .003)), 4.8 * K, 4.8 * K, .0075, 'torso', 'cordg', .0014, w=TW)
# ---- purple wrap round the waist
def wf(u, v): return .0030 * math.sin(v * 150 + u * 38) + .0018 * math.sin(v * 330 + u * 60)
wr = [Vf(249.5, 238), Vf(238, 250), Vf(229, 263), Vf(222, 276), Vf(217, 292), Vs(934, 292), Vb(560, 292), Vb(557, 273), Vb(548, 260), Vb(533, 250), Vb(520, 244), Vs(945, 240), Vs(925, 241)]
wr = [(a if a > -.05 else a + 2 * pi * .15, b) for a, b in wr]; plate('WaistWrap', TS, tv, wr, .0105, 'purple', 'torso', bev=.0030, seg=2, res=.011, edge=.010, hf=wf, w=TW, mir=True, sharp=60)
for i in range(3): strap(f'WrapFold{i}', TS, tv, [Vf(246 - 5 * i, 246 + 6 * i), Vf(232 - 3 * i, 262 + 7 * i), Vf(224 - 2 * i, 283 + 2 * i)], .016, .0040, 'purple', 'torso', smooth=5, bev=.0018, lift=.0095, w=TW, mir=True)
# ---- belt
ba = sp([.92, .98, 1.04, 1.09, 1.135], [.204, .201, .190, .174, .162]); bf = sp([.92, .98, 1.04, 1.09, 1.135], [-.160, -.157, -.149, -.138, -.130]); bb_ = sp([.92, .98, 1.04, 1.09, 1.135], [.164, .161, .150, .133, .122]); BS = Surf(*loftz(np.linspace(.915, 1.14, 16), ba, bf, bb_, 2.25, nu=96)); BLk = dict(region='belt', w=BW)
def bv(p): a = p[0] / .16; d = V((math.sin(a), -math.cos(a), 0)); return V((0, 0, p[1])) + d * .5, -d
bv.R0 = .16
_bt = lambda q: (math.atan2(q.x, -q.y) * .16, q.z); Bf = lambda dx, py: _bt(BS.ray((dx * K, -1, Z(py)), (0, 1, 0))[0]); Bb = lambda dx, py: _bt(BS.ray((dx * K, 1, Z(py)), (0, -1, 0))[0]); Bs = lambda px, py: _bt(BS.ray((1, YS(px), Z(py)), (-1, 0, 0))[0])
band('BeltIn', BS, bv, lambda a: 1.066 - .030 * max(0., math.cos(a)), [(-.040, -.022), (-.040, -.002), (.040, -.002), (.040, -.022)], 'darkplate', 'belt', n=56, w=BW)
side = [Bf(12, 288), Bf(30, 285.5), Bf(42, 278), Bf(46.5, 272.5), Bs(934, 280), Bs(955, 274), Bb(40, 274.5), Bb(20, 275), Bb(20, 291), Bb(38, 293), Bs(962, 298), Bs(938, 301), Bs(921, 299), Bf(50, 297), Bf(36, 304), Bf(12, 306)]
def lanes(top, bot, F):      # strands side by side between two edges, each drifting from f0 to f1 across the width
    top, bot = [V(p) for p in top], [V(p) for p in bot]; n = len(top); return [[top[j].lerp(bot[j], f0 + (f1 - f0) * j / (n - 1)) for j in range(n)] for f0, f1 in F]
flow = lanes([Bb(21, 279), Bb(38, 279), Bs(955, 279), Bs(938, 283), Bs(924, 284)], [Bb(21, 290), Bb(38, 292), Bs(955, 298), Bs(938, 300), Bs(926, 299)], [(.02, .20), (.26, .44), (.50, .68), (.74, .90)]) + lanes([Bf(43.5, 280), Bf(36, 285), Bf(27, 289), Bf(18, 291)], [Bf(46, 297), Bf(38, 303), Bf(30, 306), Bf(18, 306)], [(.10, .02), (.36, .22), (.62, .46), (.86, .74)])
plate('BeltSide', BS, bv, side, .0085, 'beltg', 'belt', bev=.0040, seg=2, res=.0075, edge=.009, hf=ridges([(p, .0110, .0035) for p in flow]), w=BW, mir=True, sharp=60); BSS = surf_of(bpy.data.objects['BeltSide'])
for i, p in enumerate(flow):
    tube3(f'BeltFlow{i}_Cord', line(BSS, bv, p, -.0006, .009, 5), .0068 if i % 2 == 0 else .0056, 'beltg', 'belt', 8, rf=taper(.35, .45), w=BW, mir=True)
def off_path(P, d): return offs([V(p) for p in P], d)
top_ = [Bf(14, 289.5), Bf(30, 287), Bf(42, 280), Bf(48, 275), Bs(934, 282.5), Bs(955, 277), Bb(38, 277), Bb(18, 277)]
cords('BeltLine', BS, bv, off_path(top_, .0010), 2, .0052, .0030, 'beltg', 'belt', 5, lift=.0100, stp=.010, w=BW, mir=True)
c_ = V(Bs(917, 289)); wing = [(c_.x + a, c_.y + b) for a, b in ((-.040, .026), (-.014, .054), (.016, .044), (.027, .006), (.034, -.040), (-.006, -.036), (-.036, -.026), (-.029, .0))]; plate('BeltWing', BS, bv, wing, .0165, 'beltg', 'belt', bev=.0040, seg=2, res=.012, edge=.008, crown=.002, w=BW, mir=True); cords('BeltWingL', BS, bv, [(c_.x - .021, c_.y - .022), (c_.x - .017, c_.y + .010), (c_.x + .001, c_.y + .038)], 3, .0052, .0024, 'beltg', 'belt', 5, lift=.0170, w=BW, mir=True)
cords('WingC', BS, bv, [(c_.x + .0135 * math.cos(a), c_.y + .0150 * math.sin(a)) for a in np.linspace(.9, 5.4, 12)], 2, .0050, .0028, 'beltg', 'belt', 0, lift=.0175, w=BW, mir=True)
bk = [(0, 288), (18, 288.5), (30, 291), (38, 296), (38.5, 303), (32, 310), (22, 313), (14, 316), (9, 323), (0, 331)]
def bkh(u, v):
    x, y = abs(u) / K, (605 - v / K); e = math.hypot(x / 1.42, (y - 313) / .98) + .35 * math.sin(4 * math.atan2(313 - y, x)); up = float(ss(314 - y, 0, 6)); h = .011 * math.exp(-(u / .07)**2)
    h += up * .0095 * math.exp(-((e - 14) / 8)**2)
    d = math.hypot((x - 29) / 1.15, y - 304.5)
    if d < 9: h += .0085 * (1 - (d / 9)**2)
    return h
plate('Buckle', BS, bv, mirh([Bf(a, b) for a, b in bk]), .0140, 'beltg', 'belt', bev=.0040, seg=2, res=.0048, edge=.007, crown=.002, hf=bkh, w=BW, sharp=60); BKS = surf_of(bpy.data.objects['Buckle'])
for i in range(4):      # carved bands, thick in the middle, dying into the scrolls
    e_ = 13.2 + 3.75 * i; P = [(e_ * 1.42 * math.sin(t) * K, Z(313 - e_ * .98 * math.cos(t) - .5 * math.sin(3 * t + i))) for t in np.linspace(-1.30 + .05 * i, 1.30 - .05 * i, 25)]; P = [p for p in P if abs(p[0]) < 36.5 * K and p[1] < Z(289.2)]
    tube3(f'BkArc{i}_Cord', line(BKS, vfront, P, .0008, .0075, 0), .0062, 'beltg', 'belt', 8, rf=taper(.3, .3), w=BW)
for s_ in (1, -1): tube3(f'BkCurl{s_}_Cord', line(BKS, vfront, [(s_ * (29 + (6.6 - 1.05 * a) * math.cos(a * s_ if 0 else a) * 1.1) * K, Z(304.5 - (6.2 - 1.0 * a) * math.sin(a))) for a in np.linspace(0, 5.2, 22)], .0006, .005, 0), .0042, 'beltg', 'belt', 7, rf=taper(.5, .6), w=BW)
lp_ = [(0, 284), (12, 284), (16.5, 282), (18, 285), (14.5, 289.5), (0, 290.5)]; plate('BkLip', BS, bv, mirh([Bf(a, b) for a, b in lp_]), .0250, 'beltg', 'belt', bev=.0050, seg=3, res=.010, edge=.008, crown=.002, w=BW, sharp=60)
sh_ = [(0, 297.5), (8, 299), (13.5, 304), (15, 311), (12, 318), (7.5, 323.5), (4, 326), (0, 332)]; plate('BkShield', BS, bv, mirh([Bf(a, b) for a, b in sh_]), .0310, 'beltg', 'belt', bev=.0050, seg=3, res=.008, edge=.007, crown=.003, w=BW, sharp=60); BKH = surf_of(bpy.data.objects['BkShield'])
cords('BkGem', BKH, vfront, oval((0, Z(310.5)), .0275, .0315, 0, 22), 2, .0056, .0034, 'beltg', 'belt', 0, True, lift=.0006, w=BW); gemat('BeltGem', frame(BKH, vfront, (0, Z(310.5)), 0, .001), .0205, .0245, .0165, 'belt', 'beltg', .0032, seg=24, w=BW)
tube3('BkV_Cord', line(BKH, vfront, [(11 * K, Z(319)), (6.5 * K, Z(323)), (0, Z(328.5)), (-6.5 * K, Z(323)), (-11 * K, Z(319))], .0006, .006, 3), .0028, 'beltg', 'belt', 6, rf=taper(.4, .4), w=BW)
bvp = [(0, 274.5), (18, 274.5), (25, 283), (24, 291), (14, 296), (6, 301), (0, 302.5)]; plate('BeltV', BS, bv, [((a if a >= 0 else a + 2 * pi * .16), b) for a, b in ([Bb(a, b) for a, b in bvp] + [Bb(-a, b) for a, b in bvp[::-1] if a])], .0135, 'beltg', 'belt', bev=.0045, seg=2, res=.012, edge=.009, crown=.003, w=BW, sharp=60); BVS = surf_of(bpy.data.objects['BeltV'])
vt_ = [(0, 277.5), (14.5, 277.5), (11, 285), (6, 291), (0, 295.5)]; bw = lambda q: (q[0] if q[0] >= 0 else q[0] + 2 * pi * .16, q[1]); plate('BeltVt', BVS, bv, [bw(p) for p in ([Bb(a, b) for a, b in vt_] + [Bb(-a, b) for a, b in vt_[::-1] if a])], .0060, 'beltg', 'belt', bev=.0028, seg=2, res=.010, edge=.008, crown=.002, w=BW, sharp=60)
for i, (w_, y0, y1) in enumerate(((18, 277.5, 299),)): tube3(f'BvL{i}_Cord', line(BVS, vback, [(-w_ * K, Z(y0)), (-w_ * .62 * K, Z(y0 + (y1 - y0) * .60)), (0, Z(y1)), (w_ * .62 * K, Z(y0 + (y1 - y0) * .60)), (w_ * K, Z(y0))], .0004, .008, 4), .0032, 'beltg', 'belt', 6, w=BW)
for s_ in (1, -1): tube3(f'BvS{s_}_Cord', line(BVS, vback, [(s_ * a * K, Z(b)) for a, b in ((13, 294.5), (18, 291), (22, 287.5), (22, 284), (18.5, 284.5), (17, 288))], .0004, .006, 4), .0030, 'beltg', 'belt', 6, rf=taper(.5, .4), w=BW)
