# ARMS, built on the left arm (+X, T-pose, dorsal up). arc 0 = outer (up), + = back, - = front, 180 = inner
UA, FA, HA = 'mixamorig:LeftArm', 'mixamorig:LeftForeArm', 'mixamorig:LeftHand'; AW = 'auto:arm_L'; AR = 'arm_L'; RU = 'pauldron_L'
axz = sp([.10, .445, .672, .70], [1.4567, 1.4545, 1.4506, 1.450]); axy = sp([.10, .445, .672, .70], [.0070, .0055, .0034, .003])
kx = [.10, .150, .19, .22, .26, .30, .345, .38, .42, .46, .50, .55, .60, .645, .70]
ay_ = sp(kx, [.066, .068, .067, .065, .061, .057, .053, .055, .060, .061, .054, .046, .042, .037, .035]); az_ = sp(kx, [.066, .070, .068, .063, .057, .053, .050, .053, .058, .058, .052, .044, .039, .034, .031])
def loftx(xs, d=0., nu=40, n=2.1, disp=None, ay=None, az=None):
    P = []; ay = ay or ay_; az = az or az_
    for x in xs:
        for i in range(nu):
            t = 2 * pi * i / nu; s, c = math.sin(t), math.cos(t); e = 2 / n; D = d + (disp(t, x) if disp else 0); P.append(V((x, float(axy(x)) + (float(ay(x)) + D) * math.copysign(abs(s)**e, s), float(axz(x)) + (float(az(x)) + D) * math.copysign(abs(c)**e, c))))
    return P, grid(nu, len(xs))
