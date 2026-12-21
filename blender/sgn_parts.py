# SUNGUN parts (exec'd by build_sgn.py). Ref is tilted ~4 deg in perspective: raw ref px everywhere, P()/V3() shear it level.
# Steel wedge top rail; brass prow + cornice; engraved upper + lower jaws (scrolls, astrolabe, orbit arcs, fan tracery); dark inner rails with
# notches; crystal plasma beam; perforated octagon barrel over a hot core; frame ring round a caged sun; side heat-sink rods; spine with hex
# grille; twin brushed blades with gold inlay + icosahedron seals; lit triangular guard brace; round guard; carbon grip; hooded reflex sight.
# Moving: Trigger, SpinCore (bronze cage, turns about the bore), RecoilBolt (rear rods). SunCore = textured self-lit sun.
exec(open(os.path.join(_d, 'spd_parts.py'), encoding='utf8').read().split('\ndef build_muzzle')[0].replace("'BV = 272'", "'BV = 289'"))
KS = 0.073
def lv(u, v): return v - (955 - u) * KS                            # raw ref px -> levelled px
_P0 = P
def Z(v): return _P0(0, v)[1]                                      # levelled px only (the stock Z would pick up the shear)
def P(u, v): return _P0(u, lv(u, v))
def V3(u, v, y): return Vector((X(u), y, Z(lv(u, v))))
def P3(u, v): return Vector((X(u), 0.0, Z(lv(u, v))))
SU, SV, SR = 1052, 292, 29.5                                       # sun centre (levelled) and radius (mm)
HB = 26.0                                                          # frame half-width
TX = []                                                            # lettering: placed exactly, skips the snap pass that buried it
GP2 = []                                                           # hot highlights -> Glow2 (second glow colour)

def node_tint(m, kind, **k):                                       # multiply a procedural pattern into a material's base colour
    nt = m.node_tree; b = next(n for n in nt.nodes if n.type == 'BSDF_PRINCIPLED'); g = nt.nodes.new('ShaderNodeNewGeometry'); mp = nt.nodes.new('ShaderNodeMapping')
    if kind == 'twill': mp.inputs['Rotation'].default_value = (0, math.radians(45), 0); mp.inputs['Scale'].default_value = (1, 0.0001, 1); t = nt.nodes.new('ShaderNodeTexChecker'); t.inputs['Scale'].default_value = 480; t.inputs['Color1'].default_value = (k['a'],) * 3 + (1,); t.inputs['Color2'].default_value = (k['b'],) * 3 + (1,); out = t.outputs[0]
    nt.links.new(g.outputs['Position'], mp.inputs['Vector']); nt.links.new(mp.outputs['Vector'], t.inputs['Vector'])
    i = b.inputs['Base Color']
    if i.is_linked:
        v = nt.nodes.new('ShaderNodeVectorMath'); v.operation = 'MULTIPLY'; nt.links.new(i.links[0].from_socket, v.inputs[0]); nt.links.new(out, v.inputs[1]); nt.links.new(v.outputs[0], i)
def sun_mat():                                                     # boiling solar surface: noise -> deep orange / gold / white-hot
    m = simple('sgn_sun', '#ff9a20', rough=0.9); nt = m.node_tree; b = next(n for n in nt.nodes if n.type == 'BSDF_PRINCIPLED')
    g = nt.nodes.new('ShaderNodeNewGeometry'); z = nt.nodes.new('ShaderNodeTexNoise'); z.inputs['Scale'].default_value = 78; z.inputs['Detail'].default_value = 7; z.inputs['Distortion'].default_value = 1.3
    r = nt.nodes.new('ShaderNodeValToRGB'); e = r.color_ramp.elements; e[0].position = 0.33; e[0].color = (0.42, 0.055, 0.004, 1); e[1].position = 0.66; e[1].color = (1.0, 0.86, 0.46, 1)
    for pos, c in ((0.44, (0.92, 0.23, 0.012, 1)), (0.53, (1.0, 0.50, 0.06, 1))): x = e.new(pos); x.color = c
    nt.links.new(g.outputs['Position'], z.inputs['Vector']); nt.links.new(z.outputs[0], r.inputs[0]); nt.links.new(r.outputs[0], b.inputs['Base Color']); nt.links.new(r.outputs[0], b.inputs['Emission Color']); b.inputs['Emission Strength'].default_value = 1.4
    return m

def inpoly(p, Q):
    x, y = p; c = False
    for i in range(len(Q)):
        (x1, y1), (x2, y2) = Q[i - 1], Q[i]
        if (y1 > y) != (y2 > y) and x < (x2 - x1) * (y - y1) / (y2 - y1) + x1: c = not c
    return c
def clipl(pts, Q, y, m, r):                                        # engraved stroke kept only where it lies on the panel
    out, cur = [], []
    for p in pts:
        if inpoly(p, Q): cur.append(p)
        else:
            if len(cur) > 2: out.append(line(cur, y, m, r * 0.7))
            cur = []
    if len(cur) > 2: out.append(line(cur, y, m, r * 0.7))
    return out
