# every part must face outward: WebGL culls backs and the AO/normal bake goes black on flipped faces
def orient(o):
    bm = bmesh.new(); bm.from_mesh(o.data); seen = set(); bm.faces.ensure_lookup_table(); nf = 0; notes = []
    for f0 in bm.faces:
        if f0.index in seen: continue
        st = [f0]; isl = []; seen.add(f0.index)
        while st:
            f = st.pop(); isl.append(f)
            for e in f.edges:
                for g in e.link_faces:
                    if g.index not in seen: seen.add(g.index); st.append(g)
        on_ = {f: f.normal.copy() for f in isl}; bmesh.ops.recalc_face_normals(bm, faces=isl); op = sum(1 for f in isl for e in f.edges if len(e.link_faces) == 1); A_ = sum(f.calc_area() for f in isl) or 1e-12; c = sum((f.calc_center_median() * f.calc_area() for f in isl), V((0, 0, 0))) / A_
        if op:
            s = sum((f.calc_center_median() - c).dot(f.normal) * f.calc_area() for f in isl) / A_; r = max((f.calc_center_median() - c).length for f in isl) or 1e-9
            if abs(s) < .03 * r and len(isl) > 3: notes.append((len(isl), round(s / r, 3)))
            if abs(s) < .12 * r: s = sum(f.normal.dot(on_[f]) * f.calc_area() for f in isl)      # flat or S-shaped: keep the side it was built with
        else: s = sum((f.calc_center_median() - c).dot(f.normal) * f.calc_area() for f in isl)
        if s < 0: bmesh.ops.reverse_faces(bm, faces=isl)
    old = [p.normal.copy() for p in o.data.polygons]; bm.faces.ensure_lookup_table(); bm.normal_update(); ch = sum(f.calc_area() for f in bm.faces if f.normal.dot(old[f.index]) < 0) / (sum(f.calc_area() for f in bm.faces) or 1)
    if ch > 0: bm.to_mesh(o.data)
    bm.free(); return ch, notes
for p in PARTS:
    if p['hp']: continue
    ch, nt = orient(p['ob'])
    if ch > .02 or nt: print('ORIENT', p['ob'].name, p['region'], 'flipped %.0f%%' % (ch * 100), 'AMBIG' if nt else '', nt[:3])
