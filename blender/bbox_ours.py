# blender -b --python bbox_ours.py -- <gun> : build (quick) and print each mesh's world bbox in mm
import bpy, os, sys
from mathutils import Vector
_G = sys.argv[sys.argv.index('--') + 1]
p = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'build_gun.py' if _G == 'pistol' else f'build_{_G}.py')
sys.argv = [sys.argv[0], '--', 'quick', 'shots', 'none']
__file__ = p
try: exec(compile(open(p, encoding='utf8').read(), p, 'exec'))
except SystemExit: pass
for o in bpy.context.scene.objects:
    if o.type != 'MESH': continue
    ws = [o.matrix_world @ Vector(c) * 1000 for c in o.bound_box]
    mn = [round(min(w[i] for w in ws)) for i in range(3)]; mx = [round(max(w[i] for w in ws)) for i in range(3)]
    print('BB', _G, o.name, 'x', mn[0], mx[0], 'y', mn[1], mx[1], 'z', mn[2], mx[2])
