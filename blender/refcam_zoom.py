# refcam_zoom.py: blender -b <id>.blend --python refcam_zoom.py -- <id> x0,y0,x1,y1,scale,n  -> sharp close-up through the photo camera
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
    mx_ = nt.nodes.new('ShaderNodeMixShader'); tr = nt.nodes.new('ShaderNodeBsdfTransparent'); lw = nt.nodes.new('ShaderNodeLayerWeight'); lw.inputs[0].default_value = .35; mr_ = nt.nodes.new('ShaderNodeMapRange'); mr_.inputs[3].default_value = .3; mr_.inputs[4].default_value = .92
    nt.links.new(lw.outputs['Facing'], mr_.inputs[0]); nt.links.new(mr_.outputs[0], mx_.inputs[0]); nt.links.new(tr.outputs[0], mx_.inputs[1]); nt.links.new(pb.outputs[0], mx_.inputs[2]); nt.links.new(mx_.outputs[0], ou.inputs[0])
if g == 'icx' and bg:   # white studio: bright all round, like the photo
    e[0].color = (.3, .3, .31, 1); q.color = (.2, .2, .21, 1); q.position = .5; bg.inputs[1].default_value = 1.35
s.camera = c; s.render.resolution_x, s.render.resolution_y, s.render.resolution_percentage = W, H, 100; s.render.film_transparent = True; s.render.filepath = bpy.path.abspath('//') + f'refcam/{g}_r.png'
s.render.image_settings.file_format = 'PNG'; s.render.image_settings.color_mode = 'RGBA'
if s.render.engine == 'CYCLES': s.cycles.samples = 24
B_ = [float(v) for v in sys.argv[-1].split(',')]; s.render.use_border = True; s.render.use_crop_to_border = True; s.render.border_min_x, s.render.border_max_x = B_[0]/W, B_[2]/W; s.render.border_min_y, s.render.border_max_y = 1-B_[3]/H, 1-B_[1]/H; s.render.resolution_percentage = int(B_[4]*100); s.render.filepath = bpy.path.abspath('//') + 'refcam/'+g+'_z%d.png' % int(B_[5])
bpy.ops.render.render(write_still=True)
