# run.py ... bake=<res> [only=HEAD,UPPER,...]  : full sculpt -> decimated game mesh (4 atlases), high-to-low bake, GLB with skin
import time; T0 = time.time(); RES = int(next(a[5:] for a in A if a.startswith('bake='))); ONLY = next((a[5:].split(',') for a in A if a.startswith('only=')), None); OUT = os.path.join(HERE, 'out', 'bake'); os.makedirs(OUT, exist_ok=True)
log = lambda *a: print('[BK %5.0fs]' % (time.time() - T0), *a, flush=True)
ATL = {'HEAD': ['head'], 'UPPER': ['torso', 'belt', 'pauldron_L', 'pauldron_R'], 'ARMS': ['arm_L', 'arm_R'], 'LEGS': ['legs']}
OBJN = {'head': 'M2_Head', 'torso': 'M2_Torso', 'belt': 'M2_Torso', 'pauldron_L': 'M2_Pauldrons', 'pauldron_R': 'M2_Pauldrons', 'arm_L': 'M2_Arm_L', 'arm_R': 'M2_Arm_R', 'legs': 'M2_Legs'}
from mathutils.bvhtree import BVHTree
def _occ():
    vs, fs = [], []
    for p in PARTS:
        if p['hp']: continue
        me = p['ob'].data; o = len(vs); vs += [v.co.copy() for v in me.vertices]; fs += [tuple(o + i for i in f.vertices) for f in me.polygons]
    return BVHTree.FromPolygons(vs, fs)
OCC = _occ(); _HS = [(math.sqrt(1 - z * z) * math.cos(i * 2.39996), math.sqrt(1 - z * z) * math.sin(i * 2.39996), z) for i in range(18) for z in [1 - (i + .5) / 18 * .90]]; NCUL = [0, 0]
def cull_hidden(bm, reach):      # faces no ray can leave from: buried under other plates. Bending cloth/undersuit uses a short reach so joints never open up
    kill = []
    for f in bm.faces:
        NCUL[1] += 1; n = f.normal
        if n.length < .5: continue
        q = n.to_track_quat('Z', 'Y'); D = [q @ Vector(d) for d in _HS]; c = f.calc_center_median(); seen = False
        for s0 in [c] + [c.lerp(v.co, .75) for v in f.verts]:
            o = s0 + n * .0006
            for d in D:
                if OCC.ray_cast(o, d, reach)[0] is None: seen = True; break
            if seen: break
        if not seen: kill.append(f)
    NCUL[0] += len(kill); bmesh.ops.delete(bm, geom=kill, context='FACES')
EPS = float(next((a[4:] for a in A if a.startswith('eps=')), .5)) / 1000; TRIM = []      # trim: mm a surface may move; head and arms are left alone
def dec(o, r):
    m = o.modifiers.new('d', 'DECIMATE'); m.ratio = r; m.use_collapse_triangulate = True; me = bpy.data.meshes.new_from_object(o.evaluated_get(bpy.context.evaluated_depsgraph_get())); o.modifiers.clear(); return me
def drift(a, b):      # 98th percentile distance both ways: old points to the new skin, new face centres to the old skin
    T = [BVHTree.FromPolygons([v.co.copy() for v in m.vertices], [tuple(f.vertices) for f in m.polygons]) for m in (a, b)]
    d = lambda P, t: sorted((t.find_nearest(q)[3] or 0) for q in P)
    return max(x[int(len(x) * .98) if len(x) > 50 else -1] for x in (d([v.co for v in a.vertices], T[1]), d([f.center for f in b.polygons], T[0])))
def trim(o, p, soft):
    a = o.data; n0 = len(a.polygons)
    if n0 < 40: return
    best = a
    for q in ((.85, .75) if soft else (.88, .78, .68, .58, .48)):
        b = dec(o, q)
        if drift(a, b) > EPS: break
        best = b
    o.data = best; TRIM.append((n0 - len(best.polygons), n0, p['ob'].name))
