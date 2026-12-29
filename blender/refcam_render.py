# blender -b <id>.blend --python refcam_render.py -- <id>   renders the model through the solved photo camera -> refcam/<id>_r.png
import bpy, json, sys
from mathutils import Matrix
g = sys.argv[sys.argv.index('--') + 1]; K = json.load(open(f'refcam/{g}_cam.json')); s = bpy.context.scene
c = bpy.data.objects.new('refcam', bpy.data.cameras.new('refcam')); s.collection.objects.link(c); R = K['R']; p = [v / 1000 for v in K['pos']]
c.matrix_world = Matrix([[R[0][i], -R[1][i], -R[2][i], p[i]] for i in range(3)] + [[0, 0, 0, 1]])
W, H = K['W'], K['H']; c.data.sensor_width = 36; c.data.sensor_fit = 'HORIZONTAL'; c.data.lens = K['f'] / W * 36; c.data.shift_x = -(K['cx'] - W / 2) / W; c.data.shift_y = (K['cy'] - H / 2) / W; c.data.clip_start = .01; c.data.clip_end = 100
[bpy.data.objects.remove(o) for o in list(bpy.data.objects) if o.type == 'LIGHT']
for n_, e_, rt in (('refsun', 4.0, (.7, .15, .4)), ('refsun2', 1.6, (1.2, 0, 2.2)), ('refsun3', 1.2, (1.3, 0, .6))): L_ = bpy.data.objects.new(n_, bpy.data.lights.new(n_, 'SUN')); L_.data.energy = e_; L_.data.angle = .5; L_.rotation_euler = rt; s.collection.objects.link(L_)
if not s.world: s.world = bpy.data.worlds.new('w')
s.world.use_nodes = True; bg = next((n for n in s.world.node_tree.nodes if n.type == 'BACKGROUND'), None)
if bg: [s.world.node_tree.links.remove(l) for l in list(bg.inputs[0].links)]; bg.inputs[0].default_value = (.75, .8, .85, 1); bg.inputs[1].default_value = .9
[setattr(o, 'hide_render', False) for o in bpy.data.objects if o.type == 'MESH' and o.name not in ('Shell', 'Grenade', 'Floor', 'floor')]
[setattr(o, 'hide_render', True) for o in bpy.data.objects if 'OpticGlassCore' in bpy.data.objects and o.name.startswith('OpticGlass')]
if bg:   # studio gradient
    N_ = s.world.node_tree; tc = N_.nodes.new('ShaderNodeTexCoord'); sp = N_.nodes.new('ShaderNodeSeparateXYZ'); cr = N_.nodes.new('ShaderNodeValToRGB'); mr = N_.nodes.new('ShaderNodeMapRange'); mr.inputs[1].default_value = -1
    N_.links.new(tc.outputs['Generated'], sp.inputs[0]); N_.links.new(sp.outputs[2], mr.inputs[0]); N_.links.new(mr.outputs[0], cr.inputs[0]); N_.links.new(cr.outputs[0], bg.inputs[0]); e = cr.color_ramp.elements; e[0].color = (.12, .12, .12, 1); e[1].color = (1, 1, 1, 1); e[0].position = .3; e[1].position = .85; q = e.new(.52); q.color = (.3, .3, .3, 1); bg.inputs[1].default_value = 1.0
for m_ in bpy.data.materials:                                                               # frosted shells: see-through in the photo render, plain in the bake
    if not m_.use_nodes or not any(k in m_.name for k in ('_frs', '_fre')): continue
    nt = m_.node_tree; pb = next((n for n in nt.nodes if n.type == 'BSDF_PRINCIPLED'), None); ou = next((n for n in nt.nodes if n.type == 'OUTPUT_MATERIAL'), None)
    if not pb or not ou: continue
    mx_ = nt.nodes.new('ShaderNodeMixShader'); tr = nt.nodes.new('ShaderNodeBsdfTransparent'); lw = nt.nodes.new('ShaderNodeLayerWeight'); lw.inputs[0].default_value = .35; mr_ = nt.nodes.new('ShaderNodeMapRange'); mr_.inputs[3].default_value = .62 if g == 'pbq' else .13 if g == 'nox' else .36 if g in ('rhq', 'ttq', 'ucq', 'ucq', 'wnq', 'ekq') else .05 if g in ('plq', 'pdq', 'ppq', 'clq', 'ofq', 'hpq', 'skq', 'tgq', 'mxq', 'rvq', 'shq', 'snq', 'sgq', 'stq', 'voq', 'fsq', 'dlq', 'cqq', 'eaq', 'faq', 'bjq', 'gsq', 'emq', 'lwq', 'fwq', 'cwq', 'hhq', 'dmq', 'djq', 'bcq', 'xrq', 'ltw', 'mgw', 'pbq', 'tmq', 'liq', 'hxq', 'fbq', 'acq', 'raq', 'req', 'rkq', 'rfq') else .3; mr_.inputs[4].default_value = .92
    nt.links.new(lw.outputs['Facing'], mr_.inputs[0]); nt.links.new(mr_.outputs[0], mx_.inputs[0]); nt.links.new(tr.outputs[0], mx_.inputs[1]); nt.links.new(pb.outputs[0], mx_.inputs[2]); nt.links.new(mx_.outputs[0], ou.inputs[0])
if g == 'icx' and bg:   # white studio: bright all round, like the photo
    e[0].color = (.3, .3, .31, 1); q.color = (.2, .2, .21, 1); q.position = .5; bg.inputs[1].default_value = 1.35
