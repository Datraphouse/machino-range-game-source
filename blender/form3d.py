# 3D form helpers (exec'd after gun2_common.py). Purpose: stop side-traced parts reading as slabs.
# Lessons from the D2 all-angle study (blender/dna/views8.py, renders/dna/views8):
#  - flat side-facing area is only 32-48 % of the surface; 20-35 % is chamfers / angled planes.
#  - tops are crowned with big 40-50 deg chamfers; bottoms get small ones; part ends are chamfered too.
#  - every part has its own width (the body is a stack of different widths), sides carry 2.5-4 mm recesses and proud plates.
import bmesh as _bm

def chamf(ob, top=8.0, bot=3.0, ends=1.5, thr=0.4):
    """Chamfer the outline edges of a Y-extruded part: big crown on top-facing edges, small on bottom, little on ends."""
    for which, off in (('top', top), ('bot', bot), ('end', ends)):
        if off <= 0: continue
        bm = _bm.new(); bm.from_mesh(ob.data); bm.normal_update()
        ys = [v.co.y for v in bm.verts]
        off = min(off, (max(ys) - min(ys)) * 0.42)
        es = []
        for e in bm.edges:
            if len(e.link_faces) != 2: continue
            caps = [f for f in e.link_faces if abs(f.normal.y) > 0.97]
            sides = [f for f in e.link_faces if abs(f.normal.y) < 0.3]
            if len(caps) != 1 or len(sides) != 1: continue
            nz = sides[0].normal.z
            if (which == 'top' and nz > thr) or (which == 'bot' and nz < -thr) or (which == 'end' and abs(nz) <= thr):
                es.append(e)
        if es:
            _bm.ops.bevel(bm, geom=es, offset=off, segments=1, affect='EDGES', clamp_overlap=True, profile=0.5)
        bm.to_mesh(ob.data); bm.free()
    return ob

def tprism(name, pts_mm, hw, top=8.0, bot=3.0, ends=1.5, yc=0.0):
    """Side-profile prism of half width hw with a crowned (chamfered) top."""
    return chamf(_flat_prism(name, pts_mm, 'Y', yc - hw, yc + hw), top, bot, ends)

def pocket(ob, pts_px, hw, depth=3.0, sides=(1, -1), ch=2.0):
    """Recess a shallow pocket into the side faces at |y| = hw."""
    for s in sides:
        cut(ob, _flat_prism('c', chamfer_poly(PP(pts_px), ch), 'Y', *yy(s, hw - depth, hw + 6)))
    return ob

def through(ob, pts_px, ch=2.0, hw=120):
    cut(ob, _flat_prism('c', chamfer_poly(PP(pts_px), ch), 'Y', -hw, hw))
    return ob
def tube_path(name, pts, r, m, sides=8):
    P_ = [Vector(p) for p in pts]; ext = [P_[0]] + P_ + [P_[-1]]; dense = []
    for i in range(1, len(ext) - 2):
        p0, p1, p2, p3 = ext[i - 1], ext[i], ext[i + 1], ext[i + 2]
        for k in range(8):
            t = k / 8
            dense.append(0.5 * ((2 * p1) + (-p0 + p2) * t + (2 * p0 - 5 * p1 + 4 * p2 - p3) * t * t + (-p0 + 3 * p1 - 3 * p2 + p3) * t ** 3))
    dense.append(P_[-1])
    bm = bmesh.new(); prev = None
    for i, p in enumerate(dense):
        T = (dense[min(i + 1, len(dense) - 1)] - dense[max(i - 1, 0)]).normalized()
        N1 = Vector((0, 1, 0)); N1 = (N1 - T * N1.dot(T)); N1 = N1.normalized() if N1.length > 1e-4 else Vector((0, 0, 1)); N2 = T.cross(N1)
        ring = [bm.verts.new(p + r * (cos(2 * pi * j / sides) * N1 + sin(2 * pi * j / sides) * N2)) for j in range(sides)]
        if prev:
            for j in range(sides): bm.faces.new((prev[j], prev[(j + 1) % sides], ring[(j + 1) % sides], ring[j]))
        prev = ring
    me = bpy.data.meshes.new(name); bm.to_mesh(me); bm.free()
    o = bpy.data.objects.new(name, me); bpy.context.collection.objects.link(o)
    for f in o.data.polygons: f.use_smooth = True
    return mat(o, m)

def gear_badge(cx, cy, sgn, y, R, m, teeth=12):
    pts = [(X(cx) + (R if (k // 2) % 2 == 0 else R * 0.8) * cos(2 * pi * k / (2 * teeth)), Z(cy) + (R if (k // 2) % 2 == 0 else R * 0.8) * sin(2 * pi * k / (2 * teeth))) for k in range(2 * teeth)]
    g = _flat_prism('gear', pts, 'Y', *yy(sgn, y, y + 0.3))
    cut(g, _flat_prism('c', [(X(cx) + R * 0.55 * cos(2 * pi * k / 24), Z(cy) + R * 0.55 * sin(2 * pi * k / 24)) for k in range(24)], 'Y', *yy(sgn, y - 1, y + 1)))
    star = [(X(cx) + (R * 0.42 if k % 2 == 0 else R * 0.17) * cos(pi * k / 6 + pi / 2), Z(cy) + (R * 0.42 if k % 2 == 0 else R * 0.17) * sin(pi * k / 6 + pi / 2)) for k in range(12)]
    return [mat(g, m), mat(_flat_prism('star', star, 'Y', *yy(sgn, y, y + 0.3)), m)]