def arc(cu, cv, r, a0=0, a1=360, n=40): return [(cu + r * math.cos(math.radians(a0 + (a1 - a0) * i / n)), cv + r * math.sin(math.radians(a0 + (a1 - a0) * i / n))) for i in range(n + 1)]
def flip(P_, v0): return [(u, 2 * lv(u, v0) - v + 2 * (955 - u) * KS) for u, v in P_]       # mirror raw points about a levelled line through v0

UPN = [(172, 241), (420, 226), (700, 212), (830, 205), (962, 200), (925, 222), (858, 258), (826, 268), (540, 287), (236, 302)]
LPN = [(232, 393), (420, 378), (700, 350), (826, 340), (880, 346), (962, 360), (962, 376), (820, 393), (560, 414), (200, 446)]
def astro(p, Q, y, up):                                            # shared jaw engraving, drawn on the upper jaw or mirrored on the lower
    G = M['gld']; B = lambda v: v if up else v
    cu, cv = 712, 306
    for r, w in ((112, 0.7), (106, 0.4), (91, 0.4), (78, 0.35), (58, 0.5), (50, 0.35)): p += clipl(arc(cu, cv, r, 0, 360, 110), Q, y, G, w)
    for a in range(0, 360, 6): p += clipl([(cu + r * math.cos(math.radians(a)), cv + r * math.sin(math.radians(a))) for r in (93, 97, 101, 105)], Q, y, G, 0.28)
    for a in range(10, 360, 40): p += clipl([(cu + r * math.cos(math.radians(a)), cv + r * math.sin(math.radians(a))) for r in range(34, 92, 4)], Q, y, G, 0.35)
    for du, r, a0, a1 in ((560, 150, 0, 360), (500, 120, 0, 360), (430, 170, 0, 360), (620, 210, 0, 360)): p += clipl(arc(du, cv + (92 if up else -92), r, a0, a1, 120), Q, y, G, 0.38)
    random.seed(7 if up else 8); u = 300
    while u < 590:                                                 # star chart: joined dots
        v = (250 if up else 388) + random.uniform(-22, 22) + (0.055 * (500 - u)); a = (u, v); b = (u + random.uniform(26, 46), v + random.uniform(-16, 16))
        if inpoly(a, Q) and inpoly(b, Q): p.append(line([a, b], y, G, 0.22)); p += [PL(circ(c[0], c[1], 2.2, 8), math.copysign(1, y), abs(y), G, 0.5, 0.2) for c in (a, b)]
        u += 34
def scroll_corner(p, Q, y, up):                                    # prow scrollwork + three seals on a rail
    G = M['gld']; s = 1 if y > 0 else -1; m_ = (lambda L: L) if up else (lambda L: [(u + 6, 678 - v - (u - 286) * 0.14) for u, v in L])
    for P_, w in (([(192, 247), (212, 262), (226, 284), (240, 296)], 0.5), ([(196, 244), (232, 252), (250, 270), (246, 288), (232, 286), (230, 274), (238, 270)], 0.5), ([(240, 296), (282, 282), (330, 262), (372, 240), (412, 230)], 0.6),
                  ([(246, 292), (290, 270), (340, 252), (380, 236)], 0.35), ([(214, 246), (246, 244), (270, 256), (268, 270), (256, 270)], 0.4), ([(262, 280), (286, 262), (292, 248), (280, 240)], 0.35), ([(300, 268), (318, 256), (340, 254)], 0.4), ([(200, 250), (222, 258), (238, 272), (242, 284)], 0.4), ([(208, 246), (228, 250), (240, 262)], 0.35), ([(250, 288), (268, 272), (276, 260), (270, 252)], 0.35), ([(290, 278), (306, 264), (312, 250), (304, 242)], 0.35), ([(330, 266), (350, 256), (358, 244), (350, 238)], 0.35), ([(356, 252), (376, 246), (396, 246)], 0.35), ([(424, 238), (470, 232), (560, 226), (690, 217)], 0.45), ([(424, 231), (560, 220), (690, 213)], 0.3)):
        p += clipl(cr2(m_(P_), 6), Q, y, G, w)
    for u, v, r in ((256, 248, 8), (286, 248, 11), (328, 245, 10), (414, 242, 11)):
        (cu, cv), = m_([(u, v)])
        if inpoly((cu, cv), Q): p += [loopl(circ(cu, cv, r, 20), y, G, 0.5), loopl(circ(cu, cv, r * 0.68, 16), y, G, 0.3), PL(circ(cu, cv, r * 0.28, 10), s, abs(y), G, 0.6, 0.2)]
def fan(p, Q, y, up):                                              # rear fan tracery: nested petals + volutes
    G = M['gld']; cv = 206 if up else 378
    for k in range(5):
        cu = 838 + k * 28
        for r in (20, 15, 9): p += clipl(arc(cu, cv - (k * 2 if up else 0), r, 0, 360, 22), Q, y, G, 0.35)
        p += clipl(curl(cu + 12, cv + (26 if up else -22), 11, 2.2, 1 if k % 2 else -1), Q, y, G, 0.35)

