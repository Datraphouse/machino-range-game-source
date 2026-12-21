# cast_kit.py: soft-edged castings built from offset loops (exec after sec_kit + photo_kit). Blender's bevel clamps to the shortest edge, so wide chamfers on
# finely traced outlines silently vanish; these never clamp.
def ro(pts, d=4.0, n=3):                                                  # fillet every corner of an outline (px radius d), n + 1 points per corner
    o = []; N = len(pts)
    for i in range(N):
        a, b, c = pts[i - 1], pts[i], pts[(i + 1) % N]; la, lc = math.hypot(a[0] - b[0], a[1] - b[1]), math.hypot(c[0] - b[0], c[1] - b[1])
        q = min(d, la * .42, lc * .42); la, lc = max(la, 1e-6), max(lc, 1e-6)
        p, s = (b[0] + (a[0] - b[0]) * q / la, b[1] + (a[1] - b[1]) * q / la), (b[0] + (c[0] - b[0]) * q / lc, b[1] + (c[1] - b[1]) * q / lc)
        for k in range(n + 1): e = k / n; o.append(tuple((1 - e) ** 2 * p[j] + 2 * e * (1 - e) * b[j] + e * e * s[j] for j in (0, 1)))
    return o
def inset(pts, d):                                                        # mitred inset by d px (positive = inwards)
    N = len(pts); A = sum(pts[i][0] * pts[(i + 1) % N][1] - pts[(i + 1) % N][0] * pts[i][1] for i in range(N)); sg = 1 if A > 0 else -1; o = []
    for i in range(N):
        a, b, c = pts[i - 1], pts[i], pts[(i + 1) % N]; u, w = (b[0] - a[0], b[1] - a[1]), (c[0] - b[0], c[1] - b[1]); lu, lw = math.hypot(*u) or 1, math.hypot(*w) or 1
        n1, n2 = (-u[1] / lu * sg, u[0] / lu * sg), (-w[1] / lw * sg, w[0] / lw * sg); k = 1 + n1[0] * n2[0] + n1[1] * n2[1]; k = max(k, .35); o.append((b[0] + (n1[0] + n2[0]) / k * d, b[1] + (n1[1] + n2[1]) / k * d))
    return o
def cast(ol, hw, ch, m, w=None, r=4.0, y=0.0):                            # body = outline x width with a wide 45 chamfer whose own edges are eased
    N = len(ol); pf = [(1.14, 0), (.8, .12), (.12, .8), (0, 1.14)]; ch = min(ch, hw * .8); pr = [(a * ch, -hw + b * ch) for a, b in pf]; pr += [(a, -b) for a, b in pr[::-1]]
    L = [[(X(p[0]), y + yy, Z(p[1])) for p in ro(inset(ol, i_ / MMPX), max(1.0, r - i_ * .25), 3)] for i_, yy in pr]; n = len(L[0]); V = [q for l in L for q in l]
    F = [(j * n + i, j * n + (i + 1) % n, (j + 1) * n + (i + 1) % n, (j + 1) * n + i) for j in range(len(L) - 1) for i in range(n)] + [tuple(range(n))[::-1], tuple(range((len(L) - 1) * n, len(L) * n))]
    me = bpy.data.meshes.new('cast'); me.from_pydata(V, [], F); o = bpy.data.objects.new('cast', me); bpy.context.collection.objects.link(o)
    import bmesh; b = bmesh.new(); b.from_mesh(me); bmesh.ops.recalc_face_normals(b, faces=b.faces); b.to_mesh(me); b.free(); return mat(o, m)
