# blender -b --factory-startup --python run.py -- tag parts(h,t,a,l) [name:cx,cy,cz,az,el,scale[,rx,ry] ...] [save]
import bpy, sys, os, math
A = sys.argv[sys.argv.index('--') + 1:]; HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(os.path.dirname(HERE))
bpy.ops.wm.read_factory_settings(use_empty=True)
def ex(f): exec(compile(open(os.path.join(HERE, f), encoding='utf8').read(), f, 'exec'), globals())
ex('mk.py'); ex('kit2.py'); ex('mats.py')
for k, f in (('h', 'head.py'), ('t', 'torso.py'), ('a', 'arms.py'), ('l', 'legs.py')):
    if k in A[1]: ex(f)
def swapLR(s):
    if not isinstance(s, str): return s
    return s.replace('Left', '#').replace('Right', 'Left').replace('#', 'Right').replace('_L', '_~').replace('_R', '_L').replace('_~', '_R')
for p in list(PARTS):
    if p['mir'] == 'only': p['ob'].data.transform(Matrix.Scale(-1, 4, (1, 0, 0))); p['ob'].data.flip_normals(); p.update(mir=False, w=swapLR(p['w']), region=swapLR(p['region'])); p['ob'].name += '_R'
    elif p['mir']:
        o = p['ob'].copy(); o.data = p['ob'].data.copy(); bpy.context.scene.collection.objects.link(o); o.data.transform(Matrix.Scale(-1, 4, (1, 0, 0))); o.data.flip_normals(); p['mir'] = False
        o.name = p['ob'].name + '_mir'; PARTS.append(dict(p, ob=o, w=swapLR(p['w']), region=swapLR(p['region'])))
ex('orient.py')
tri = lambda o: sum(len(f.vertices) - 2 for f in o.data.polygons); R = {}
for p in PARTS: k = (p['region'], 'hp' if p['hp'] else 'lp'); R[k] = R.get(k, 0) + tri(p['ob'])
print('TRIS', R, 'LP total', sum(v for k, v in R.items() if k[1] == 'lp'))
print('TOP', sorted(((tri(p['ob']), p['ob'].name) for p in PARTS if not p['hp']), reverse=True)[:18])
S_ = bpy.context.scene; S_.render.engine = 'CYCLES'; S_.cycles.samples = 24; S_.cycles.use_denoising = True
pr = bpy.context.preferences.addons['cycles'].preferences; pr.compute_device_type = 'OPTIX'; pr.get_devices(); [setattr(d, 'use', True) for d in pr.devices]; S_.cycles.device = 'GPU'
w = bpy.data.worlds.new('w'); S_.world = w; w.use_nodes = True; _bg = next(n for n in w.node_tree.nodes if n.type == 'BACKGROUND'); _bg.inputs[0].default_value = (.30, .31, .33, 1); _bg.inputs[1].default_value = .55
# softbox environment: dark studio with two bright panels, so polished metal reads like the sheet
_nt = w.node_tree; _g = _nt.nodes.new('ShaderNodeTexGradient') if False else None
def shot(nm, c, az, el, sc, rx=800, ry=1000):
    for o in [o for o in bpy.data.objects if o.type in ('LIGHT', 'CAMERA')]: bpy.data.objects.remove(o)
    c = Vector(c); az = math.radians(az); el = math.radians(el); d = Vector((math.sin(az) * math.cos(el), -math.cos(az) * math.cos(el), math.sin(el))); r = Vector((math.cos(az), math.sin(az), 0)); k = sc / 2
    for dr, e, s, col in ((d * 2.2 - r * 1.8 + Vector((0, 0, 1.8)), 190, 1.3, (1, .97, .93)), (d * 1.5 + r * 2.5 + Vector((0, 0, .6)), 70, 1.6, (.85, .93, 1)), (-d * 2 - r * 1.6 + Vector((0, 0, 1.5)), 150, 1., (.6, .85, 1)), (-d * 2 + r * 2 + Vector((0, 0, 1.5)), 110, 1., (1, 1, 1))):
        l = bpy.data.lights.new('l', 'AREA'); l.energy = e * k * k; l.size = s * k; l.color = col; l.shape = 'RECTANGLE'; l.size_y = s * k * 2.2; o = bpy.data.objects.new('l', l); o.location = c + dr * k; o.rotation_euler = (c - o.location).to_track_quat('-Z', 'Y').to_euler(); S_.collection.objects.link(o)
    cam = bpy.data.cameras.new('c'); cam.type = 'ORTHO'; cam.ortho_scale = sc; o = bpy.data.objects.new('c', cam); o.location = c + d * 4; o.rotation_euler = (-d).to_track_quat('-Z', 'Y').to_euler(); S_.collection.objects.link(o); S_.camera = o
    S_.render.resolution_x = rx; S_.render.resolution_y = ry; S_.view_settings.view_transform = 'AgX'; S_.view_settings.look = 'AgX - Medium High Contrast'; S_.view_settings.exposure = -.15; S_.render.filepath = os.path.join(HERE, 'out', nm + '.png'); bpy.ops.render.render(write_still=True)
PO = next((a[5:] for a in A if a.startswith('pose=')), None)
if PO:
    ex('rig.py'); ARM = load_rig(); [skin(p['ob'], p['w'], ARM) for p in PARTS]
if 'c' in A[1] and not any(a.startswith('bake=') for a in A): ex('clothobj.py')
if any(a.startswith('bake=') for a in A): ex('bake.py')
for s in A[2:]:
    if PO and ':' in s and '/' in s.split(':')[0]: _pn, s = s.split('/', 1); pose(ARM, _pn)
    if ':' in s: n, v = s.split(':'); v = [float(x) for x in v.split(',')]; shot(A[0] + '_' + n, v[:3], v[3], v[4], v[5], *(int(x) for x in v[6:8]))
if 'save' in A: bpy.ops.wm.save_as_mainfile(filepath=os.path.join(HERE, 'out', A[0] + '.blend'))
