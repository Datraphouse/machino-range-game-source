# python cogbright.py <assets dir> <glb> <group> "Name,Name" <gold lum target> : brighten dark brass (settled grime baked too dark) on named parts, by their own UV area
import sys,json,struct,numpy as np; from PIL import Image,ImageDraw
d,glb,grp,names,tgt=sys.argv[1:6]; tgt=float(tgt); b=open(glb,'rb').read(); n=struct.unpack('<I',b[12:16])[0]; j=json.loads(b[20:20+n]); B=b[28+n:]; A=j['accessors']; V=j['bufferViews']
def acc(i):
    a=A[i]; v=V[a['bufferView']]; t={5126:'<f4',5123:'<u2',5125:'<u4'}[a['componentType']]; k={'SCALAR':1,'VEC2':2,'VEC3':3}[a['type']]; o=v.get('byteOffset',0)+a.get('byteOffset',0); s=v.get('byteStride'); w=np.dtype(t).itemsize*k
    return np.frombuffer(B,t,a['count']*k,o).reshape(-1,k) if not s or s==w else np.stack([np.frombuffer(B,t,k,o+q*s) for q in range(a['count'])])
C=np.asarray(Image.open(f'{d}/{grp}_color.png').convert('RGB')).astype(float); O=np.asarray(Image.open(f'{d}/{grp}_orm.png').convert('RGB')).astype(float); H,W=C.shape[:2]; m=Image.new('L',(W,H)); dr=ImageDraw.Draw(m)
for q in j['nodes']:
    if q['name'] in names.split(','):
        for p in j['meshes'][q['mesh']]['primitives']:
            uv=acc(p['attributes']['TEXCOORD_0'])*[W,H]; ix=acc(p['indices']).ravel().reshape(-1,3)
            for t in ix: dr.polygon([tuple(uv[i]) for i in t],fill=255,outline=255)
M=np.asarray(m)>0; L=C.mean(2); sat=(C[...,0]-C[...,2])/(C[...,0]+1); g=M&(sat>.18); print('area',M.mean(),'brass px',g.sum(),'lum pct',np.percentile(L[g],[10,30,50,70,90]),'AO',np.percentile(O[...,0][g],[10,50,90]),'rough',np.median(O[...,1][g]),'metal',np.median(O[...,2][g]))
if tgt>0:
    dark=sat>.42; big=g&~dark if '--keep' in sys.argv else g; f=np.clip(tgt/np.maximum(L,12),1,2.6)
    k=np.clip((L-34)/30,0,1)                       # true dark grooves stay dark
    C[big]=(C*(1+(f-1)*k)[...,None])[big]; O[...,0][big]=np.maximum(O[...,0],215)[big]
    Image.fromarray(C.clip(0,255).astype('u1')).save(f'{d}/{grp}_color.png'); Image.fromarray(O.clip(0,255).astype('u1')).save(f'{d}/{grp}_orm.png'); print('saved')