def lowpoly(p):
    o = p['ob'].copy(); o.data = p['ob'].data.copy(); o.animation_data_clear(); S_.collection.objects.link(o); o.name = 'LPT_' + p['ob'].name; t = tri(o); nm = p['ob'].name
    r = 1.
    if t > 250: r = .50
    if t > 1500: r = .42
    if 'Vest' == nm: r = .62
    if 'Rib' in nm and t > 2000: r = .42
    if 'Palm' in nm or 'Boot' in nm: r = .48
    if '_cord' in nm.lower() or 'Cord' in nm: r = .42
    if any(q in nm for q in ('Visor', 'Mantle', 'Breastplate', 'HelmCore', 'Collar')): r = .60
    if 'Knit' == nm[:4]: r = .75
    if 'Fgr' in nm: r = .85
    r = r * .80 if r < 1 and t > 250 else .72 if 90 < t <= 250 else r      # BUDGET: 65-85k with the cloth
    if r < 1: bpy.context.view_layer.objects.active = o; m = o.modifiers.new('d', 'DECIMATE'); m.ratio = r; m.use_collapse_triangulate = True; dg = bpy.context.evaluated_depsgraph_get(); me = bpy.data.meshes.new_from_object(o.evaluated_get(dg)); o.modifiers.clear(); o.data = me
    if EPS and p['region'] in ('torso', 'belt', 'pauldron_L', 'pauldron_R', 'legs'): bpy.context.view_layer.update(); trim(o, p, p['w'].startswith('auto:'))
    bm = bmesh.new(); bm.from_mesh(o.data); bmesh.ops.triangulate(bm, faces=bm.faces[:]); bmesh.ops.dissolve_degenerate(bm, dist=1e-6, edges=bm.edges[:])
    bm.normal_update(); cull_hidden(bm, .022 if p['w'].startswith(('auto:', 'finger_')) else .070)
    for f in bm.faces: f.smooth = True; f.material_index = 0
    for e in bm.edges: e.smooth = not (len(e.link_faces) == 2 and e.calc_face_angle(0) > rad(42))
    bm.to_mesh(o.data); bm.free(); return o
GEO = 'geo' in A; assert not PO, 'bake without pose=: the game mesh would be cut from the posed body'
ANG = float(next((a[4:] for a in A if a.startswith('ang=')), 66))
ex('rig.py'); ARM = load_rig(); FINAL = []
for m in bpy.data.materials:
    if m.name in BAKE and 'em' not in BAKE[m.name]: BAKE[m.name]['em'] = m.node_tree.nodes.new('ShaderNodeEmission')
for n_, b_ in BAKE.items():
    t_ = bpy.data.materials[n_].node_tree; c_ = t_.nodes.new('ShaderNodeCombineColor')
    for i_, q_ in ((1, b_['rough']), (2, b_['metal'])):
        if hasattr(q_, 'node'): t_.links.new(q_, c_.inputs[i_])
        else: c_.inputs[i_].default_value = float(q_)
    b_['rm'] = c_.outputs[0]
def wire(k):
    for n, b in BAKE.items():
        t = bpy.data.materials[n].node_tree
        if k in ('color', 'rm'): t.links.new(b[k], b['em'].inputs[0]); t.links.new(b['em'].outputs[0], b['out'].inputs[0])
        else: t.links.new(b['bsdf'].outputs[0], b['out'].inputs[0])