def build_upper():                                                 # rail, cornice, prow and engraved upper jaw
    p = [slab('Upper', [(150, 226), (960, 196), (1000, 196), (962, 226), (905, 242), (858, 262), (540, 290), (190, 314)], 18.5, 5.0, M['gun2'], 3)]
    p.append(slab('rail', [(112, 205), (230, 197), (1286, 130), (1268, 168), (232, 209), (112, 213)], 14.0, 1.0, M['stl'], 3))
    p.append(slab('cor', [(66, 211), (232, 205), (1268, 162), (1256, 178), (1010, 190), (960, 194), (700, 206), (660, 212), (170, 228), (106, 226)], 21.5, 1.0, M['gld'], 2))
    p.append(slab('cor2', [(100, 213), (1262, 166), (1260, 170), (110, 219)], 22.6, 0.6, M['gld'], 0.5))
    p.append(slab('prow', [(96, 219), (172, 224), (236, 306), (186, 317), (166, 312)], 21.5, 2.0, M['gld'], 5))
    p.append(slab('prl', [(228, 191), (330, 188), (470, 183), (470, 191), (228, 199)], 6.0, 1.2, M['gld'], 1)); p.append(slab('pr2', [(246, 186), (306, 185), (306, 192), (246, 193)], 8.0, 1.0, M['gld'], 1))
    for s in (1, -1):
        y = s * 19.6; p.append(PL(UPN, s, 18.5, M['lac2'], 1.1, 0.4)); p.append(loopl(inset(UPN, 2.4), y, M['gld'], 0.8)); p.append(loopl(inset(UPN, 6.0), y, M['gld'], 0.3))
        astro(p, inset(UPN, 7), y, True); scroll_corner(p, inset(UPN, 5), y, True); fan(p, inset(UPN, 6), y, True)
        p.append(line([(130, 222), (182, 296)], s * 21.5, M['brd'], 0.6)); p.append(line([(700, 206), (722, 199), (860, 193), (884, 200)], s * 21.5, M['brd'], 0.7))
    return J('Upper', snap2(p))

def build_fore():                                                  # lower jaw, spine, blades
    p = [slab('Fore', [(176, 396), (540, 366), (830, 342), (964, 358), (964, 386), (820, 398), (170, 452)], 18.5, 5.0, M['gun2'], 3)]
    p.append(slab('prow', [(190, 386), (236, 390), (200, 450), (154, 458), (150, 434)], 21.5, 2.0, M['gld'], 5)); p.append(slab('lip', [(160, 448), (560, 414), (820, 392), (964, 375), (964, 381), (820, 399), (560, 421), (160, 457)], 20.5, 1.2, M['gld'], 1))
    p.append(slab('spine', [(138, 420), (176, 396), (960, 372), (962, 410), (900, 430), (500, 470), (104, 500)], 14.0, 2.5, M['drk'], 2))
    for u0, u1 in ((238, 276), (296, 356), (368, 422), (440, 470), (660, 700), (712, 760)): v = 462 - (u0 - 238) * 0.083; p.append(slab('wn', [(u0, v - 20), (u1, v - 23), (u1, v + 2), (u0, v + 5)], 15.0, 0.8, M['gun2'], 1))
    for s in (1, -1):
        y = s * 19.6; p.append(PL(LPN, s, 18.5, M['lac2'], 1.1, 0.4)); p.append(loopl(inset(LPN, 2.4), y, M['gld'], 0.8)); p.append(loopl(inset(LPN, 6.0), y, M['gld'], 0.3))
        astro(p, inset(LPN, 7), y, False); scroll_corner(p, inset(LPN, 5), y, False); fan(p, inset(LPN, 6), y, False)
        p.append(PL([(480, 428), (628, 415), (628, 426), (480, 440)], s, 14.0, M['gun2'], 1.2, 0.4))                 # hex grille
        for i in range(24): p += [PL(circ(485 + i * 6, 431.5 - i * 0.52 + j * 5, 2.0, 6), s, 15.1, M['drk'], 0.5, 0.1) for j in range(2)]
        for i in range(11): GP.append(rune(800 + i * 12, 404 - i * 1.0, s * 14.0, 60 + i, 4)) if False else p.append(join('rn', [line([(800 + i * 12, 400 - i), (800 + i * 12, 408 - i)], s * 14.0, M['gld'], 0.35), line([(800 + i * 12, 400 - i + (i % 3) * 3), (805 + i * 12, 403 - i)], s * 14.0, M['gld'], 0.35)]))
        # blade: upper flat + lower ground bevel
        bl = slab('blade', [(42, 590), (118, 484), (500, 450), (962, 406), (962, 416), (900, 442), (790, 498)], 4.2, 1.6, M['stl'], 1, s * 18.2); p.append(bl)
        p.append(PL([(112, 494), (500, 459), (900, 420), (952, 414), (892, 440), (846, 452), (500, 486), (96, 518)], s, 22.0, M['stl'], 0.8, 0.5)); y = s * 22.8
        p.append(line([(286, 501), (555, 474)], y, M['gld'], 0.6)); p.append(line([(590, 468), (800, 447)], y, M['gld'], 0.6)); p.append(line([(70, 566), (780, 488), (880, 440)], s * 22.4, M['drk'], 0.45))
        for cu, cv, r in ((263, 505, 19), (573, 470, 18)):           # icosahedron seals
            p.append(PL(circ(cu, cv, r, 6), s, 22.2, M['gun2'], 1.0, 0.3)); H = [(cu + r * 0.95 * math.cos(math.pi / 6 + k * math.pi / 3), cv + r * 0.95 * math.sin(math.pi / 6 + k * math.pi / 3)) for k in range(6)]; T = [(cu + r * 0.52 * math.cos(-math.pi / 2 + k * 2.0944), cv + r * 0.52 * math.sin(-math.pi / 2 + k * 2.0944)) for k in range(3)]; yy = s * 23.4
            p.append(loopl(H, yy, M['gld'], 0.5)); p.append(loopl(T, yy, M['gld'], 0.4))
            for t in T:
                for h in sorted(H, key=lambda h: math.hypot(h[0] - t[0], h[1] - t[1]))[:3]: p.append(line([t, h], yy, M['gld'], 0.32))
        TX.append(text_plate('DAWN VERDICT', 852, lv(852, 431), 17, s, 23.95, M['drk'], 0.35))
    o = J('Fore', snap2(p) + TX); TX.clear(); return o

