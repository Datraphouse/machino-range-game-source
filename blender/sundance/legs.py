# LEGS: strapped undersuit, dark knee/shin shells, copper greaves, gold insteps, boots. Pants topology and boot last come from the machino2 rig fit
LG = 'legs'; LL, LF, LU = 'mixamorig:LeftLeg', 'mixamorig:LeftFoot', 'mixamorig:LeftUpLeg'; PWt = 'auto:pants'; LWt = 'auto:leg_L'
zc = [.02, .12, .15, .25, .35, .44, .56, .66, .77, .85, .93, 1.0]; lcx = sp(zc, [.156, .155, .153, .149, .145, .142, .135, .120, .108, .102, .098, .096]); lcy = sp(zc, [.012, .012, .012, .020, .024, .018, .008, .003, .001, .001, .003, .005])
Q0, Q1 = V((.0965, .004, 1.0)), V((.156, .012, 0.)); LV = vcyl(Q0, Q1, (0, -1, 0), .07)
def G(deg, z): return (rad(deg) * .07, (1.0 - z) * 1.0018)
def ringz(z, ax, ay, nu, n=2.1, angs=None, d=0.):
    R = []; e = 2 / n; cx_, cy_ = float(lcx(z)), float(lcy(z))
    for t in (angs if angs is not None else [2 * pi * i / nu for i in range(nu)]):
        s, c = math.sin(t), math.cos(t); D = d(t, z) if callable(d) else d; R.append(V((cx_ + (ax + D) * math.copysign(abs(s)**e, s), cy_ - (ay + D) * math.copysign(abs(c)**e, c), z)))
    return R
pax = sp([.64, .69, .77, .85, .93, 1.0], [.0715, .0750, .0800, .0860, .0880, .088]); pay = sp([.64, .69, .77, .85, .93, 1.0], [.0745, .0790, .0870, .0950, .1020, .104])
def fold_(t, z): return .0024 * math.sin(z * 150 + 2.4 * math.sin(t + .6)) * math.exp(-((z - .675) / .03)**2) + .0030 * math.sin(z * 85 + 2.2 * math.cos(t - .5) + 1) * math.exp(-((z - .845) / .045)**2) * (.5 + .5 * math.cos(t * 1.0)) + .0014 * math.sin(z * 60 + 3 * t)
# one pants shell with proper crotch topology: hip rings split into two leg rings through a 7-vertex crotch strip
NH = 64; ha_ = sp([.885, .93, .98, 1.03, 1.07], [.188, .184, .176, .163, .150]); hfr = sp([.885, .93, .98, 1.03, 1.07], [-.096, -.099, -.102, -.102, -.100]); hbk = sp([.885, .93, .98, 1.03, 1.07], [.106, .114, .116, .108, .098])
vs, fs = [], []; zs = [1.068, 1.04, 1.01, .98, .955, .93, .908, .888]
for z in zs:
    a, f_, b = float(ha_(z)), float(hfr(z)), float(hbk(z)); c = (f_ + b) / 2; h = (b - f_) / 2; e = 2 / 2.35
    for i in range(NH):
        t = 2 * pi * i / NH; s, k = math.sin(t), math.cos(t); g = 0 if z > .99 else (.99 - z) / .10; y = c - h * math.copysign(abs(k)**e, k); y += (.016 * g * math.exp(-(s / .16)**2)) * (1 if k > 0 else -1.15); vs.append(V((a * math.copysign(abs(s)**e, s), y, z + (0 if z > .95 else -.004 * abs(s)))))