S_.cycles.use_denoising = False; S_.render.bake.use_selected_to_active = True; S_.render.bake.cage_extrusion = .0028; S_.render.bake.max_ray_distance = .0075; S_.render.bake.margin = RES // 170; S_.render.bake.use_clear = False
try: S_.world.light_settings.distance = .05
except Exception as e: log(e)
def desel(): [o.select_set(False) for o in bpy.data.objects]
for at, regs in ATL.items():
    if at != 'HEAD': log('culled', NCUL)
    SOFT = lambda w: w.startswith('auto:delt') or at in ('ARMS', 'LEGS') and w.startswith(('auto:', 'finger_'))
    P_ = [p for p in PARTS if p['region'] in regs]; objs = {}
    for p in P_:
        if p['hp'] or ('_eyes' in p['ob'].name and 'BackLace' not in p['ob'].name): continue
        if p['mat'] == 'eye': continue
        l = lowpoly(p)
        if not len(l.data.polygons): bpy.data.objects.remove(l); continue
        skin(l, p['w'], ARM); l.modifiers.clear(); l.parent = None; l['soft'] = int(SOFT(p['w'])); objs.setdefault(OBJN[p['region']], []).append(l)
    fin = []
    objs2 = {}
    for n, L in objs.items():
        for l in L: objs2.setdefault((n, l['soft']), []).append(l)
    for (n, sf), L in objs2.items():
        desel(); [o.select_set(True) for o in L]; bpy.context.view_layer.objects.active = L[0]; bpy.ops.object.join(); o = L[0]; o.name = n; o['soft'] = sf; o['part'] = n; o.data.materials.clear(); o.data.materials.append(bpy.data.materials.new('M2_' + at + '_' + n)); o.data.uv_layers.new(name='UVMap') if not o.data.uv_layers else None; fin.append(o); log(n, 'tris', tri(o))
    desel(); [o.select_set(True) for o in fin]; bpy.context.view_layer.objects.active = fin[0]; bpy.ops.object.mode_set(mode='EDIT'); bpy.ops.mesh.select_all(action='SELECT'); bpy.ops.uv.smart_project(angle_limit=rad(ANG), island_margin=.0012, area_weight=.2); bpy.ops.uv.select_all(action='SELECT'); bpy.ops.uv.average_islands_scale(); bpy.ops.uv.pack_islands(margin=.0015, margin_method='FRACTION', rotate=True); bpy.ops.object.mode_set(mode='OBJECT')
    uv = np.concatenate([np.array([q.uv[:] for q in o.data.uv_layers[0].data]).reshape(-1, 3, 2) for o in fin]); ar = np.abs(np.cross(uv[:, 1] - uv[:, 0], uv[:, 2] - uv[:, 0])).sum() / 2; wa = sum(f.area for o in fin for f in o.data.polygons); log(at, 'uv fill %.2f  texel density %d px/m at 2048' % (ar, 2048 * (ar / wa)**.5))
    def finish():      # cloth + armour halves of one body part become one mesh again
        by = {n: [o for o in fin if o['part'] == n] for n in objs}
        for n, L in by.items():
            desel(); [o.select_set(True) for o in L]; bpy.context.view_layer.objects.active = L[0]
            for o in L[1:]: o.data.materials[0] = L[0].data.materials[0]
            if len(L) > 1: bpy.ops.object.join()
            L[0].name = n; L[0].data.name = n
            while len(L[0].data.materials) > 1: L[0].data.polygons.foreach_set('material_index', [0] * len(L[0].data.polygons)); L[0].data.materials.pop(index=len(L[0].data.materials) - 1)
            FINAL.append(L[0]); log(n, 'final tris', tri(L[0]))
    if (ONLY and at not in ONLY) or GEO: finish(); continue
    mats_ = [o.data.materials[0] for o in fin]; tn = {}
    for m in mats_: m.use_nodes = True; tn[m] = m.node_tree.nodes.new('ShaderNodeTexImage'); m.node_tree.nodes.active = tn[m]
    SRC = {}
    for o in fin:      # one joined source per target: selected-to-active casts against every source object in turn, 100 loose parts = 100x the rays
        L = []
        for p in P_:
            if OBJN[p['region']] == o['part'] and int(SOFT(p['w'])) == o['soft']: c = p['ob'].copy(); c.data = p['ob'].data.copy(); S_.collection.objects.link(c); c.modifiers.clear(); c.vertex_groups.clear(); c.parent = None; L.append(c)
        desel(); [c.select_set(True) for c in L]; bpy.context.view_layer.objects.active = L[0]; bpy.ops.object.join(); SRC[o] = L[0]
    src = list(SRC.values()); allr = {o: o.hide_render for o in bpy.data.objects}
    for o in bpy.data.objects:
        if o.type == 'MESH': o.hide_render = not (o in src or o in fin)
    px = {}
    for k, typ, spp in (('color', 'EMIT', 4), ('rm', 'EMIT', 4), ('normal', 'NORMAL', 4), ('ao', 'AO', 24)):
        im = bpy.data.images.new(at + '_' + k, RES, RES, alpha=False); im.colorspace_settings.name = 'sRGB' if k == 'color' else 'Non-Color'; im.generated_color = {'normal': (.5, .5, 1, 1), 'ao': (1, 1, 1, 1)}.get(k, (.12, .11, .1, 1))
        wire(k); S_.cycles.samples = spp
        for o in fin:
            for m in mats_: tn[m].image = im
            desel(); SRC[o].select_set(True); o.select_set(True); bpy.context.view_layer.objects.active = o
            for q in bpy.data.objects:
                if q.type == 'MESH': q.hide_render = not q.select_get()
            bpy.ops.object.bake(type=typ)
        a = np.empty(RES * RES * 4, np.float32); im.pixels.foreach_get(a); px[k] = a.reshape(RES, RES, 4)[..., :3].copy()
        if k in ('color', 'normal'): im.filepath_raw = os.path.join(OUT, f'{at}_{k}.png'); im.file_format = 'PNG'; im.save()
        for m in mats_: tn[m].image = None
        bpy.data.images.remove(im); log(at, k)
    orm = np.ones((RES, RES, 4), np.float32); orm[..., 0] = px['ao'][..., 0]; orm[..., 1] = px['rm'][..., 1]; orm[..., 2] = px['rm'][..., 2]; im = bpy.data.images.new(at + '_orm', RES, RES, alpha=False); im.colorspace_settings.name = 'Non-Color'; im.pixels.foreach_set(orm.ravel()); im.filepath_raw = os.path.join(OUT, f'{at}_orm.png'); im.file_format = 'PNG'; im.save(); bpy.data.images.remove(im); wire('bsdf'); [bpy.data.objects.remove(s) for s in src]; finish()