P0, P1 = V((.10, .0070, 1.4567)), V((.70, .0031, 1.4502)); AV = vcyl(P0, P1, (0, 0, 1), .05)
def A_(deg, x): return (rad(deg) * .05, x - .10)
AS = Surf(*loftx(np.linspace(.10, .70, 90), nu=64))
P, Fc = loftx(np.linspace(.095, .262, 18), 0, 36, 2.04); obj('DeltSleeve', P, Fc, 'suit', RU, w='auto:delt_L', mir=True)
P, Fc = loftx(np.linspace(.235, .392, 16), .0004, 36, disp=lambda t, x: .0010 * math.sin(x * 210 + 2 * math.sin(t))); obj('ArmSleeve', P, Fc, 'suit', AR, w=AW, mir=True)
for i, (a0, a1) in enumerate(((60, 150), (-150, -70), (-20, 60))): strap(f'ArmStrap{i}', AS, AV, [A_(a0, .30), A_((a0 + a1) / 2, .332), A_(a1, .372)], .024, .0028, 'suit2', AR, smooth=4, bev=.0012, lift=.0008, w=AW, mir=True)
# elbow wraps: overlapping horizontal rolls
def wrapd(t, x): u = (x + .010 * math.sin(t + .7)) / .0235; k = u - math.floor(u); return .0058 * (k**.55) * (1 - float(ss(k, .86, 1.))) * float(ss(x, .372, .385)) * (1 - float(ss(x, .500, .512))) + .0004 * math.sin(t * 7 + x * 300)
P, Fc = loftx(np.linspace(.372, .515, 50), .0010, 40, disp=wrapd); obj('ElbowWrap', P, Fc, 'suit2', AR, w=AW, mir=True, sharp=32)
P, Fc = loftx(np.linspace(.50, .672, 16), .0, 32); obj('ForeSleeve', P, Fc, 'suit', AR, w=AW, mir=True)
# bracer: copper cone, open strip with silver arcs on the front, seam lines
BRS = Surf(*loftx(np.linspace(.47, .66, 40), .0030, 64)); fk = dict(w=FA, mir=True)
band('Bracer', BRS, AV, lambda a: .456, [(-.050 - .0, .002), (-.050, .0072), (-.046, .0095), (-.02, .0088), (.02, .0082), (.056, .0085), (.060, .0070), (.060, .001)], 'copper', AR, n=44, sharp=40, **fk)
BR2 = Surf(*loftx(np.linspace(.47, .66, 40), .0120, 64)); tube3('BracerRim', [on(BRS, AV, A_(a, .507 + .004 * math.cos(rad(a * 2))), .0080)[0] for a in np.linspace(-180, 180, 41)[:-1]], .0026, 'silver', AR, 6, closed=True, **fk)
plate('BracerInset', BR2, AV, [A_(-98, .505), A_(-56, .512), A_(-40, .545), A_(-34, .610), A_(-82, .612), A_(-104, .560)], .0010, 'suit2', AR, bev=.0005, edge=.010, res=.014, sink=.004, **fk)
for i in range(4): tube3(f'BracerLine{i}', line(BR2, AV, [A_(-96 + 13 * i, .612), A_(-93 + 14 * i, .575), A_(-78 + 13 * i, .540), A_(-52 + 9 * i, .514 + .004 * i)], .0014, .007, 5), .0023, 'silver', AR, 6, **fk)
tube3('BracerEdge', line(BR2, AV, [A_(-106, .614), A_(-106, .56), A_(-97, .520), A_(-86, .505)], .0008, .008, 5), .0026, 'copper_lt', AR, 6, **fk)
# standing outer plate: two facets with a ridge, silver frame. (x, y, height over the arm axis)
hz = lambda x: float(axz(x)); PT = {k: V((x, y, hz(x) + h)) for k, (x, y, h) in dict(A=(.394, -.040, .084), B=(.386, .018, .098), C=(.425, .054, .076), D=(.478, .053, .069), E=(.560, .032, .055), F=(.618, -.004, .051), G=(.606, -.036, .045), H=(.500, -.050, .061)).items()}
_ax = V((0, .004, 1.4525)); PT = {k: _ax + (Matrix.Rotation(rad(24), 4, 'X') @ (p - _ax)) for k, p in PT.items()}
def facet(nm, ks, mat, th=.0055, inn=True):
    p = [PT[k] for k in ks]; c = sum(p, V((0, 0, 0))) / len(p); n = V((0, 0, 0))
    for a, b in zip(p, p[1:] + p[:1]): n += (a - c).cross(b - c)
    n.normalize(); n = n if n.z > 0 else -n; m = len(p); q = [c + (a - c) * .985 for a in p]; ob = obj(nm, p + [a - n * th for a in p] , [tuple(range(m)), tuple(range(m, 2 * m))[::-1]] + [(i, m + i, m + (i + 1) % m, (i + 1) % m) for i in range(m)], mat, AR, sharp=25, **fk); bevelmod(ob, .0012, 2)
    if inn:
        a1 = [c + (a - c) * .74 + n * .0005 for a in p]; a2 = [c + (a - c) * .70 + n * .0024 for a in p]; ob = obj(nm + 'In', a1 + a2, [tuple(range(m, 2 * m))] + [(i, (i + 1) % m, m + (i + 1) % m, m + i) for i in range(m)], inn, AR, sharp=25, **fk)