def build_muzzle():                                                # inner rails, beam, perforated octagon barrel
    J1 = [(165, 306), (560, 284), (560, 300), (541, 299), (495, 323), (472, 324), (447, 302), (438, 303), (420, 327), (399, 329), (393, 314), (387, 314), (382, 330), (358, 332), (338, 311), (326, 311), (301, 336), (277, 338), (272, 327), (265, 327), (260, 340), (236, 341), (214, 320), (168, 317)]
    J2 = [(172, 372), (200, 372), (236, 350), (262, 350), (266, 364), (272, 364), (277, 349), (301, 347), (327, 368), (340, 368), (358, 342), (382, 341), (387, 356), (393, 356), (399, 340), (420, 338), (440, 358), (452, 357), (472, 336), (495, 335), (541, 352), (560, 352), (560, 372), (190, 392), (172, 382)]
    p = [slab('Muzzle', J1, 11.5, 1.2, M['gun2'], 0.8)]
    J2 = [(u, v - 5) for u, v in J2]; p = p[:1] + [slab('j2', J2, 11.5, 1.2, M['gun2'], 0.8)]; p.append(slab('core', [(556, 268), (962, 236), (962, 372), (556, 372)], 7.5, 1.5, M['drk'], 1))
    BZ = Z(BV); f6 = lambda n, pr, m, sg=6: mat(plathe(n, [(X(u), r) for u, r in pr], sg, BZ), m)
    GP.append(f6('beam', [(196, 0), (204, 0.8), (262, 1.5), (302, 2.2), (328, 8.6), (340, 8.6), (358, 2.6), (382, 2.2), (420, 2.4), (441, 8.8), (452, 8.8), (471, 2.6), (505, 3.2), (545, 8.6), (560, 8.6), (560, 0)], M['vg']))
    GP2.append(f6('bcore', [(190, 0), (200, 1.0), (262, 1.8), (306, 2.6), (331, 6.4), (337, 6.4), (354, 3.0), (382, 2.5), (424, 2.8), (444, 6.6), (449, 6.6), (467, 3.0), (505, 3.6), (540, 5.0), (540, 0)], M['tp'], 8)) if False else None
    GP.append(slab('fire', [(232, 338), (556, 292), (556, 356), (300, 366), (232, 350)], 1.2, 0.4, M['vg'], 2))
    for u, r in ((333, 9.0), (446, 9.2)):                            # white-hot facet edges on each crystal
        for k in range(6): a = k * math.pi / 3; GP2.append(mat(tube_path('ce', [Vector((X(u - 30), 2.4 * math.cos(a), BZ + 2.4 * math.sin(a))), Vector((X(u), r * math.cos(a), BZ + r * math.sin(a))), Vector((X(u + 24), 2.8 * math.cos(a), BZ + 2.8 * math.sin(a)))], 0.45, M['tp'], 4), M['tp']))
    for k in range(3): a = k * 2.0944 + 0.5; GP2.append(mat(tube_path('cl', [Vector((X(200 + 345 * i / 12), (2.2 + 0.8 * (i % 2)) * math.cos(a + i * 0.5), BZ + (2.2 + 0.8 * (i % 2)) * math.sin(a + i * 0.5))) for i in range(13)], 0.5, M['tp'], 4), M['tp']))
    # perforated octagon: every face a staggered grid of round holes over a glowing core
    R0 = 12.4; ap = math.pi / 8; n_u = 30; U0, U1 = 566, 954; bm = bmesh.new()
    for f in range(8):
        a0 = f * math.pi / 4 - ap; A = Vector((0, R0 * math.cos(a0), R0 * math.sin(a0))); Bv = Vector((0, R0 * math.cos(a0 + 2 * ap), R0 * math.sin(a0 + 2 * ap))); rows = 2
        for j in range(rows):
            for i in range(n_u):
                q = lambda s, t: Vector((X(U0 + (U1 - U0) * (i + s) / n_u), 0, BZ)) + A + (Bv - A) * ((j + t) / rows); o = [(0, 0), (.5, 0), (1, 0), (1, .5), (1, 1), (.5, 1), (0, 1), (0, .5)]; c = 0.5 + (0.12 if j else -0.12); hl = []
                for k in range(8): an = -3 * math.pi / 4 + k * math.pi / 4; hl.append((c + 0.33 * math.cos(an), 0.5 + 0.36 * math.sin(an)))
                vo = [bm.verts.new(q(*x)) for x in o]; vh = [bm.verts.new(q(*x)) for x in hl]
                for k in range(8): bm.faces.new((vo[k], vo[(k + 1) % 8], vh[(k + 1) % 8], vh[k]))
    bmesh.ops.remove_doubles(bm, verts=bm.verts, dist=0.01); bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    if sum(f.normal.dot(f.calc_center_median() - Vector((f.calc_center_median().x, 0, BZ))) for f in bm.faces) < 0: bmesh.ops.reverse_faces(bm, faces=bm.faces)
    p.append(mat(mk('perf', bm), M['cop']))
    GP.append(f6('hot', [(556, 0), (556, 10.2), (960, 10.2), (960, 0)], M['vg'], 16))
    for i in range(6): a = i * math.pi / 3; GP2.append(mat(tube_path('hl', [Vector((X(570 + 40 * k), 9.9 * math.cos(a), BZ + 9.9 * math.sin(a))) for k in range(10)], 0.9, M['tp'], 4), M['tp']))
    oc = lambda n, pr, m: p.append(mat(bevel(plathe(n, [(X(u), r) for u, r in pr], 8, BZ), 0.3, 1), m)); p[-1].data.transform(Matrix.Identity(4))
    for nm, pr in (('mc', [(545, 10.2), (545, 11.4), (556, 13.4), (569, 13.4), (569, 10.2), (545, 10.2)]), ('rc', [(950, 11.0), (950, 13.6), (972, 14.4), (984, 14.4), (984, 11.0), (950, 11.0)])):
        o = plathe(nm, [(X(u), r) for u, r in pr], 8, BZ); o.data.transform(Matrix.Translation((0, 0, BZ)) @ Matrix.Rotation(ap, 4, 'X') @ Matrix.Translation((0, 0, -BZ))); p.append(mat(bevel(o, 0.3, 1), M['cop']))
    p[-3].data.update()
    # fire pouring out round the barrel root
    for Q in ([(842, 262), (905, 240), (962, 222), (962, 264), (900, 272)], [(866, 342), (900, 334), (962, 324), (962, 352), (900, 346)]): GP.append(slab('fl', Q, 12.8, 2.4, M['vg'], 2))
    for s in (1, -1):
        for L_ in ([(850, 262), (888, 252), (920, 240), (958, 228)], [(870, 266), (910, 254), (958, 246)], [(880, 341), (920, 338), (958, 344)]): GP2.append(line(cr2(L_, 4), s * 13.2, M['tp'], 0.8))
        p.append(slab('tr', [(905, 238), (962, 214), (990, 216), (986, 250), (966, 262), (958, 236)], 2.0, 0.8, M['brd'], 2, s * 14.6)); p.append(slab('tr2', [(905, 348), (960, 336), (985, 340), (985, 372), (964, 360)], 2.0, 0.8, M['brd'], 2, s * 14.6))
    return J('Muzzle', p)

