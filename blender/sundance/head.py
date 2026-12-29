# HELMET + HALO + NECK, traced on the turnaround (front / side / back)
HB = 'mixamorig:Head'; H = dict(region='head', w=HB); HY = YS(938)
_w = [(60, 3), (61.5, 13), (64, 21), (68, 26), (74, 30), (82, 33), (91, 35), (99, 35.5), (105, 35), (111, 32.5), (118, 28), (125, 23), (132, 17), (138, 12), (143, 9)]
_f = [(60, 935), (62, 927), (66, 920), (72, 913.5), (80, 906), (88, 901), (97, 897), (106, 896.6), (115, 898), (125, 901), (133, 904), (143, 905.5)]
_b = [(60, 941), (62, 950), (65, 957), (70, 963), (78, 967.5), (88, 969.5), (97, 969), (105, 966), (112, 962), (122, 957), (143, 950)]
_w = [(a, max(1.5, b - 2.4)) for a, b in _w] + [(147, 5)]; _f = [(a, b + 2.4) for a, b in _f] + [(147, 908.5)]; _b = [(a, b - 2.2) for a, b in _b] + [(147, 944)]
ha = sp([Z(a) for a, _ in _w], [b * K for _, b in _w]); hf_ = sp([Z(a) for a, _ in _f], [YS(b) for _, b in _f]); hb_ = sp([Z(a) for a, _ in _b], [YS(b) for _, b in _b])
def headsurf(d, nu=128, nz=80, z0=Z(147), z1=1.8440):
    P = []
    for t in np.linspace(0, 1, nz):
        z = z0 + (z1 - z0) * (1 - (1 - t)**1.8); a = max(float(ha(z)) - d, .002); f, b = float(hf_(z)) + d, float(hb_(z)) - d; c = min(max(HY, f + .012), b - .008)
        for i in range(nu):
            th = 2 * pi * i / nu; s, k = math.sin(th), math.cos(th); e = 2 / (1.62 if k > 0 else 2.15); r = (c - f) if k > 0 else (b - c); P.append(V((a * math.copysign(abs(s)**e, s), c - math.copysign(abs(k)**e, k) * max(r, .002), z)))
    return P, grid(nu, nz, True, True, True)
