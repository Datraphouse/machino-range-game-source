# does the seated drum touch the gun, and does it leave cleanly? triangle overlaps drum <-> rest at 0..100 % of the exit travel
import bpy, sys, bmesh
from mathutils import Vector, Matrix
from mathutils.bvhtree import BVHTree
g=sys.argv[-2]; ax={'side':Vector((0,1,0)),'down':Vector((0,0,-1))}[sys.argv[-1]]; D={'Drum','Ammo','SpinCore','GlowSeams','GlowDrum','GlowVentsDrum','GlowRingsDrum','DecalsDrum','OpticFrostDrum','Glow2Drum'}
def tree(ns,M):
    bm=bmesh.new(); own=[]
    for o in ns:
        me=o.data.copy(); me.transform(M@o.matrix_world); n=len(bm.faces); bm.from_mesh(me); own+= [o.name]*(len(bm.faces)-n)
    return BVHTree.FromBMesh(bm),own,bm
ms=[o for o in bpy.data.objects if o.type=='MESH']; R,ow,rb=tree([o for o in ms if o.name not in D],Matrix())
for d in (0,.004,.02,.05,.1,.15,.2):
    T,_,tb=tree([o for o in ms if o.name in D],Matrix.Translation(ax*d)); ov=T.overlap(R); c={}
    for a,b in ov: c.setdefault(ow[b],set()).add(b)
    rb.faces.ensure_lookup_table(); print('CLIP',g,'%3d mm'%(d*1000),{k:(len(v),[round(sum((rb.faces[i].calc_center_median()[j] for i in v))/len(v)*1000) for j in range(3)]) for k,v in c.items()})
