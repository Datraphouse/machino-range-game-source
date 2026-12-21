# Legendary "showcase" detail kit - brings legendary builds up to the 1974 series level (MILITARY / SIDEARM.09 / BIG DADY /
# PORTABLE ANTI-MATTER / KNOCK 'EM DEAD / RAMPAGER). exec() it after leg_common.py inside build_<id>.py.
#
# What the showcase guns have that the first legendaries lacked (measured from build_rifle.py / build_gun.py):
#   1. heavy wear: edge 1.5-2.0, scratch ~1.0, dirt 0.6-0.9, patch 0.8+, pits + gouges on bare steel
#   2. real slotted screws (screw()) and pin rows every ~16 mm, not plain discs
#   3. knurl / ribbing (ribbed()) on every grip surface, charging handle, dial
#   4. through-cut vents, slots and lightening holes, cut rails (teeth every 10 mm)
#   5. panel seams engraved into the shell (kgroove), proud plates with rims (kplate rim=)
#   6. multi-line stamped markings (model / serial / caliber), small warning tabs, LEDs
#   7. separate small parts: selector lever, mag catch, ejection port cover, sling loops, bolt handle
#   8. 30-45k triangles per gun (spent on the above, not on round bevels)
# Every kit call takes image-px coordinates like the rest of the legendary pipeline.

def wornH(name, base, base2=None, metal=0.0, rough=0.5, wear='#a09f98', wear_rough=0.3, edge=1.6, patch=0.8, scratch=0.95,
          dirt=0.65, rust=0.0, pits=0.0, gouge=0.0, seed=0, **kw):
    """showcase-weight wear (defaults match MILITARY's olive / gunmetal)"""
    return worn(name, base, base2 or base, metal=metal, rough=rough, wear=wear, wear_rough=wear_rough, edge=edge, patch=patch,
                scratch=scratch, dirt=dirt, rust=rust, pits=pits, gouge=gouge, seed=seed, **kw)

def dscrew(c_px, sgn, ysurf, r, m, h=1.4):
    """slotted screw head standing h mm proud of |y| = ysurf"""
    return screw('scr', P(*c_px), r, *yy(sgn, ysurf - 0.3, ysurf + h), m)

def dscrews(pts_px, sgn, ysurf, r, m, h=1.4):
    return [dscrew(c, sgn, ysurf, r, m, h) for c in pts_px]

def drivets(x0, x1, step, py, sgn, ysurf, r, m, h=1.0):
    """pin / rivet row every `step` px along py"""
    out = []; x = x0
    while x <= x1:
        out.append(mat(cyl('rv', P(x, py), r, *yy(sgn, ysurf - 0.3, ysurf + h), 'Y', 10), m)); x += step
    return out

def dknurl(x0, x1, py0, py1, sgn, ysurf, n, m, vertical=True, t=1.2, rib=0.7):
    """ribbed pad: base plate t thick on |y|=ysurf with n ribs (vertical=True -> ribs run up/down)"""
    a, b = P(x1, py1), P(x0, py0)
    return ribbed('kn', min(a[0], b[0]), max(a[0], b[0]), min(a[1], b[1]), max(a[1], b[1]), *yy(sgn, ysurf - 0.3, ysurf + t), n, m,
                  vertical=vertical, rib=rib if sgn > 0 else -rib) if sgn > 0 else _knurl_neg(a, b, ysurf, t, n, m, vertical, rib)

def _knurl_neg(a, b, ysurf, t, n, m, vertical, rib):
    xa, xb = min(a[0], b[0]), max(a[0], b[0]); za, zb = min(a[1], b[1]), max(a[1], b[1])
    parts = [bevel(box('kn', xa, xb, -ysurf - t, -ysurf + 0.3, za, zb), 0.3, 1)]
    for i in range(n):
        if vertical:
            cx = xa + (i + 0.5) * (xb - xa) / n; w = (xb - xa) / n * 0.28
            parts.append(box('knr', cx - w, cx + w, -ysurf - t - rib, -ysurf - t + 0.05, za + 0.5, zb - 0.5))
        else:
            cz = za + (i + 0.5) * (zb - za) / n; w = (zb - za) / n * 0.28
            parts.append(box('knr', xa + 0.5, xb - 0.5, -ysurf - t - rib, -ysurf - t + 0.05, cz - w, cz + w))
    for p in parts: mat(p, m)
    return join('kn', parts)