HS = Surf(*headsurf(0.)); RH = .10
def hv(p): d = V((math.sin(p[0] / RH), -math.cos(p[0] / RH), 0)); return V((0, HY, p[1])) + d * .4, -d
hv.R0 = RH
def _c(q): return (math.atan2(q.x, -(q.y - HY)) * RH, q.z)
def F(dx, py): return _c(HS.ray((dx * K, -1, Z(py)), (0, 1, 0))[0])
def L(px, py): return _c(HS.ray((1, YS(px), Z(py)), (-1, 0, 0))[0])
P_, Fc = headsurf(.008, 48, 26, Z(140)); obj('HelmCore', P_, Fc, 'gap', sharp=60, **H)
# visor: mirror wedge with a brow crease
vis = [(0, 64), (12, 64.2), (14, 69), (16, 78), (16.6, 86), (15.4, 97), (13, 108), (10, 120), (6.8, 130), (4.5, 133.5), (0, 134.5)]; VP = [F(a, b) for a, b in vis]
def brow(u, v): x = abs(u) / K; py = 605 - v / K; b = 93 - 7.5 * min(1, x / 15)**1.3; t = float(ss(b - py, -1.2, 1.6)); return .0045 * t + .0032 * math.exp(-(x / 5.0)**2) * float(ss(py, 93, 104)) - .0016 * float(ss(x, 6, 14)) * (1 - t)
plate('Visor', HS, hv, mirh(VP), .0085, 'mirror', bev=.0030, seg=3, res=.0085, edge=.008, hf=brow, sink=.010, sharp=50, **H)
VS = Surf([v.co.copy() for v in bpy.data.objects['Visor'].data.vertices], [tuple(p.vertices) for p in bpy.data.objects['Visor'].data.polygons])
for a, b in (((13.5, 88), (6.5, 92.5)), ((14.5, 97), (8, 101))): tube3('VisLine', line(VS, vfront, [(a[0] * K, Z(a[1])), (b[0] * K, Z(b[1]))], .0002, .006), .0009, 'silver', 'head', 5, w=HB, mir=True)
plate('Chin', HS, hv, mirh([F(0, 136), F(5, 135.5), F(6, 139), F(4, 142), F(0, 142.4)]), .0030, 'gap', bev=.0012, sink=.008, **H)
# side shells: silver edged copper, forward tooth at the cheek, blade down to the chin
fe = [(17.6, 65), (20.4, 70), (22, 78), (21.4, 88), (20.2, 97.5), (24, 99.5), (18.6, 104.5), (20.0, 111), (16.6, 121), (12.4, 132), (7.8, 143.4)]
be = [(911, 141), (921, 135.5), (932, 128), (941, 119.5), (952, 113), (959, 106), (961, 92), (960, 78), (956, 69), (950, 65.5)]
SP = [F(a, b) for a, b in fe] + [L(a, b) for a, b in be]; plate('SideShell', HS, hv, SP, .0090, 'copper', bev=.0026, seg=2, res=.010, edge=.008, sink=.010, sharp=45, mir=True, **H)
SS_ = Surf([v.co.copy() for v in bpy.data.objects['SideShell'].data.vertices], [tuple(p.vertices) for p in bpy.data.objects['SideShell'].data.polygons])
def hl(P, h=.0092): return [on(HS, hv, (p.x, p.y), h)[0] for p in resample([(a, b, 0) for a, b in P], .006)]
tube3('ShellRim', hl(SP[:11]), .0024, 'silver', 'head', 6, mir=True, w=HB); tube3('ShellRimB', hl(SP[10:15]), .0020, 'silver', 'head', 6, mir=True, w=HB)
cr = [L(*p) for p in ((921, 99), (916.5, 90), (917, 79), (922, 71), (931, 67), (944, 65.5), (949, 68), (943, 77), (936, 88), (929, 96))]; plate('TempleCrescent', HS, hv, cr, .0050, 'copper_lt', bev=.0018, seg=2, lift=.0088, res=.010, edge=.007, mir=True, **H)
plate('TempleGap', HS, hv, [L(*p) for p in ((930.5, 74.5), (941, 69), (937, 79), (932, 85))], .0006, 'cavity', bev=.0003, lift=.0148, edge=.006, mir=True, **H)
gemat('EyeGem', frame(HS, hv, L(926, 82.5), .35, .0140), .0185, .0225, .0085, 'head', 'silver', .0016, mir=True, w=HB)
def sl(nm, P, r=.0017, mat='silver', lf=.0095): return tube3(nm, line(HS, hv, P, lf, .007, 4), r, mat, 'head', 5, mir=True, w=HB)
sl('ShellArc1', [L(916, 118), L(922, 111), L(934, 102), L(951, 90)]); sl('ShellArc2', [L(916, 118), L(918, 124), L(924, 124), L(932, 115), L(933, 108)], .0013); sl('ShellArc3', [L(929, 99), L(938, 91), L(946, 80), L(952, 68)], .0015, 'copper_lt')
# back of the skull: stepped ribs
uA = L(954.5, 88)[0]; uE = 2 * pi * RH
def rib(nm, y0, y1, h, mat, ua): ar = lambda y: [(ua + (uE - 2 * ua) * k / 12, Z(y + 8.5 * abs(k / 6 - 1)**2.2)) for k in range(13)]; pts = ar(y0) + ar(y1)[::-1]; return plate(nm, HS, hv, pts, h, mat, bev=.0030, seg=2, res=.016, edge=.010, sink=.008, sharp=50, **H)
rib('Rib1', 64.5, 71.5, .0115, 'copper_lt', uA); rib('Rib2', 72.5, 85, .0080, 'copper', uA + .004); rib('Rib3', 86, 99, .0050, 'copper', uA + .006); rib('RibCol', 100, 111, .0035, 'gap', uA + .012)
# neck: ribbed black undersuit
P_ = []; nz_ = np.linspace(1.475, 1.690, 26)
for z in nz_:
    a = float(np.interp(z, [1.475, 1.52, 1.60, 1.69], [.092, .078, .061, .062])); cy = float(np.interp(z, [1.475, 1.56, 1.69], [.030, .020, .012]))
    for i in range(40): t = 2 * pi * i / 40; r = .0018 * math.sin(z * 420 + 1.6 * math.cos(t)) ; P_.append(V(((a + r) * math.sin(t), cy - (a * .98 + r) * math.cos(t), z)))
obj('Neck', P_, grid(40, len(nz_)), 'suit2', 'head', w='auto:neck', sharp=70)
# halo: Greek-key blocks on a thin arc behind the crown
hc = V((0, YS(954), Z(91))); hk = dict(region='head', w=HB)
def HM(dx, py, ang): return Matrix.Translation((dx * K, YS(954), Z(py))) @ Matrix.Rotation(-rad(ang), 4, 'Y')
for s in (1, -1):
    n_ = 'R' if s < 0 else 'L'; big = [(6.0 + 4.2, 45, 0, 11, 18), (33.4, 61.6, 45, 11.5, 19.5), (44.5, 87.5, 90, 12, 19)]
    for i, (dx, py, a, w_, h_) in enumerate(big): keyblock(f'HaloB{n_}{i}', HM(s * dx, py, s * a), w_ * K, h_ * K, .025, 'halo', 'head', t=.25, w=HB)
    keyblock(f'HaloF{n_}', HM(s * 17.6, 50.6, s * 18), 6.5 * K, 6.5 * K, .021, 'halo', 'head', t=.2, w=HB)
    R_ = 44.5
    for i, (a, q) in enumerate(((26.5, 8.6), (35.0, 6.4), (55.5, 5.6), (64, 8.4), (73.8, 7.6), (100.5, 8.0))): keyblock(f'HaloS{n_}{i}', HM(s * R_ * math.sin(rad(a)), 91 - R_ * math.cos(rad(a)), s * a), 9.0 * K, q * K, .020 if i % 2 else .017, 'halo', 'head', t=.22, deep=.0032, w=HB)
    fbox(f'HaloBar{n_}', Matrix.Translation((s * 36 * K, YS(954), Z(87.5))), 16 * K, .012, 5 * K, 'halo', 'head', z0=-2.5 * K, bev=.001, w=HB)
    arc = [V((s * (R_ - 1.5) * K * math.sin(rad(a)), YS(954), Z(91) + (R_ - 1.5) * K * math.cos(rad(a)))) for a in np.linspace(14, 106, 22)]; tube3(f'HaloArc{n_}', arc, .0062, 'halo', 'head', 6, w=HB)
