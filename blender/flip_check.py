# flipped-face gate: parallel rays from 14 directions; the first face hit must look back at the camera (the game culls back faces, Blender does not)
import bpy, math, sys
from mathutils import Vector
from mathutils.bvhtree import BVHTree
V=[];F=[];own=[]
for o in bpy.data.objects:
    if o.type!='MESH' or not o.data.polygons or o.hide_render: continue
    n=len(V); w=o.matrix_world; V+=[w@v.co for v in o.data.vertices]
    for f in o.data.polygons: F.append([n+i for i in f.vertices]); m=o.data.materials; own.append((o.name, m[f.material_index].name if m else '-'))
T=BVHTree.FromPolygons(V,F); lo=Vector([min(v[i] for v in V) for i in range(3)]); hi=Vector([max(v[i] for v in V) for i in range(3)]); C=(lo+hi)/2; R=(hi-lo).length/2; bad={}; tot=0; bb=0
D=[Vector(d).normalized() for d in ((0,1,0),(0,-1,0),(1,0,0),(-1,0,0),(0,0,1),(0,0,-1),(.5,1,.3),(-.5,1,.3),(.5,-1,.3),(-.5,-1,.3),(.5,1,-.4),(-.5,1,-.4),(.5,-1,-.4),(-.5,-1,-.4))]; N=130
for d in D:
    a=d.orthogonal().normalized(); b=d.cross(a)
    for i in range(N):
        for j in range(N):
            p=C+a*R*(2*i/N-1)+b*R*(2*j/N-1)-d*R*1.5; h=T.ray_cast(p,d)
            if h[0] is None: continue
            tot+=1
            if h[1].dot(d)>.05: k=own[h[2]]; bad[k]=bad.get(k,0)+1; bb+=1
print('FLIP_CHECK hits=%d flipped=%d (%.2f%%)'%(tot,bb,100*bb/max(1,tot)))
for k,n in sorted(bad.items(),key=lambda q:-q[1])[:10]: print('  FLIP',k,n)