facet('GuardF', ['A', 'B', 'F', 'G', 'H'], 'copper_lt', inn='amber'); facet('GuardB', ['B', 'C', 'D', 'E', 'F'], 'copper', inn='copper')
tube3('GuardRim', resample([PT[k] - V((0, 0, .002)) for k in 'ABCDEFGH'], .012, True), .0032, 'silver', AR, 6, closed=True, **fk); tube3('GuardRidge', [PT['B'], PT['B'].lerp(PT['F'], .5), PT['F']], .0024, 'silver', AR, 6, **fk)
for k_, ks_ in enumerate((('B', 'F'), ('A', 'H'))): q_ = PT[ks_[0]].lerp(PT[ks_[1]], .72); d_ = V((0, q_.y - .004, q_.z - 1.4525)).normalized(); tube3(f'GuardPost{k_}', [V((q_.x, .004, 1.4525)) + d_ * .036, q_ - d_ * .003], .0060, 'bronze', AR, 6, **fk)
# flared wrist cuff with a point on the outer side
def cuffp(a, t): o = max(0., math.cos(a))**5; r = .044 + (.021 + .036 * o) * t**1.35 + .001; x = .600 + (.052 + .020 * o) * t; return V((x, float(axy(x)) + r * .98 * math.sin(a), hz(x) + r * math.cos(a)))
nA = 48; G = [[cuffp(2 * pi * i / nA, t) for i in range(nA)] for t in np.linspace(0, 1, 8)]; vs = [p for r in G for p in r]; S_c = Surf(vs, grid(nA, 8)); s_ = 1 if (S_c.v[nA * 5] - V((S_c.v[nA * 5].x, 0.003, 1.451))).dot(S_c.n[nA * 5]) > 0 else -1; N = len(vs); vs2 = [p - n * s_ * .0042 for p, n in zip(S_c.v, S_c.n)]
obj('CuffFlare', vs + vs2, grid(nA, 8) + [tuple(i + N for i in f[::-1]) for f in grid(nA, 8)] + [(7 * nA + i, 7 * nA + (i + 1) % nA, 7 * nA + (i + 1) % nA + N, 7 * nA + i + N) for i in range(nA)] + [((i + 1) % nA, i, i + N, (i + 1) % nA + N) for i in range(nA)], 'amber', AR, sharp=50, **fk)
tube3('CuffRim', G[-1], .0030, 'silver', AR, 6, closed=True, **fk); band('CuffRing', BRS, AV, .512, rollprof(.010, .0125, 5), 'copper', AR, n=40, **fk)
P, Fc = loftx(np.linspace(.625, .690, 12), .0030, 36, disp=lambda t, x: .0014 * math.sin(x * 480 + t)); obj('WristWrap', P, Fc, 'suit2', AR, w='auto:hand_L', mir=True)
# ---- shoulder filigree: ribbed gold cords round purple gems (both arms)
uk = dict(w=UA, mir=True); TH = lambda P: [A_(*p) for p in P]
for nm, s in (('F', -1), ('B', 1)):
    c = A_(s * 58, .196); plate('ShBase' + nm, AS, AV, oval(c, .0275, .0385, -s * .25, 20), .0062, 'bronze', RU, bev=.002, edge=.012, res=.016, **uk)
    cords('ShOval' + nm, AS, AV, oval(c, .0225, .0335, -s * .25, 20), 5, .0040, .0024, 'cordg', RU, 0, True, lift=.0062, dome=.002, **uk); gemat('ShGem' + nm, frame(AS, AV, c, -s * .25, .0075), .0120, .0215, .0085, RU, 'cordg', .0018, **uk)
    cords('ShBandA' + nm, AS, AV, TH([(s * 9, .118), (s * 10, .160), (s * 14, .205), (s * 32, .243), (s * 62, .268), (s * 100, .276), (s * 140, .262)]), 4, .0044, .0024, 'cordg', RU, lift=.003, **uk)
    cords('ShBandB' + nm, AS, AV, TH([(s * 128, .165), (s * 112, .215), (s * 86, .252), (s * 50, .280), (s * 20, .297), (0, .309)]), 4, .0042, .0024, 'cordg', RU, lift=.0055, **uk)
