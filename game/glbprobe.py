# python glbprobe.py buildid part...  : biggest faces of a part: normal error, baked colour / ORM / normal-map value
import sys,json,struct,numpy as np
from PIL import Image
A=f'assets_uc_{sys.argv[1]}/'; b=open(A+sys.argv[1]+'.glb','rb').read(); n=struct.unpack('<I',b[12:16])[0]; J=json.loads(b[20:20+n]); D=b[28+n:]
def acc(i):
    a=J['accessors'][i]; v=J['bufferViews'][a['bufferView']]; T={5126:'<f4',5123:'<u2',5125:'<u4'}[a['componentType']]; k={'SCALAR':1,'VEC2':2,'VEC3':3,'VEC4':4}[a['type']]
    return np.frombuffer(D,T,a['count']*k,v.get('byteOffset',0)+a.get('byteOffset',0)).reshape(-1,k)
G=[g for g in ('upper','lower','attach')]; IM={}
for nd in J['nodes']:
    if nd.get('name') not in sys.argv[2:] or 'mesh' not in nd: continue
    pr=J['meshes'][nd['mesh']]['primitives'][0]; at=pr['attributes']; P,N,U=[acc(at[k]).astype(float) for k in ('POSITION','NORMAL','TEXCOORD_0')]; I=acc(pr['indices'])[:,0].reshape(-1,3); g=J['materials'][pr['material']]['name']; g=next((q for q in G if q in g.lower()),'upper')
    for k in ('color','orm','normal'):
        if (g,k) not in IM: IM[g,k]=np.asarray(Image.open(A+g+'_'+k+'.png').convert('RGB'))
    e=np.cross(P[I[:,1]]-P[I[:,0]],P[I[:,2]]-P[I[:,0]]); a=np.linalg.norm(e,axis=1); e/=a[:,None]+1e-12; dv=np.degrees(np.arccos(np.clip((N[I]*e[:,None]).sum(2),-1,1))).max(1); print(nd['name'],g,'tris',len(I),'area-weighted normal error %.1f deg'%((dv*a).sum()/a.sum()))
    for i in np.argsort(-a)[:7]:
        w=np.random.dirichlet([1,1,1],60); uv=w@U[I[i]]; s=IM[g,'color'].shape[0]; x=(uv[:,0]%1*(s-1)).astype(int); y=(uv[:,1]%1*(s-1)).astype(int); print('  area %5.0f'%(a[i]*5e5),e[i].round(2),'err',dv[i].round(1),*[np.median(IM[g,k][y,x],0).astype(int).tolist() for k in ('color','orm','normal')])