HOLE = [(SU + 88 * math.copysign(abs(math.cos(t)) ** 0.86, math.cos(t)), SV + 87 * math.copysign(abs(math.sin(t)) ** 0.86, math.sin(t))) for t in [2 * math.pi * k / 40 for k in range(40)]]
HOLE = [(u, v + (955 - u) * KS) for u, v in HOLE]                  # (levelled shape, back to raw)
def grow(Q, d): return inset(Q, -d)
def build_body():
    f = cprism('Receiver', cp([(962, 194), (1250, 180), (1232, 262), (1238, 350), (1196, 354), (1080, 398), (962, 404)], 5), HB, 5.0)
    bm = bmesh.new(); H3 = [P(*q) for q in HOLE]; A = [bm.verts.new((x, -60, z)) for x, z in H3]; B = [bm.verts.new((x, 60, z)) for x, z in H3]; n = len(H3)   # plain cutter: the stock one collapses on 40 short edges
    for k in range(n): bm.faces.new((A[k], A[(k + 1) % n], B[(k + 1) % n], B[k]))
    bm.faces.new(A[::-1]); bm.faces.new(B); bmesh.ops.recalc_face_normals(bm, faces=bm.faces); c = mk('hc', bm); n0 = len(f.data.polygons); cut(f, c); print('RECV', n0, len(f.data.polygons)); p = [mat(f, M['gun2'])]
    p.append(slab('tang', [(962, 400), (1080, 394), (1112, 380), (1196, 348), (1258, 346), (1264, 372), (1204, 388), (1164, 398), (1150, 420), (1118, 410), (1050, 406), (964, 412)], 16.0, 3.0, M['gun2'], 3))
    for s in (1, -1):
        y = s * HB; o = slab('rim', grow(HOLE, 13), 2.4, 1.1, M['gld'], 0.5, s * (HB + 0.8)); through(o, HOLE, ch=0.3, hw=60); p.append(o)
        p.append(loopl(grow(HOLE, 7), s * (HB + 3.2), M['brd'], 0.5))
        p.append(PL([(1140, 186), (1246, 182), (1243, 208), (1150, 214)], s, HB, M['gun2'], 0.9, 0.4)); TX.append(text_plate('DAWN VERDICT', 1194, lv(1194, 198), 14.5, s, HB + 1.85, M['gld'], 0.35))
        for u0, u1 in ((1170, 1210), (1218, 1236)):
            p.append(PL([(u0, 220), (u1, 217), (u1, 246), (u0 + 2, 249)], s, HB, M['drk'], 0.8, 0.2))
            for k in range(int((u1 - u0) / 5)): p.append(line([(u0 + 3 + k * 5, 222), (u0 + 3 + k * 5, 246)], s * (HB + 0.8), M['stl'], 0.32))
            for k in range(5): p.append(line([(u0 + 2, 224 + k * 5), (u1 - 1, 222 + k * 5)], s * (HB + 0.9), M['stl'], 0.28))
        for r, w in ((20, 0.5), (14, 0.3), (6, 0.4)): p.append(line(arc(1172, 329, r, 0, 360, 24), y, M['gld'], w))            # compass seal + glyphs
        for a in range(0, 180, 45): c, sn = 23 * math.cos(math.radians(a)), 23 * math.sin(math.radians(a)); p.append(line([(1172 - c, 329 - sn), (1172 + c, 329 + sn)], y, M['gld'], 0.28))
        p.append(line(arc(1220, 326, 10, 40, 330, 14), y, M['gld'], 0.4)); p.append(line([(1194, 322), (1198, 314), (1202, 324)], y, M['gld'], 0.35)); p.append(line([(1206, 316), (1214, 314)], y, M['gld'], 0.35)); p.append(line([(1200, 332), (1206, 330), (1202, 338), (1208, 338)], y, M['gld'], 0.35))
        p.append(line([(1112, 384), (1140, 362), (1196, 352)], y, M['stl'], 0.4)); p.append(line([(970, 396), (1080, 390), (1110, 378)], y, M['brd'], 0.5))
        GP.append(slab('ug', [(975, 190), (1110, 184), (1110, 190), (975, 196)], 1.0, 0.3, M['vg'], 0.5, s * (HB + 0.3)))
    o = J('Receiver', snap2(p) + TX); TX.clear(); return o