strap('ShTip', AS, AV, TH([(0, .286), (0, .322)]), .030, .0085, 'cordg', RU, smooth=0, w1=.006, bev=.002, **uk)
for s in (-1, 1): cords(f'ShOpen{s}', AS, AV, oval(A_(s * 74, .306), .0170, .0290, s * .35, 18), 3, .0044, .0024, 'cordg', RU, 0, True, lift=.002, w=UA, mir='only')
# ---- left arm: ribbed copper armband, crystal flower, silver lattice
lk = dict(w=UA)
def armb(a, d, r): x = .322 + .010 * math.cos(a) + d; return V((x, float(axy(x)) + (float(ay_(x)) + r) * math.sin(a), hz(x) + (float(az_(x)) + r) * math.cos(a)))
band('ArmbandBase', AS, AV, lambda a: .222 + .010 * math.cos(a), [(-.024, -.002), (-.023, .008), (.023, .008), (.024, -.002)], 'copper', RU, n=44, **lk)
for i in range(6): tube3(f'Armband{i}_Cord', [armb(2 * pi * j / 48, -.021 + .0084 * i + .0058 * math.sin(2 * (2 * pi * j / 48) + 1.15 * i), .0105 + .004 * math.sin(pi * i / 5) + .0022 * math.cos(2 * (2 * pi * j / 48) + 1.15 * i)) for j in range(48)], .0058, 'amber' if i in (1, 4) else 'copper', RU, 6, closed=True, **lk)
for i, s in enumerate((-1, 1)):
    cords(f'Lattice{i}', AS, AV, TH([(s * 88, .345), (s * 50, .352), (s * 14, .368), (-s * 14, .384), (-s * 22, .398)]), 2, .0046, .0026, 'silver', RU, lift=.002, **lk); cords(f'LatticeO{i}', AS, AV, oval(A_(s * 42, .372), .0150, .0200, 0, 16), 2, .0042, .0024, 'silver', RU, 0, True, lift=.0035, **lk)
# flower: layered glowing petals (uv.x = base to rim, uv.y = 1 for the dark seeds; the game's glow shader reads both), silver leaves underneath
def petal(c, n, d, R, tilt, wmax, curl, nu=6, nv=6, pt=.0):
    t = d.cross(n).normalized(); G_ = []
    for j in range(nv + 1):
        s = j / nv; a = tilt * (1 - curl * s * s); r = R * (.10 + .90 * s); W_ = wmax * R * (math.sin(pi * min(1, .10 + .78 * s**.8))**.6 if pt == 0 else math.sin(pi * (.12 + .88 * s))**.8 + .02); row = []
        for i in range(nu + 1): w = 2 * i / nu - 1; row.append(c + d * (r * math.cos(a) - .10 * R * w * w * s) + n * (r * math.sin(a) + .16 * R * w * w * (1 - .4 * s)) + t * W_ * w)
        G_.append(row)
    return G_
def bloom(nm, c, n, r, seed, rings, seeds=5):
    n = V(n).normalized(); x = n.cross(V((0, 1, .2))).normalized(); y = n.cross(x); random.seed(seed); vs, fs, uv = [], [], []; o0 = random.random()
    for q, (k, rr, tl, cu, wm, up) in enumerate(rings):
        for i in range(k):
            a = 2 * pi * (i + .5 * q + o0 + random.uniform(-.10, .10)) / k; G_ = petal(c + n * r * up, n, x * math.cos(a) + y * math.sin(a), r * rr * random.uniform(.93, 1.07), rad(tl + random.uniform(-5, 5)), wm, cu); o = len(vs); m = len(G_[0])
            for j, R_ in enumerate(G_): vs += R_; uv += [(.04 + .92 * j / (len(G_) - 1) * (1 - .12 * abs(2 * i_ / (m - 1) - 1)), 0.) for i_ in range(m)]
            fs += [(o + j * m + i_, o + j * m + i_ + 1, o + (j + 1) * m + i_ + 1, o + (j + 1) * m + i_) for j in range(len(G_) - 1) for i_ in range(m - 1)]
    for i in range(seeds):
        a = 2.4 * i; p = c + n * r * .24 + (x * math.cos(a) + y * math.sin(a)) * r * .085 * i**.6; q = r * .075; o = len(vs); vs += [p + n * q * 1.5, p + x * q, p + y * q, p - x * q, p - y * q, p - n * q]; uv += [(.5, 1.)] * 6; fs += [(o, o + 1 + k, o + 1 + (k + 1) % 4) for k in range(4)] + [(o + 5, o + 1 + (k + 1) % 4, o + 1 + k) for k in range(4)]
    ob = obj(nm, vs, fs, 'eye', RU, sharp=80, w=UA); l = ob.data.uv_layers.new(name='UVMap')
    for lp in ob.data.loops: l.data[lp.index].uv = uv[lp.vertex_index]
    return ob
