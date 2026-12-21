# Study a reference gun .blend (read-only): stats, materials, textures, edge/bevel measurements, and renders.
# blender -b <file.blend> --python study_ref.py -- <outdir> <tag>
import bpy, sys, os, math, bmesh, json
from mathutils import Vector
a = sys.argv[sys.argv.index('--') + 1:]
out, tag = os.path.abspath(a[0]), a[1]
os.makedirs(out, exist_ok=True)
sc = bpy.context.scene
meshes = [o for o in sc.objects if o.type == 'MESH' and o.visible_get()]
info = {'tag': tag, 'objects': [], 'materials': {}, 'images': []}
dg = bpy.context.evaluated_depsgraph_get()
mn = Vector((1e9,) * 3); mx = Vector((-1e9,) * 3); tris = 0
edge_lens = []; dihedral = []
for o in meshes:
    me = o.evaluated_get(dg).to_mesh()
    t = sum(len(p.vertices) - 2 for p in me.polygons); tris += t
    for c in o.bound_box:
        w = o.matrix_world @ Vector(c); mn = Vector(map(min, mn, w)); mx = Vector(map(max, mx, w))
    bm = bmesh.new(); bm.from_mesh(me); bm.transform(o.matrix_world)
    for e in bm.edges:
        if len(e.link_faces) == 2:
            ang = e.calc_face_angle(0)
            dihedral.append(ang); edge_lens.append((e.calc_length(), ang))
    bm.free()
    info['objects'].append({'name': o.name, 'tris': t, 'mats': [s.material.name for s in o.material_slots if s.material],
                            'dims': [round(d, 4) for d in o.dimensions], 'uv': len(o.data.uv_layers)})
    o.evaluated_get(dg).to_mesh_clear()
for m in bpy.data.materials:
    if not m.use_nodes: continue
    imgs = [n.image.name + ' %dx%d' % tuple(n.image.size) for n in m.node_tree.nodes if n.type == 'TEX_IMAGE' and n.image]
    info['materials'][m.name] = {'nodes': sorted({n.type for n in m.node_tree.nodes}), 'images': imgs}
info['bbox'] = [list(mn), list(mx)]; info['tris'] = tris
L = max(mx - mn)
# edge statistics: share of "bevel" edges (short edges between faces at small angles)
import statistics
short = [l for l, a in edge_lens if a < math.radians(35) and l < 0.01 * L]
sharp = [l for l, a in edge_lens if a > math.radians(60)]
info['edges'] = {'n': len(edge_lens), 'soft_short_frac': round(len(short) / max(len(edge_lens), 1), 3),
                 'sharp_frac': round(len(sharp) / max(len(edge_lens), 1), 3),
                 'median_edge_len_rel': round(statistics.median([l for l, a in edge_lens]) / L, 5) if edge_lens else 0}
json.dump(info, open(os.path.join(out, tag + '_info.json'), 'w'), indent=1)
print('INFO', tag, 'tris', tris, 'objs', len(meshes), 'size', [round(v, 3) for v in (mx - mn)])
# ---- renders: clean studio, side + 3/4 + detail, Eevee
c = (mn + mx) / 2; ax = max(range(3), key=lambda i: (mx - mn)[i])
sc.render.engine = 'BLENDER_EEVEE_NEXT' if 'BLENDER_EEVEE_NEXT' in [i.identifier for i in bpy.types.RenderSettings.bl_rna.properties['engine'].enum_items] else 'BLENDER_EEVEE'
sc.render.resolution_x, sc.render.resolution_y = 1600, 900
sc.render.film_transparent = False
w = bpy.data.worlds.new('w'); sc.world = w; w.use_nodes = True
w.node_tree.nodes['Background'].inputs[0].default_value = (0.9, 0.9, 0.92, 1); w.node_tree.nodes['Background'].inputs[1].default_value = 1.0
for o in [o for o in sc.objects if o.type in ('LIGHT', 'CAMERA')]: bpy.data.objects.remove(o)
for rot, e in (((math.radians(50), 0, math.radians(30)), 3.0), ((math.radians(60), 0, math.radians(200)), 1.5)):
    ld = bpy.data.lights.new('s', 'SUN'); ld.energy = e; lo = bpy.data.objects.new('s', ld); sc.collection.objects.link(lo); lo.rotation_euler = rot
cd = bpy.data.cameras.new('c'); cam = bpy.data.objects.new('c', cd); sc.collection.objects.link(cam); sc.camera = cam
# long axis -> pick a side direction perpendicular to it and to world Z
long = Vector([1 if i == ax else 0 for i in range(3)]); side = long.cross(Vector((0, 0, 1))).normalized()
def shot(name, dirv, ortho=False, zoom=1.0, tgt=None):
    tgt = tgt or c
    d = dirv.normalized(); cam.location = tgt + d * L * 1.6 / zoom
    cam.rotation_euler = (-d).to_track_quat('-Z', 'Y').to_euler()
    cd.type = 'ORTHO' if ortho else 'PERSP'; cd.ortho_scale = L * 1.1 / zoom; cd.lens = 50
    sc.render.filepath = os.path.join(out, f'{tag}_{name}.png'); bpy.ops.render.render(write_still=True)
CLAY = os.environ.get('CLAY')
if CLAY:
    sc.render.engine = 'BLENDER_WORKBENCH'
    sh = sc.display.shading; sh.light = 'STUDIO'; sh.color_type = 'SINGLE'; sh.single_color = (0.55, 0.56, 0.5)
    sh.show_cavity = True; sh.cavity_type = 'BOTH'; sh.cavity_ridge_factor = 1.5; sh.cavity_valley_factor = 1.5
    sh.curvature_ridge_factor = 1.0; sh.curvature_valley_factor = 1.0; sh.show_object_outline = False; sh.show_specular_highlight = True
    tag = tag + '_clay'
shot('side', side, True)
shot('side_b', -side, True)
shot('q34', side + long * 0.6 + Vector((0, 0, 0.35)))
shot('det', side + long * 0.3 + Vector((0, 0, 0.25)), False, 2.6, c + long * 0.0)
shot('det2', side - long * 0.4 + Vector((0, 0, 0.2)), False, 2.6, c - long * L * 0.22)
print('DONE', tag)