def sp(a, t, r): return Vector((X(SU) + r * math.cos(t), r * math.sin(t) * math.cos(a), Z(SV) + r * math.sin(t) * math.sin(a)))
def build_cage():                                                  # bronze gimbal: 8 flat meridian straps + 3 hoops + poles
    p = []; bm = bmesh.new(); r0, r1 = SR - 0.6, SR + 1.0
    def strap(F, n, w, closed):
        R = []
        for i in range(n if closed else n + 1):
            c, side = F(i / n); d = (c - Vector((X(SU), 0, Z(SV)))).normalized(); R.append([bm.verts.new(c + side * sg * w + d * (r - SR)) for sg, r in ((-1, r0), (1, r0), (1, r1), (-1, r1))])
        for i in range(len(R) if closed else len(R) - 1):
            A, B = R[i], R[(i + 1) % len(R)]
            for k in range(4): bm.faces.new((A[k], A[(k + 1) % 4], B[(k + 1) % 4], B[k]))
        if not closed: bm.faces.new(R[0]); bm.faces.new(R[-1][::-1])
    for k in range(8): a = k * math.pi / 4; strap(lambda t, a=a: (sp(a, 0.2 + (math.pi - 0.4) * t, SR), Vector((0, -math.sin(a), math.cos(a)))), 20, 1.5 if k % 2 == 0 else 1.15, False)
    for th in (0.95, 1.57, 2.2): strap(lambda t, th=th: (sp(2 * math.pi * t, th, SR), Vector((-math.sin(th), math.cos(th) * math.cos(2 * math.pi * t), math.cos(th) * math.sin(2 * math.pi * t)))), 32, 1.25, True)
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces); p.append(mat(mk('SpinCore', bm), M['gld']))
    for sg in (1, -1): p.append(mat(bevel(plathe('po', [(X(SU) + sg * (SR - 3), 0), (X(SU) + sg * (SR - 3), 7.4), (X(SU) + sg * (SR + 0.6), 6.4), (X(SU) + sg * (SR + 1.4), 0)], 20, Z(SV)), 0.2, 1), M['gld']))
    for k in range(8):                                             # bosses + glyph ticks where straps cross
        a = k * math.pi / 4; c = sp(a, 1.57, SR + 1.0); o = blob('bs', 0, 0, 0, 2.4, 2.4, 2.4, M['gld'], 8); o.data.transform(Matrix.Translation(c - Vector((X(0), 0, Z(0))))); p.append(o)
    return J('SpinCore', p)