if g in ('prq', 'phq', 'puq', 'pcq', 'pkq', 'obq', 'plq', 'ptq', 'pdq', 'ppq', 'clq', 'ofq', 'hpq', 'skq', 'tgq', 'mxq', 'rvq', 'shq', 'snq', 'sgq', 'stq', 'voq', 'fsq', 'dlq', 'cqq', 'eaq', 'faq', 'bjq', 'gsq', 'emq', 'lwq', 'fwq', 'cwq', 'hhq', 'dmq', 'djq', 'bcq', 'xrq', 'ltw', 'mgw', 'pbq', 'tmq', 'liq', 'hxq', 'fbq', 'acq', 'raq', 'req', 'rhq', 'soq', 'saq', 'toq', 'ttq') and bg:   # softbox studio with true colours: metal shows as metal
    e[0].color = (.16, .16, .17, 1); q.color = (.5, .5, .52, 1); e[1].color = (1, 1, 1, 1); bg.inputs[1].default_value = 1.1; s.view_settings.view_transform = 'Standard'
if g in ('phq', 'puq', 'pcq', 'pkq', 'obq', 'plq', 'ptq', 'pdq', 'ppq', 'clq', 'ofq', 'hpq', 'skq', 'tgq', 'mxq', 'rvq', 'shq', 'snq', 'sgq', 'stq', 'voq', 'fsq', 'dlq', 'cqq', 'eaq', 'faq', 'bjq', 'gsq', 'emq', 'lwq', 'fwq', 'cwq', 'hhq', 'dmq', 'djq', 'bcq', 'xrq', 'ltw', 'mgw', 'pbq', 'tmq', 'liq', 'hxq', 'fbq', 'acq', 'raq', 'req', 'soq'):
    for o_ in bpy.data.objects:
        if o_.type == 'LIGHT': o_.data.energy *= .16
    bg.inputs[1].default_value = .95
    while len(cr.color_ramp.elements) > 1: cr.color_ramp.elements.remove(cr.color_ramp.elements[-1])   # white sweep below, dark flags and a softbox band: the photo's reflections
    cr.color_ramp.elements[0].position = 0; cr.color_ramp.elements[0].color = (.66, .65, .65, 1)
    for a_, v_ in ((.3, .62), (.42, .5), (.48, .32), (.53, .42), (.59, .8), (.66, .4), (.74, .45), (.84, .9), (1., .8)): cr.color_ramp.elements.new(a_).color = (v_, v_, v_, 1)
if g in ('puq', 'pkq', 'obq', 'plq', 'ptq', 'pdq', 'ppq', 'clq', 'ofq', 'hpq', 'skq', 'tgq', 'mxq', 'rvq', 'shq', 'snq', 'sgq', 'stq', 'voq', 'fsq', 'dlq', 'cqq', 'eaq', 'faq', 'bjq', 'gsq', 'emq', 'lwq', 'fwq', 'cwq', 'hhq', 'dmq', 'djq', 'bcq', 'xrq', 'ltw', 'mgw', 'pbq', 'tmq', 'liq', 'hxq', 'fbq', 'acq', 'raq', 'req', 'soq'):
    for q_ in cr.color_ramp.elements: v_ = q_.color[0] ** 1.5 * 1.9; q_.color = (v_, v_, v_, 1)
if g in ('mgw', 'pbq') and bg:   # one hard key from above, little fill: the photo's drama
    bg.inputs[1].default_value = .42; L_ = bpy.data.lights.new('key', 'SUN'); L_.energy = 4.2; L_.angle = .09; k_ = bpy.data.objects.new('key', L_); s.collection.objects.link(k_); import mathutils as mu_; fw = c.matrix_world.to_quaternion() @ mu_.Vector((.35, -1., -.55)); k_.rotation_euler = fw.to_track_quat('-Z', 'Y').to_euler()
if g in ('pbq', 'tmq', 'liq', 'hxq', 'fbq'):   # violet preview: the glow masks shown in their game colours
    for m_ in bpy.data.materials:
        for k_, col_, st_ in ((('E_cya', (.30, .05, 1, 1), 2.6), ('E_org', (.72, .42, 1, 1), 3.2), ('E_vio', (.10, .008, .42, 1), 1.)) if g == 'pbq' else (('E_cya', (1, .13, .01, 1), 1.6), ('E_org', (1, .62, .25, 1), 2.6)) if g == 'liq' else (('E_cya', (.02, .72, .70, 1), 1.1), ('E_org', (.62, 1, .97, 1), 1.6))):
            if m_.name.startswith(k_) and m_.use_nodes:
                for n_ in m_.node_tree.nodes:
                    if n_.type == 'BSDF_PRINCIPLED': n_.inputs['Base Color'].default_value = (.01, 0, .02, 1); n_.inputs['Emission Color'].default_value = col_; n_.inputs['Emission Strength'].default_value = st_
s.camera = c; s.render.resolution_x, s.render.resolution_y, s.render.resolution_percentage = W, H, 100; s.render.film_transparent = True; s.render.filepath = bpy.path.abspath('//') + (__import__('os').environ.get('RC_OUT') or f'refcam/{g}_r.png')
s.render.image_settings.file_format = 'PNG'; s.render.image_settings.color_mode = 'RGBA'
if s.render.engine == 'CYCLES': s.cycles.samples = 24
bpy.ops.render.render(write_still=True)