fs += grid(NH, len(zs)); b0 = (len(zs) - 1) * NH; fc, bc = vs[b0], vs[b0 + NH // 2]; cs = []
for k in range(1, 8): t = k / 8; cs.append(V((0, bc.y + (fc.y - bc.y) * t, .888 - .026 * math.sin(pi * t))));
cb = len(vs); vs += cs
for sd_ in (1, -1):
    prev = [b0 + (i if sd_ > 0 else (NH - i) % NH) for i in range(NH // 2 + 1)] + [cb + k for k in range(7)]; base = [vs[i] for i in prev]; N_ = len(prev); angs = [rad(-45 + 270 * i / 32) for i in range(33)] + [rad(225 + 90 * k / 8) for k in range(1, 8)]
    for z in [.868, .846, .822, .797, .770, .742, .715, .700, .688, .676, .664, .652]:
        R = ringz(z, float(pax(z)), float(pay(z)), 0, 2.15, angs, fold_); w = float(ss(.888 - z, 0, .075)); o = len(vs)
        for i, q in enumerate(R): p = base[i]; pp = V((p.x * sd_, p.y, z - (.888 - p.z) * (1 - w))); v_ = pp.lerp(q, w); v_.x = max(v_.x, .0045 + .02 * (1 - math.cos(min(1, w) * pi)) * .5 * (0 if i < 33 else 1) * .4); vs.append(V((v_.x * sd_, v_.y, v_.z)))
        cur = [o + i for i in range(N_)]
        for i in range(N_): j = (i + 1) % N_; q_ = (prev[i], prev[j], cur[j], cur[i]); fs.append(q_ if sd_ > 0 else q_[::-1])
        prev = cur
pt = obj('Pants', vs, fs, 'suit', LG, w=PWt, sharp=60); PS = surf_of(pt)
Lzs = np.linspace(.645, 1.0, 60); P, Fc = [], grid(64, 60)
for z in Lzs: P += ringz(z, float(pax(z)), float(pay(z)), 64, 2.15, None, fold_)
LS = Surf(P, Fc)     # single leg for limb-space tracing
def Ld(q): d = V(q) - Q0; ax = (Q1 - Q0).normalized(); t = d.dot(ax); r = d - ax * t; return (math.atan2(r.x, -r.y) * .07, t)
kp = dict(region=LG, w=PWt, mir=True)
def pstrap(nm, P, wd=.030, lf=.0010): return strap(nm, LS, LV, [G(*p) for p in P], wd, .0032, 'suit2', LG, smooth=5, bev=.0013, lift=lf, edge=.012, w=PWt, mir=True)
for i in range(3): pstrap(f'ThighIn{i}', [(-78, .835 - .052 * i - (.05 if i else 0)), (-30, .800 - .052 * i - (.05 if i else 0)), (30, .765 - .045 * i - (.05 if i else 0))], .026, .0006 + .0006 * i)
for i in range(3): pstrap(f'ThighOut{i}', [(112, .735 - .030 * i), (70, .712 - .026 * i), (28, .672 - .012 * i)], .024, .0010 + .0006 * i)
pstrap('ThighHip', [(-20, .93), (20, .885), (70, .860), (120, .87)], .034)
for i, z in enumerate((.800, .745)): band(f'ThighBand{i}', LS, LV, lambda a, z=z: 1.0 - z - .010 * math.cos(a - .6), flatprof(.036, .0068, .0016), 'greyband', LG, n=44, sharp=30, **{k: v for k, v in kp.items() if k != 'region'})
# lower leg undersuit
kax = sp([.12, .18, .24, .30, .36, .44, .52, .60, .67], [.041, .041, .043, .048, .054, .058, .056, .060, .066]); kay = sp([.12, .18, .24, .30, .36, .44, .52, .60, .67], [.050, .050, .052, .057, .062, .064, .060, .064, .069])
P = []; kz = list(np.linspace(.15, .672, 34)); fk_ = lambda t, z: .0018 * math.sin(z * 210 + 2 * math.sin(t)) * math.exp(-((z - .56) / .05)**2)
for z in kz: P += ringz(z, float(kax(z)), float(kay(z)), 40, 2.1, None, fk_)
obj('LowerSuit', P, grid(40, len(kz)), 'suit', LG, w=LWt, mir=True, sharp=60)
P = []; kzs = np.linspace(.13, .70, 80)
for z in kzs: P += ringz(z, float(kax(z)) + .004, float(kay(z)) + .004, 72, 2.15)
KN = Surf(P, grid(72, 80)); lk = dict(w=LL, mir=True)
for i, z in enumerate((.235, .30, .37, .44)): strap(f'CalfStrap{i}', KN, LV, [G(d, z + .012 * math.sin(rad(d))) for d in (-60, -110, -160, -210, -250)], .034, .0042, 'suit2', LG, smooth=4, bev=.0016, edge=.014, lift=-.002, **lk)
# dark front shell: peaked over the knee, runs down inside the greave
KD = Surf([V((q.x, q.y - .018 * math.exp(-((q.z - .575) / .07)**2) * max(0., (float(lcy(q.z)) - q.y) / .07), q.z)) for q in KN.v], KN.f)
plate('ShinDark', KD, LV, [G(d, z) for d, z in ((-6, .640), (-40, .622), (-74, .588), (-80, .54), (-72, .47), (-64, .36), (-52, .24), (-40, .158), (20, .158), (30, .30), (46, .47), (70, .580), (48, .628), (18, .662))], .0100, 'darkplate', LG, bev=.0040, seg=2, edge=.012, res=.018, crown=.003, sharp=45, **lk)
strap('ShinDarkSeam', KD, LV, [G(-72, .462), G(-30, .470), G(20, .470), G(46, .476)], .0050, .0150, 'darkplate', LG, smooth=4, bev=.0016, **lk); tube3('ShinDarkRim', line(KD, LV, [G(-74, .590), G(-40, .624), G(-6, .642), G(18, .664), G(48, .630), G(70, .582)], .0096, .010, 4), .0026, 'bronze', LG, 6, **lk)
# copper greave on the outer front
GR = Surf([V((q.x, q.y, q.z)) + (q - V((float(lcx(q.z)), float(lcy(q.z)), q.z))).normalized() * (.011 + .009 * math.exp(-((q.z - .52) / .07)**2)) for q in KN.v], KN.f)
gp = [(104, .640), (76, .618), (46, .588), (26, .552), (15, .505), (13, .455), (22, .405), (32, .33), (28, .25), (12, .188), (4, .158), (60, .148), (104, .160), (98, .25), (102, .35), (120, .43), (134, .488), (128, .54), (114, .595)]
GP_ = [G(*p) for p in gp]; gcr = lambda u, v: .0045 * math.exp(-((u - rad(66) * .07) / .028)**2)
plate('Greave', GR, LV, GP_, .0075, 'copper', LG, bev=.0030, seg=2, edge=.009, res=.012, hf=gcr, sink=.006, sharp=45, **lk); GVS = surf_of(bpy.data.objects['Greave'])
rimg = lambda P, h=.0072: [on(GR, LV, (p.x, p.y), h)[0] for p in resample([(a, b, 0) for a, b in P], .010)]
tube3('GreaveRimF', rimg(GP_[:11]), .0030, 'silver', LG, 6, **lk); tube3('GreaveRimB', rimg(GP_[12:] + GP_[:1]), .0026, 'copper_lt', LG, 6, **lk)
def gl(nm, P, r=.0020, mat='silver'): return tube3(nm, line(GR, LV, [G(*p) for p in P], .0088, .009, 5), r, mat, LG, 5, **lk)
gl('GrvJoint', [(20, .408), (66, .398), (117, .408)], .0016, 'cavity'); gl('GrvC1', [(126, .478), (96, .462), (66, .440), (54, .412)], .0024); gl('GrvL1', [(56, .395), (54, .32), (40, .245), (14, .180)], .0026); gl('GrvL2', [(74, .39), (72, .31), (58, .235), (28, .168)], .0024); gl('GrvL3', [(36, .39), (38, .33), (28, .27), (14, .222)], .0020); gl('GrvPeak', [(100, .622), (72, .598), (48, .565), (34, .525)], .0018)
for i, (d, z, rx, ry) in enumerate(((90, .528, .0165, .0205), (54, .482, .0150, .0185))): gemat(f'GrvGem{i}', frame(GR, LV, G(d, z), .15, .0090), rx, ry, .0095, LG, 'silver', .0022, **lk)
gl('GrvAnk1', [(6, .176), (54, .172), (108, .190)], .0042); gl('GrvAnk2', [(5, .160), (54, .153), (106, .168)], .0032, 'copper_lt')
# ---------------------------------------------------------------- boots
sec_ = [(.0880, .010, .030, .062), (.0820, .0250, .022, .088), (.066, .0335, .018, .108), (.035, .0375, .017, .124), (.000, .0385, .017, .126), (-.035, .0410, .016, .108), (-.070, .0450, .014, .084), (-.105, .0465, .013, .066), (-.135, .0420, .013, .054), (-.158, .0320, .014, .046), (-.174, .0190, .017, .039), (-.181, .0070, .021, .033)]; sec_ = [(y, w * 1.13, a, b) for y, w, a, b in sec_]; fx = lambda y: .156 + .004 * float(ss(-y, .02, .14))
def footloft():
    P = []
    for y, w, z0, z1 in sec_:
        for i in range(28):
            t = 2 * pi * i / 28; s, c = math.sin(t), math.cos(t); n = 2.3 if c > 0 else 4; e = 2 / n; m = z0 + (z1 - z0) * .36; P.append(V((fx(y) + w * math.copysign(abs(s)**(2 / 2.4), s), y, m + ((z1 - m) if c > 0 else (m - z0)) * math.copysign(abs(c)**e, c))))
    return P, grid(28, len(sec_), True, True, True)
def shaft():
    P = []; zz = [.060, .085, .110, .135, .160, .185, .215, .25, .28]; f1 = lambda t, z: .0022 * math.sin(z * 260 + 2 * math.sin(t)) * math.exp(-((z - .135) / .03)**2)
    for z in zz: P += ringz(z, float(np.interp(z, [.06, .11, .16, .28], [.036, .0400, .0440, .0500])), float(np.interp(z, [.06, .11, .16, .28], [.050, .0530, .0540, .0560])), 32, 2.15, None, f1)
    return P, grid(32, len(zz), True, True, True)
bt = remesh('Boot', [footloft(), shaft()], .0034, 7, 3000); reg(bt, 'boot', LG, 'auto:foot_L', True); BTS = surf_of(bt); bo = dict(w='auto:foot_L', mir=True); VI = lambda p: ((-.2, p[0], p[1]), (1, 0, 0))
ol = [(fx(y) + w * 1.0 + .0006, y) for y, w, _, _ in sec_]; OL = ol + [(2 * fx(y) - x, y) for (x, y) in ol[::-1]]; OL = [(x, y) for x, y in OL]
def slab(nm, P, z0, z1, mat, ins=.0015, zf=None, **k):
    P = ccw(P); zf = zf or (lambda y, z: z); n = len(P); I = inset(P, ins); vs = [V((p.x, p.y, zf(p.y, z0))) for p in I] + [V((p.x, p.y, zf(p.y, z0 + ins))) for p in P] + [V((p.x, p.y, zf(p.y, z1))) for p in P]; return obj(nm, vs, [(a * n + i, a * n + (i + 1) % n, (a + 1) * n + (i + 1) % n, (a + 1) * n + i) for a in range(2) for i in range(n)] + [tuple(range(n))[::-1], tuple(range(2 * n, 3 * n))], mat, LG, w='auto:foot_L', mir=True, **k)
arch = lambda y, z: z + .016 * float(ss(y, -.055, .005)) + .004 * float(ss(-y, .13, .18))
slab('SoleWelt', [(x + (.0012 if x > fx(y) else -.0012), y) for x, y in OL], .0040, .0120, 'sole', zf=arch); slab('SoleFore', OL, .0, .0050, 'sole', zf=arch)
hl = [(fx(y) + w, y) for y, w in ((.087, .0136), (.081, .0288), (.066, .0379), (.045, .0407), (.026, .0396))]; slab('Heel', hl + [(2 * fx(y) - x, y) for x, y in hl[::-1]], .0, .0240, 'sole')
slab('Heel', hl + [(2 * fx(y) - x, y) for x, y in hl[::-1]], .0, .0240, 'sole')
for i in range(13):      # sole lugs
    y = .070 - .0195 * i; w = float(np.interp(-y, [-s[0] for s in sec_], [s[1] for s in sec_]))
    for s in (-1, 1): fbox(f'Lug{i}{s}', Matrix.Translation((fx(y) + s * (w - .003), y, .0045 if y > .03 else (.011 + .010 * float(ss(y, -.055, .005))))), .010, .0095, .010, 'sole', LG, z0=-.004, bev=.0012, w='auto:foot_L', mir=True, hp=False)
band('AnkStrap', GS_ if False else KN, LV, lambda a: 1.0 - .205, [(-.022, -.004), (-.022, .0055), (-.019, .0072), (.019, .0072), (.022, .0055), (.022, -.004)], 'suit2', LG, n=40, **lk)
M = frame(KN, LV, G(122, .205), 0, .0070); ringrect('AnkBk', M, .024, .046, .0026, 'bronze', LG, 6, **lk)
seam('BootSeam', BTS, vleft, [(-.050, .088), (-.030, .062), (-.036, .036)], 'boot', LG, .0018, 4, **bo); seam('BootSeamB', BTS, vleft, [(.080, .090), (.050, .090), (.026, .066), (.022, .034)], 'boot', LG, .0018, 4, **bo)
# gold instep: flat centre facet with sloped sides, square silver tip at the toes
def ins(y, z, wf, wsd, drop, dy=0.): c = fx(y) + .003; return [V((c - wsd, y + dy, z - drop)), V((c - wf, y, z)), V((c + wf, y, z)), V((c + wsd, y + dy, z - drop)), V((c + wsd - .004, y + dy + .003, z - drop - .006)), V((c - wsd + .004, y + dy + .003, z - drop - .006))]
IS_ = [ins(-.052, .182, .016, .040, .012, .030), ins(-.066, .152, .020, .046, .026, .034), ins(-.086, .124, .022, .046, .032, .026), ins(-.112, .101, .024, .042, .028, .012), ins(-.142, .084, .025, .036, .019, .004), ins(-.170, .0735, .025, .031, .010, 0), ins(-.184, .070, .0245, .029, .007, 0)]
faceloft('Instep', IS_, 'amber', bev=.0022, seg=2, region=LG, w=LF, mir=True); ik = dict(w=LF, mir=True)
for s in (0, 3): tube3(f'InsRim{s}', [q[s] for q in IS_], .0028, 'silver', LG, 6, **ik)
for s in (1, 2): tube3(f'InsLn{s}', [q[s] + V((0, 0, .0004)) for q in IS_], .0014, 'silver', LG, 5, **ik)
tube3('InsTip', [IS_[-1][k] for k in (0, 1, 2, 3)], .0036, 'silver', LG, 6, **ik)