def build_bolt():                                                  # rear heat-sink rods either side of the frame
    p = []
    for s in (1, -1):
        V_ = lv(1200, 271); c = lambda n, pr, m: p.append(mat(bevel(plathe(n, [(X(u), r) for u, r in pr], 24, Z(V_), s * 23.0), 0.3, 1), m))
        c('RecoilBolt', [(1146, 0), (1146, 6.2), (1151, 7.6), (1200, 7.6), (1204, 6.8), (1208, 7.6), (1256, 7.6), (1262, 6.2), (1262, 0)], M['gun2']); c('rr', [(1205, 7.0), (1205, 7.9), (1207, 7.9), (1207, 7.0), (1205, 7.0)], M['stl'])
        c('rc', [(1258, 0), (1258, 4.4), (1264, 4.0), (1264, 0)], M['drk']); p.append(PL([(1170, 270), (1190, 269), (1190, 283), (1170, 284)], s, 29.6, M['gld'], 1.0, 0.3)); p.append(PL([(1173, 273), (1187, 272), (1187, 280), (1173, 281)], s, 30.4, M['drk'], 0.6, 0.2))
    return J('RecoilBolt', p)

def build_frame():                                                 # lit triangular brace + guard
    br = slab('Frame', [(818, 480), (900, 440), (962, 406), (1014, 402), (1046, 510)], 10.5, 2.0, M['gun2'], 4); T = [(852, 468), (904, 440), (966, 420), (1004, 490)]; through(br, T, ch=0.6, hw=30); p = [br]
    p.append(slab('lat', [(850, 470), (940, 422), (946, 428), (866, 472)], 7.5, 1.0, M['gld'], 1)); p.append(slab('la2', [(934, 424), (946, 422), (980, 488), (966, 488)], 7.5, 1.0, M['gld'], 1)); p.append(slab('la3', [(878, 456), (884, 452), (960, 482), (956, 488)], 7.5, 1.0, M['gld'], 1)); p.append(slab('la4', [(918, 478), (946, 440), (952, 446), (928, 484)], 7.5, 1.0, M['gld'], 1))
    GP.append(slab('gt', [(856, 468), (906, 442), (966, 422), (1000, 488)], 3.0, 0.6, M['vg'], 1))
    for s in (1, -1):
        p.append(loopl(grow(T, 4), s * 10.5, M['gld'], 0.8)); p.append(line([(968, 412), (1010, 492)], s * 10.5, M['gld'], 0.5)); GP2.append(line([(900, 446), (936, 470), (960, 430)], s * 3.2, M['tp'], 0.7)); GP2.append(line([(940, 476), (962, 474), (952, 446)], s * 3.2, M['tp'], 0.7))
        for k in range(6): a, b = 984 + k * 5.6, 420 + k * 12; p.append(line([(a, b), (a + 12, b - 4), (a + 8, b + 5)], s * 10.5, M['gld'], 0.35))
        for k in range(5): a, b = 862 + k * 22, 473 + k * 3.2; p += clipl(arc(a, b, 7, 180, 360, 10), [(840, 460), (1010, 440), (1020, 500), (840, 490)], s * 10.5, M['gld'], 0.3)
    g = slab('tg', [(1000, 400), (1160, 392), (1168, 412), (1156, 444), (1132, 472), (1112, 496), (1084, 508), (1040, 510), (1010, 440)], 7.0, 2.2, M['gun2'], 7); H_ = [(1026, 412), (1112, 402), (1126, 412), (1126, 444), (1112, 474), (1090, 490), (1050, 494)]; through(g, cr2(H_ + [H_[0]], 4)[:-1], ch=0.4, hw=30); p.append(g)
    for s in (1, -1): p += dscrews([(1146, 453)], s, 6.6, 3.0, M['stl'], 1.0)
    return J('Frame', snap2(p))

