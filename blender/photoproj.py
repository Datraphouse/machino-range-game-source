# Project the reference photo onto a baked gun through the fitted camera and blend it into the colour atlases.
# blender -b <gun>_baked.blend --python photoproj.py -- <gid> <assets_dir>
# - bakes world position + normal per atlas texel, projects each texel into the photo (fit2d frozen frame)
# - visibility: z-buffer splatted from all texels; far side uses the mirrored (y -> -y) projection
# - weight = facing ratio * visible * inside the photo's gun mask; originals kept as <g>_color_orig.png
import bpy, os, sys, numpy as np
src = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'gun_trace.py')).read()
exec(compile(src.split('# shaded beauty-ish')[0], 'gun_trace_head', 'exec'))
ASSETS = os.path.join(ROOT, 'game', ARGS[1])
sc.render.engine = 'CYCLES'; sc.cycles.samples = 1; sc.cycles.use_denoising = False
try: sc.cycles.device = 'GPU'
except Exception: pass
sc.render.bake.margin = 4; sc.render.bake.use_clear = True
groups = {}
for o in sc.objects:
    if o.type == 'MESH' and o.material_slots and o.material_slots[0].material and o.material_slots[0].material.name.startswith('ATLAS_'):
        groups.setdefault(o.material_slots[0].material.name[6:], []).append(o)
print('GROUPS', {g: [o.name for o in v] for g, v in groups.items()})
for o in sc.objects: o.hide_render = o.type != 'MESH'
def bake_attr(g, objs, socket):
    m = objs[0].material_slots[0].material; m.use_nodes = True; t = m.node_tree
    out = next(n for n in t.nodes if n.type == 'OUTPUT_MATERIAL')
    geo = t.nodes.new('ShaderNodeNewGeometry'); em = t.nodes.new('ShaderNodeEmission'); tx = t.nodes.new('ShaderNodeTexImage')
    prev = out.inputs[0].links[0].from_socket if out.inputs[0].links else None
    t.links.new(geo.outputs[socket], em.inputs[0]); t.links.new(em.outputs[0], out.inputs[0])
    res = 2048; im = bpy.data.images.new(g + socket, res, res, float_buffer=True); im.colorspace_settings.name = 'Non-Color'
    im.generated_color = (0, 0, 0, 0); tx.image = im; t.nodes.active = tx
    bpy.ops.object.select_all(action='DESELECT')
    for o in objs: o.select_set(True)
    bpy.context.view_layer.objects.active = objs[0]
    bpy.ops.object.bake(type='EMIT')
    a = np.empty(res * res * 4, np.float32); im.pixels.foreach_get(a)
    for n in (geo, em, tx): t.nodes.remove(n)
    if prev: t.links.new(prev, out.inputs[0])
    return a.reshape(res, res, 4)
place(P); bpy.context.view_layer.update()
W0, H0 = 360, int(360 * RH / RW)
dg = bpy.context.evaluated_depsgraph_get()
PM = np.array(cam.calc_matrix_camera(dg, x=W0, y=H0)) @ np.array(cam.matrix_world.inverted())
CAMP = np.array(cam.matrix_world.translation)
def project(Pw):
    h = np.c_[Pw, np.ones(len(Pw))] @ PM.T; nx = h[:, 0] / h[:, 3]; ny = h[:, 1] / h[:, 3]
    u0 = (nx * 0.5 + 0.5) * W0; v0 = (1 - (ny * 0.5 + 0.5)) * H0
    return ((u0 - Mc[0]) * s + c[0]) / FS, ((v0 - Mc[1]) * s + c[1]) / FS, np.linalg.norm(Pw - CAMP, axis=1)
data = {}
for g, objs in groups.items():
    pos = bake_attr(g, objs, 'Position'); nor = bake_attr(g, objs, 'Normal')
    valid = np.linalg.norm(nor[..., :3], axis=-1) > 0.5
    data[g] = (pos[..., :3], nor[..., :3], valid); print('baked attrs', g, valid.sum())
s, Mc, c = FIT2D['s'], np.array(FIT2D['Mc']), np.array(FIT2D['c'])
ZS = 2; ZH, ZW = RH // ZS + 1, RW // ZS + 1
def zbuffer(mirror):
    Z = np.full(ZH * ZW, np.inf)
    for g, (pos, nor, valid) in data.items():
        Pw = pos[valid].copy()
        if mirror: Pw[:, 1] *= -1
        rx, ry, d = project(Pw); ok = (rx >= 0) & (rx < RW) & (ry >= 0) & (ry < RH)
        idx = (ry[ok] // ZS).astype(int) * ZW + (rx[ok] // ZS).astype(int); np.minimum.at(Z, idx, d[ok])
    return Z
ZB = {False: zbuffer(False), True: zbuffer(True)}
refimg = bpy.data.images.load(os.path.join(ROOT, 'refs', REFS[GID])); ra = np.empty(RW * RH * 4, np.float32); refimg.pixels.foreach_get(ra)
REF = ra.reshape(RH, RW, 4)[::-1, :, :3]
for g, (pos, nor, valid) in data.items():
    cpath = os.path.join(ASSETS, '%s_color.png' % g); opath = os.path.join(ASSETS, '%s_color_orig.png' % g)
    if not os.path.exists(opath):
        import shutil; shutil.copy(cpath, opath)
    ci = bpy.data.images.load(opath); res = ci.size[0]; ca = np.empty(res * res * 4, np.float32); ci.pixels.foreach_get(ca); ca = ca.reshape(res, res, 4)
    Pw = pos[valid]; Nw = nor[valid]; col = ca[valid][:, :3]; best_w = np.zeros(len(Pw)); best_c = np.zeros((len(Pw), 3))
    for mirror in (False, True):
        P2 = Pw.copy(); N2 = Nw.copy()
        if mirror: P2[:, 1] *= -1; N2[:, 1] *= -1
        rx, ry, d = project(P2)
        view = CAMP - P2; view /= np.linalg.norm(view, axis=1)[:, None]
        facing = (N2 * view).sum(1)
        ok = (rx >= 0) & (rx < RW - 1) & (ry >= 0) & (ry < RH - 1)
        ri = np.clip(ry.astype(int), 0, RH - 1); rj = np.clip(rx.astype(int), 0, RW - 1)
        idx = (ri // ZS) * ZW + (rj // ZS)
        vis = ok & (d <= ZB[mirror][idx] + 0.004) & rm[ri, rj]
        w = np.clip((facing - 0.15) / 0.35, 0, 1) * vis * (0.95 if not mirror else 0.85)
        take = w > best_w; best_w[take] = w[take]; best_c[take] = REF[ri[take], rj[take]]
    # photo is display-referred sRGB in bpy pixels (linear float) - both arrays are in the same linear space
    new = col * (1 - best_w[:, None]) + best_c * best_w[:, None]
    ca[valid, :3] = new
    out = bpy.data.images.new(g + '_proj', res, res); out.pixels.foreach_set(ca.ravel())
    out.filepath_raw = cpath; out.file_format = 'PNG'; out.save()
    print('PROJ', g, 'texels', len(Pw), 'photo coverage %.2f' % (best_w > 0.3).mean())