def outp(deg, x, h): q, n = on(AS, AV, A_(deg, x), h); return q, n
def leaves(nm, c, n, r, k, seed):
    n = V(n).normalized(); x = n.cross(V((0, 1, .2))).normalized(); y = n.cross(x); random.seed(seed)
    for i in range(k): a = 2 * pi * (i + random.uniform(-.12, .12)) / k; shell(f'{nm}{i}', petal(c - n * r * .10, n, x * math.cos(a) + y * math.sin(a), r * 1.10, rad(22), .26, .7, 4, 5, 1), .0016, 'silver', RU, w=UA)
BIG = [(7, 1.0, 24, .55, .46, 0.), (6, .80, 46, .45, .46, .03), (5, .56, 64, .35, .48, .05)]; SML = [(6, 1.0, 34, .5, .50, 0.), (5, .66, 60, .4, .52, .04)]
q, n = outp(-8, .296, .016); fn = n + V((-.10, -.30, .05)); bloom('Flower', q, fn, .046, 3, BIG, 9); leaves('FlLeaf', q, fn, .046, 6, 5)
fn = V(fn).normalized(); lathe('FlowerCup', Matrix.Translation(q - fn * .016) @ fn.to_track_quat('Z', 'Y').to_matrix().to_4x4(), [(.012, -.006), (.016, .002), (.021, .010), (.022, .014), (.014, .015), (0, .014)], 'silver', RU, 18, **lk)
for i, (d, x, r) in enumerate(((-62, .298, .027), (-98, .294, .019), (50, .298, .025), (86, .292, .018))): q, n = outp(d, x, .010); bloom(f'Bud{i}', q, n + V((-.15, 0, 0)), r, 11 + i, SML, 3); leaves(f'BudLeaf{i}_', q, n + V((-.15, 0, 0)), r, 4, 20 + i)
# glove palm: smooth union of palm, knuckle pad and thumb base
J = {'Index': [(.7602, -.0659, 1.4457), (.8036, -.0828, 1.4292), (.8326, -.094, 1.4182), (.8567, -.1034, 1.4091)], 'Middle': [(.7746, -.043, 1.4437), (.8218, -.0613, 1.4262), (.8533, -.0734, 1.4146), (.8795, -.0836, 1.4049)], 'Ring': [(.7833, -.019, 1.4424), (.8282, -.0357, 1.4255), (.8581, -.0469, 1.4143), (.883, -.0562, 1.405)], 'Pinky': [(.786, .007, 1.4405), (.8219, -.0064, 1.4269), (.8457, -.0153, 1.4178), (.8656, -.0227, 1.4102)], 'Thumb': [(.7083, -.0578, 1.4204), (.7245, -.0733, 1.413), (.7393, -.0874, 1.4063), (.7533, -.1007, 1.4)]}
def palm():
    R = []; D = [(.640, .0035, .0375, 1.4510, .0300), (.665, .0015, .0365, 1.4500, .0265), (.690, -.0055, .0385, 1.4480, .0240), (.715, -.0140, .0420, 1.4460, .0220), (.740, -.0215, .0450, 1.4445, .0200), (.760, -.0265, .0465, 1.4425, .0175), (.776, -.0290, .0460, 1.4410, .0140), (.786, -.0295, .0420, 1.4400, .0090)]
    for x, cy, ay, cz, az in D:
        for i in range(32): t = 2 * pi * i / 32; s, c = math.sin(t), math.cos(t); e = 2 / 2.7; y = cy + ay * math.copysign(abs(s)**e, s); R.append(V((x + (.20 * (y + .029) if x > .70 else 0) * min(1, (x - .70) / .05), y, cz + az * math.copysign(abs(c)**e, c) * (1 if c > 0 else 1.08))))
    return R, grid(32, len(D), True, True, True)