def build_grip():
    p = [gloft('Grip', [((a[0], lv(*a)), (b[0], lv(*b)), w) for a, b, w in [((1120, 400), (1262, 352), 14.5), ((1136, 424), (1272, 376), 15.5), ((1152, 462), (1288, 418), 16.0), ((1168, 508), (1308, 470), 16.5), ((1184, 556), (1328, 524), 17.0), ((1195, 604), (1346, 584), 17.5), ((1198, 644), (1352, 628), 18.0)]], M['crb'], 24)]
    p.append(slab('cap', [(1195, 640), (1353, 622), (1353, 640), (1300, 654), (1218, 658), (1197, 652)], 18.5, 3.0, M['stl'], 4))
    for s in (1, -1):
        p.append(line(cr2([(1196, 400), (1216, 450), (1238, 520), (1256, 580), (1268, 612), (1250, 626), (1206, 640)], 6), s * 17.0, M['drk'], 0.7)); p.append(line(cr2([(1196, 400), (1214, 384), (1262, 372)], 5), s * 16.0, M['drk'], 0.7))
    return J('Grip', snap2(p))

def build_optic():                                                 # hooded reflex on a clamp base, sun seals on the cheeks, battery block behind
    zc = lambda u, v: Z(lv(u, v)); p = [slab('Optic', [(970, 132), (1010, 126), (1084, 124), (1104, 113), (1160, 110), (1171, 120), (1171, 154), (1022, 164), (1004, 152), (970, 150)], 12.0, 2.0, M['gun2'], 2)]
    h = slab('hood', [(970, 136), (967, 112), (973, 70), (983, 59), (1046, 58), (1058, 68), (1070, 100), (1082, 128), (1030, 138)], 14.5, 3.6, M['gun2'], 4)
    cut(h, mat(gbox('wn', X(1120), X(930), -10.6, 10.6, zc(1005, 126), zc(1005, 68)), M['drk'])); p.append(h)
    for s in (1, -1):
        y = s * 14.5; p.append(line(arc(1053, 100, 7, 0, 360, 18), y, M['gld'], 0.5))
        for k in range(8): a = k * math.pi / 4; p.append(line([(1053 + 8.5 * math.cos(a), 100 + 8.5 * math.sin(a)), (1053 + (15 if k % 2 == 0 else 12) * math.cos(a), 100 + (15 if k % 2 == 0 else 12) * math.sin(a))], y, M['gld'], 0.4))
        p.append(PL([(1030, 144), (1112, 138), (1112, 155), (1032, 161)], s, 12.0, M['gun2'], 1.2, 0.5)); p += dscrews([(1042, 150), (1096, 147)], s, 13.0, 2.4, M['stl'], 0.9)
        p.append(PL([(1122, 124), (1134, 123), (1134, 143), (1122, 144)], s, 12.0, M['drk'], 0.8, 0.2)); p += [line([(1124, 128 + k * 5), (1132, 127.5 + k * 5)], s * 12.8, M['stl'], 0.5) for k in range(3)]
    p.append(slab('bt', [(1082, 122), (1108, 111), (1158, 109), (1158, 114), (1084, 128)], 8.0, 1.2, M['drk'], 1))
    return J('Optic', snap2(p))

def build_all():
    materials(); brushed(M['stl'], 0.5); node_tint(M['crb'], 'twill', a=0.45, b=1.5); M['sun'] = sun_mat(); O = {}
    for n, f in (('Receiver', build_body), ('Upper', build_upper), ('Fore', build_fore), ('Muzzle', build_muzzle), ('Frame', build_frame), ('Grip', build_grip), ('SpinCore', build_cage), ('RecoilBolt', build_bolt), ('Optic', build_optic)): O[n] = f()
    bm = bmesh.new(); bmesh.ops.create_uvsphere(bm, u_segments=40, v_segments=24, radius=SR - 0.9)
    for v in bm.verts: v.co += Vector((X(SU), 0, Z(SV)))
    O['SunCore'] = mat(mk('SunCore', bm), M['sun'])
    for f in O['SunCore'].data.polygons: f.use_smooth = True
    O['Trigger'] = slab('Trigger', [(1082, 400), (1112, 398), (1110, 424), (1106, 448), (1092, 468), (1080, 472), (1074, 468), (1086, 448), (1086, 424)], 3.8, 1.2, M['gun2'], 3)
    G1 = [g for g in GP if g]; conform_glow(O)
    O['OpticLens'] = mat(gbox('OpticLens', X(986), X(984), -10.9, 10.9, Z(lv(1005, 127)), Z(lv(1005, 67))), M['lens'])
    O['GlowVents'] = join('GlowVents', [g for g in GP if g]); O['Glow2Fx'] = join('Glow2Fx', [g for g in GP2 if g]); tri_report(O)
    return finish(O, 'Rifle', {n: 'Receiver' for n in O if n != 'Receiver'}, {'Trigger': P3(1096, 402), 'RecoilBolt': P3(1204, 271), 'SpinCore': Vector((X(SU), 0, Z(SV))), 'SunCore': Vector((X(SU), 0, Z(SV)))})
