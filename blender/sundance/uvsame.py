# python uvsame.py a.glb b.glb : meshes whose positions or uvs differ need a rebake
import sys; sys.path.insert(0, __file__.replace('\\', '/').rsplit('/', 1)[0] if '/' in __file__.replace('\\', '/') else '.')
from glb import *
def g(p):
    b, C = rd(p); return {n['name']: [acc(b, C, b['meshes'][n['mesh']]['primitives'][0]['attributes'][k]) for k in ('POSITION', 'TEXCOORD_0')] for n in b['nodes'] if 'mesh' in n}
a, b = g(sys.argv[1]), g(sys.argv[2])
for k in b: print(k, 'same' if all(x.shape == y.shape and abs(x - y).max() < 1e-5 for x, y in zip(a[k], b[k])) else 'CHANGED')
