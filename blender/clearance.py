# free vertical span around a drum's place: rays up/down through every NON-drum mesh, per x and |y|. mm.
import bpy, sys, bmesh
from mathutils import Vector
from mathutils.bvhtree import BVHTree
g, x0, x1, zc = sys.argv[-4], *map(float, sys.argv[-3:]); SKIP={'Drum','Ammo','GlowSeams','SpinCore','GlowRings','GlowVents','Decals'}
bm=bmesh.new()
for o in bpy.data.objects:
    if o.type=='MESH' and o.name not in SKIP and not o.hide_render:
        me=o.data.copy(); me.transform(o.matrix_world); bm.from_mesh(me)
t=BVHTree.FromBMesh(bm); f=lambda h:'%5d'%round(h[0].z*1000) if h[0] else '   --'
print('CLR',g,'zc',zc)
ys=[0,15,30,45,60,80,100]; print('CLR   x   '+' '.join('  y%-9d'%y for y in ys))
n=11
for i in range(n):
    x=x0+(x1-x0)*i/(n-1); r=[]
    for y in ys:
        a=t.ray_cast(Vector((x/1000,y/1000,zc/1000)),Vector((0,0,1)),1); b=t.ray_cast(Vector((x/1000,y/1000,zc/1000)),Vector((0,0,-1)),1); r.append(f(b)+'..'+f(a))
    print('CLR %6d '%x+' '.join(r))
# along x at mid height: what is in front / behind
for y in (0,30,60,80):
    for z in (zc-40,zc,zc+40):
        a=t.ray_cast(Vector(((x0+x1)/2000,y/1000,z/1000)),Vector((1,0,0)),2); b=t.ray_cast(Vector(((x0+x1)/2000,y/1000,z/1000)),Vector((-1,0,0)),2)
        print('CLR  y%d z%d rear %s front %s'%(y,z,round(b[0].x*1000) if b[0] else None,round(a[0].x*1000) if a[0] else None))
