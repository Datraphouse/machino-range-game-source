# photo tracing helpers (exec after sec_kit + a CAM): photo px -> build px on a known plane / tube. BV_ = PY0 (bore z = 0)
def uv(x, z): return (PX0 - x / MMPX, PY0 - z / MMPX)
def R_(px, py, y=0.0): return uv(*CAM.at_y(px, py, y))
def RP(pts, y=0.0): return [R_(a, b, y) for a, b in pts]
def UX(px, py, y=0.0): return R_(px, py, y)[0]
def Rc(px, py, r, zc=0.0):                                              # hit on the near side of a tube -> (u, angle above horizon, y)
    y = r * .7
    for _ in range(60): z = CAM.at_y(px, py, y)[1] - zc; z = max(-r * .999, min(r * .999, z)); y = y * .5 + .5 * math.sqrt(r * r - z * z)
    x, z = CAM.at_y(px, py, y); return uv(x, 0)[0], math.atan2(z - zc, y), y
def tfit(t, p0, p1, y, s, m, hh, ang=None, r=None):                     # stamped text stretched to the photo's start / end px (p0, p1 = baseline-centre ends), hh = photo cap height px
    if r is None: a, b = R_(*p0, y), R_(*p1, y); yy = y
    else: a, b = (Rc(*p0, r)[0], BV_), (Rc(*p1, r)[0], BV_); yy = r
    H_ = abs(R_(p0[0], p0[1] - hh / 2, y)[1] - R_(p0[0], p0[1] + hh / 2, y)[1]); o = btxt(t, (a[0] + b[0]) / 2, (a[1] + b[1]) / 2, H_ * 1.35, s, yy + .1, m, 0, .95, .01)
    xs = [q.co.x for q in o.data.vertices]; c = (min(xs) + max(xs)) / 2; k = abs(b[0] - a[0]) * MMPX / max(1e-6, max(xs) - min(xs))
    for q in o.data.vertices: q.co.x = c + (q.co.x - c) * k
    o.data.update(); return rotX(o, s * Rc(*p0, r)[1], Z(BV_)) if r else o