def dvents(ob, x0, step, n, py0, py1, w_px, hw=200.0):
    """cut n through-slots (full width) starting at x0 every step px, slot width w_px, from py0 to py1"""
    cs = [_flat_prism('c', PP([(x0 + k * step, py0), (x0 + k * step + w_px, py0), (x0 + k * step + w_px, py1), (x0 + k * step, py1)]), 'Y', -hw, hw)
          for k in range(n)]
    return cut(ob, *cs)

def dside_slots(ob, sgn, ysurf, rects_px, depth=2.0, r=3.0):
    """blind rounded slots sunk into one side"""
    for (x0, y0, x1, y1) in rects_px:
        pocket(ob, rrect(x0, y0, x1, y1, r), ysurf, depth=depth, sides=(sgn,), ch=0.4)
    return ob

def dseams(ob, lines_px, sgn, ysurf, w=1.0, d=0.8):
    for ln in lines_px: kgroove(ob, ln, sgn, ysurf, w=w, d=d)
    return ob

def dstamp(lines, cx_px, py, sgn, ysurf, width, m, gap_mm=None):
    """multi-line stamped marking; width in mm of the longest line"""
    out = []; L = max(len(s) for s in lines); h = width / max(L, 1) * 1.5; gap = gap_mm or h * 1.15
    for i, s in enumerate(lines):
        out.append(mat(textw(s, width * len(s) / L, cx_px, Z(py) - i * gap, sgn, lambda x, z: ysurf + 0.05), m))
    return out

def drail(x0, x1, py_top, hw, m, pitch_px=None, h=4.0):
    """picatinny-style rail strip on top with cut teeth"""
    a, b = P(x0, py_top), P(x1, py_top); xa, xb = min(a[0], b[0]), max(a[0], b[0]); z = a[1]
    r = box('rail', xa, xb, -hw, hw, z - 0.5, z + h)
    pitch = pitch_px * MMPX if pitch_px else 10.0
    cs = []; x = xa + pitch * 0.6
    while x < xb - pitch * 0.4:
        cs.append(box('c', x, x + pitch * 0.4, -hw - 1, hw + 1, z + h * 0.45, z + h + 1)); x += pitch
    if cs: cut(r, *cs)
    return mat(bevel(r, 0.3, 1), m)

def dloop(c_px, sgn, ysurf, r, m):
    """sling loop: small ring standing off the side"""
    c = P(*c_px); pts = [Vector((c[0] + r * cos(t * pi / 6), sgn * (ysurf + 3.5), c[1] + r * sin(t * pi / 6))) for t in range(13)]
    post = mat(cyl('lpost', (c[0], c[1] + r), 2.2, *yy(sgn, ysurf - 0.5, ysurf + 4.2), 'Y', 10), m)   # boss the ring passes through
    return join('loop', [mat(tube_path('loop', pts, 1.0, m, 6), m), post])

def dlever(pts_px, sgn, ysurf, m, t=1.5):
    """selector / catch lever plate with a pivot screw"""
    return [mat(bevel(cprism('lev', cp(pts_px, 1.0), t / 2, 0.4, sgn * (ysurf + t / 2)), 0.2, 1), m),
            dscrew(pts_px[0], sgn, ysurf + t, 1.6, m, 0.8)]

def dled(c_px, sgn, ysurf, r, m):
    return mat(cyl('led', P(*c_px), r, *yy(sgn, ysurf - 0.3, ysurf + 0.8), 'Y', 10), m)

def tri_report(O, floor=28000):
    tot = sum(sum(len(p.vertices) - 2 for p in o.data.polygons) for o in O.values())
    log('DETAIL_TRIS', tot, 'OK' if tot >= floor else 'BELOW SHOWCASE FLOOR %d' % floor)
    return tot

def sband(name, cpts, hw, ch, ytop, ybot):
    """Proud mid band: same outline as a part, clipped to image rows ytop..ybot (px). Lay over a thinner core to step the section."""
    b = cprism(name, cpts, hw, ch)
    za, zb = Z(ytop), Z(ybot)
    cut(b, gbox(name + '_t', -3000, 3000, -200, 200, za, za + 3000), gbox(name + '_b', -3000, 3000, -200, 200, zb - 3000, zb))
    return b