# eyes stay a separate glowing mesh
E_ = []
for p in PARTS:
    if p['mat'] == 'eye': o = p['ob'].copy(); o.data = p['ob'].data.copy(); S_.collection.objects.link(o); o.data = dec(o, .72) if tri(o) > 150 else o.data; skin(o, p['w'], ARM); o.modifiers.clear(); o.parent = None; E_.append(o)
desel(); [o.select_set(True) for o in E_]; bpy.context.view_layer.objects.active = E_[0]; bpy.ops.object.join(); E_[0].name = 'M2_Eyes'; E_[0].data.name = 'M2_Eyes'; E_[0].data.materials.clear(); E_[0].data.materials.append(bpy.data.materials.new('M2_EYE')); FINAL.append(E_[0])
for o in FINAL: o.parent = ARM; m = o.modifiers.new('Armature', 'ARMATURE'); m.object = ARM; o.hide_render = False
_bb = lambda L: [round(f(c.co[k] for o in L for c in o.data.vertices), 2) for f in (min, max) for k in range(3)]; log('BOUNDS', _bb(FINAL), _bb([p['ob'] for p in PARTS])); assert max(abs(a - b) for a, b in zip(_bb(FINAL), _bb([p['ob'] for p in PARTS]))) < .03
log('TRIM', sorted(TRIM, reverse=True)[:25]); log('FINAL tris', sum(tri(o) for o in FINAL)); desel(); [o.select_set(True) for o in FINAL]; ARM.select_set(True); bpy.context.view_layer.objects.active = ARM; pose(ARM, 'rest')
bpy.ops.export_scene.gltf(filepath=os.path.join(HERE, 'out', 'm2_geo.glb' if GEO else 'm2_mesh.glb'), export_format='GLB', use_selection=True, export_animations=False, export_tangents=True, export_materials='EXPORT', export_image_format='NONE', export_yup=True, export_skins=True, export_def_bones=False); log('exported')
