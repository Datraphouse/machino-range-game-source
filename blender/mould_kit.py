# mould_kit.py: soft moulded bodies traced from a 3/4 photo (exec after photo_kit + cast_kit; needs M['edg'], M['gy2'], M['blk']). From Sharpshooter, 2026-12-21.
# cq = chamfered cast, cR = two-step rounded cast (inset 1.9 ch, split thin outlines), pock = sunk panel, ln = line on a flank, scr = hex screw, taper_z = lean faces inwards.
def U(x): return PX0 - x / MMPX
def Vz(z): return PY0 - z / MMPX
def mm(P_): return [uv(a, b) for a, b in P_]
def zat(px, py, y=0): return CAM.at_y(px, py, y)[1]
def xat(px, py, y=0): return CAM.at_y(px, py, y)[0]
def RX(P_, yp): return [R_(p[0], p[1], -yp if len(p) > 2 else yp) for p in P_]          # a point (x, y, 1) lies on the FAR edge (front faces seen in a 3/4 photo)
def cq(P_, yp, hw, ch, m, r=4.0, y=0.0): return cast(RX(P_, yp - 1.14 * min(ch, hw * .8)), hw, ch, m, r=r, y=y)
def cR(P_, yp, hw, ch, m, r=4.0):                                          # cast with a two-step rounded edge (the soft moulded bodies of the photo)
    ol = RX(P_, yp - 1.6 * ch); pf = [(1.9, 0), (1.2, .18), (.55, .55), (.18, 1.2), (0, 1.9)]; pr = [(a * ch, -hw + b * ch) for a, b in pf]; pr += [(a, -b) for a, b in pr[::-1]]
    L = [[(X(q[0]), yy, Z(q[1])) for q in ro(inset(ol, i_ / MMPX), max(1.0, r - i_ * .2), 3)] for i_, yy in pr]; n = len(L[0]); V = [q for l in L for q in l]
    F = [(j * n + i, j * n + (i + 1) % n, (j + 1) * n + (i + 1) % n, (j + 1) * n + i) for j in range(len(L) - 1) for i in range(n)] + [tuple(range(n))[::-1], tuple(range((len(L) - 1) * n, len(L) * n))]
    me = bpy.data.meshes.new('cR'); me.from_pydata(V, [], F); o = bpy.data.objects.new('cR', me); bpy.context.collection.objects.link(o)
    b = bmesh.new(); b.from_mesh(me); bmesh.ops.recalc_face_normals(b, faces=b.faces); b.to_mesh(me); b.free(); return mat(o, m)
def ln(P_, s, y, m, r=.4): return strk([V3(u, v, s * (y + .05)) for u, v in dens(P_, 1)], r, m)
def rim(P_, s, y, r=.22): return ln(cl(P_), s, y, M['edg'], r)
def pock(o, P_, y, d, s, m=None):                                         # sunk panel with a dark or coloured floor and a worn rim
    q = RP(P_, y); sidecut(o, q, y - d, s); return [rim(q, s, y)] + ([plt(q, s, y - d - .1, m, .25)] if m else [])
def scr(px, py, y, s, r=2.6): q = R_(px, py, y); return [yc(q[0], q[1], r, s, y - 1, y + .5, M['gy2'], 18), yc(q[0], q[1], r * .45, s, y, y + .65, M['blk'], 6)]

def ring_teeth(xc, w, r, n, zc, m, e):
    q = [xtube('gr', [(U(xc + w / 2), 0), (U(xc + w / 2), r - 2.4), (U(xc - w / 2), r - 2.4), (U(xc - w / 2), 0)], 0, Vz(zc), m, 44)]
    for k in range(n): o = gbox('t', -w / 2, w / 2, -.95, .95, r - 3, r); o.data.transform(Matrix.Translation((xc, 0, zc)) @ Matrix.Rotation(2 * math.pi * k / n, 4, 'X')); q.append(mat(bevel(o, .3, 1), e))
    return q
def _st(a, b, v): return max(0.0, min(1.0, (v - a) / (b - a)))
def taper_z(o, fn):                                                        # y scaled by fn(x mm, z mm): every detail on the skin moves with it
    X0_, Z0_ = X(PX0), Z(BV_)
    for v in o.data.vertices: v.co.y *= fn(v.co.x - X0_, v.co.z - Z0_)
    o.data.update()