def cap(a, b, r0, r1, nu=14):
    a, b = V(a), V(b); L_ = (b - a).length; ts = [-r0 / L_, -r0 / L_ * .7, 0, .33, .66, 1, 1 + r1 / L_ * .7, 1 + r1 / L_]; rr = [r0 * .12, r0 * .71, r0, r0 + (r1 - r0) * .33, r0 + (r1 - r0) * .66, r1, r1 * .71, r1 * .12]; P, F_ = loftaxis(a, b, (0, 0, 1), ts, lambda t, p: float(np.interp(t, ts, rr)), nu); return P, grid(nu, len(ts), True, True, True)
pm = remesh('Palm', [palm(), cap((.690, -.030, 1.436), J['Thumb'][0], .0190, .0165), cap(J['Thumb'][0], J['Thumb'][1], .0160, .0125), cap((.735, .012, 1.436), (.700, .022, 1.438), .0150, .0140)] + [cap(V(J[f][0]) - V((.018, -.006, 0)), V(J[f][0]) + (V(J[f][1]) - V(J[f][0])) * .12, .0125, .0112) for f in ('Index', 'Middle', 'Ring', 'Pinky')], .0021, 5, 2600); reg(pm, 'glove', AR, 'auto:hand_L', True); PM = surf_of(pm)
vdor = lambda p: ((p[0], p[1], 1.6), (0, 0, -1)); vpal = lambda p: ((p[0], p[1], 1.3), (0, 0, 1)); HK = dict(region=AR, w=HA)
RAD = {'Index': (.0112, .0103, .0092, .0080), 'Middle': (.0115, .0106, .0095, .0082), 'Ring': (.0112, .0102, .0091, .0079), 'Pinky': (.0100, .0091, .0081, .0071), 'Thumb': (.0130, .0122, .0110, .0092)}
def finger(f):
    Jt = [V(p) for p in J[f]]; R = RAD[f]; th = f == 'Thumb'; bn = [f'mixamorig:LeftHand{f}{k}' for k in (1, 2, 3)]; up0 = V((-.35, -.55, .75)) if th else V((.35, -.05, 1.)); pts, rr = [], []; tip = Jt[3] + (Jt[3] - Jt[2]).normalized() * .008
    for k in range(3):
        a, b = Jt[k], Jt[k + 1]
        for t in ((-.25, .12, .45, .84) if k == 0 else (0., .14, .5, .84)): pts.append(a.lerp(b, t)); rr.append(R[k] + (R[k + 1] - R[k]) * max(t, 0) + (.0005 if t in (0., .84) else 0))
    d = (Jt[3] - Jt[2]).normalized(); r3 = R[3]
    for dd, s in ((0, 1.), (.005, .90), (.0088, .62), (.0106, .22)): pts.append(Jt[3] + d * dd); rr.append(r3 * s)
    vs = []; nu = 12
    for i, p in enumerate(pts):
        t = (pts[min(i + 1, len(pts) - 1)] - pts[max(i - 1, 0)]).normalized(); u = (up0 - t * up0.dot(t)).normalized(); s = u.cross(t)
        for j in range(nu): a = 2 * pi * j / nu; vs.append(p + (u * math.cos(a) * .94 + s * math.sin(a)) * rr[i] * (1.06 if math.cos(a) < -.5 else 1))
    obj('Fgr' + f, vs, grid(nu, len(pts), True, True, True), 'glove', AR, w='finger_L:' + f, mir=True); fp_, fr2 = [], []
    for i in range(len(pts) - 1):
        for m_ in range(4): fp_.append(pts[i].lerp(pts[i + 1], m_ / 4)); fr2.append(rr[i] + (rr[i + 1] - rr[i]) * m_ / 4)
    fp_.append(pts[-1]); fr2.append(rr[-1]); fv = []
    for i, p in enumerate(fp_):
        t = (fp_[min(i + 3, len(fp_) - 1)] - fp_[max(i - 3, 0)]).normalized(); u = (up0 - t * up0.dot(t)).normalized(); s = u.cross(t); fv += [p + (u * math.cos(2 * pi * j / 40) * .94 + s * math.sin(2 * pi * j / 40)) * (fr2[i] + .0002) for j in range(40)]
    S = Surf(fv, grid(40, len(fp_), True, True, True))
    for k in range(3):
        a, b = Jt[k], Jt[k + 1]; L_ = (b - a).length; vw = vcyl(a, b, up0, R[k]); q = lambda deg, t: (rad(deg) * R[k], t * L_); pk = dict(edge=.0055, res=.007, w=bn[k], mir=True)
        W1 = 82 if k < 2 else 74
        if th and k == 0: P = [q(-W1, .25), q(-40, .05), q(40, .05), q(W1, .25), q(W1, .80), q(36, .98), q(-36, .98), q(-W1, .80)]
        elif k == 0: P = [q(-W1, .30), q(-44, .14), q(44, .14), q(W1, .30), q(W1, .70), q(52, .90), q(26, .80), q(-26, .80), q(-52, .90), q(-W1, .70)]
        elif k == 1: P = [q(-W1, .30), q(-48, .20), q(-24, .30), q(24, .30), q(48, .20), q(W1, .30), q(W1, .72), q(46, .92), q(-46, .92), q(-W1, .72)]
        else: P = [q(-W1, .16), q(-40, .06), q(40, .06), q(W1, .16), q(W1 - 12, .52), q(30, .66), q(-30, .66), q(-W1 + 12, .52)]
        plate(f'Fp{f}{k}', S, vw, P, .0011, 'glove2', AR, bev=.0005, **pk)
        if k == 0 and not th: plate(f'Fk{f}', S, vw, [q(-58, -.10), q(-34, -.24), q(34, -.24), q(58, -.10), q(50, .10), q(28, .22), q(-28, .22), q(-50, .10)],   .0026, 'glove2', AR, bev=.0012, lift=.0002, sink=.004, crown=.001, **pk); plate(f'Fks{f}', S, vw, [q(-13, -.06), q(13, -.06), q(10, .06), q(-10, .06)], .0012, 'cavity', AR, bev=.0003, lift=.0050, hp=True, **pk)
        if k == 1 and not th: plate(f'Fh{f}', S, vw, [q(-30, -.16), q(30, -.16), q(44, .05), q(30, .25), q(-30, .25), q(-44, .05)],   .0020, 'glove2', AR, bev=.0008, crown=.0008, **pk); rivet(f'Fhr{f}', S, vw, q(0, .045), .0017, 'glove2', AR, lift=.0042, hp=True, w=bn[k], mir=True)
        if k < 2: rivet(f'Fr{f}{k}', S, vw, q(58, .55), .0012, 'glove2', AR, lift=.0020, hp=True, w=bn[k], mir=True)
    stitch('FgSt' + f, S, vcyl(Jt[0], Jt[1], up0, R[0]), [(rad(128) * R[0], (Jt[1] - Jt[0]).length * t) for t in (.05, .95)], 'thread', AR, w=bn[0], mir=True, r=.0005); return S
FGS = {f: finger(f) for f in J}
# back of the hand: two stitched leather panels
plate('DorsPad', PM, vdor, rnd([(.690, -.032), (.690, .018), (.742, .012), (.754, -.028), (.742, -.052), (.712, -.042)], .005), .0016, 'glove2', AR, bev=.0008, w='auto:hand_L', mir=True)
for i, y in enumerate((-.024, -.004)): seam(f'DorsSeam{i}', PM, vdor, [(.692, y + .004), (.746, y - .010)], 'glove', AR, .0010, 0, w='auto:hand_L', mir=True)
plate('PalmPad', PM, vpal, rnd([(.752, -.066), (.768, -.030), (.772, .010), (.748, .012), (.742, -.030), (.736, -.060)], .004), .0014, 'glove2', AR, bev=.0008, w=HA, mir=True)
