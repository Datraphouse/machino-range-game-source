# uvsame.py id assets_dir group,.. : UVs + positions of the NOT re-baked groups must equal the old GLB (their old textures are kept)
import sys,json,struct,re,numpy as np
g,d,baked=sys.argv[1],sys.argv[2],sys.argv[3].split(',')
def rd(p):
    b=open(p,'rb').read(); n=struct.unpack('<I',b[12:16])[0]; j=json.loads(b[20:20+n]); o=20+n+8; R={}
    for x in j['nodes']:
        if 'mesh' not in x: continue
        q=j['meshes'][x['mesh']]['primitives'][0]; A=[]
        for k,c in (('POSITION',3),('TEXCOORD_0',2)):
            if k not in q['attributes']: A.append(None); continue
            a=j['accessors'][q['attributes'][k]]; v=j['bufferViews'][a['bufferView']]; s=o+v.get('byteOffset',0)+a.get('byteOffset',0); A.append(np.frombuffer(b[s:s+a['count']*4*c],'<f4').reshape(-1,c))
        R[x['name']]=A
    return R
src=open(f'../blender/build_{g}.py',encoding='utf8').read(); i=src.index('GROUPS = {'); G=eval(src[i+9:src.index('}',i)+1]); N=rd(f'{d}/{g}.glb'); O=rd(f'pre_rdrum/{g}/{g}.glb'); bad=0
for k,ns in G.items():
    if k in baked: continue
    for n in ns:
        if n not in N or n.startswith(('Decal','Glow')): continue
        a,b=N[n],O.get(n); ok=b is not None and a[0].shape==b[0].shape and a[1].shape==b[1].shape and np.abs(a[1]-b[1]).max()<1e-4
        if not ok: bad+=1; print('  DIFF',n,a[0].shape,b and b[0].shape, b is not None and a[1].shape==b[1].shape and float(np.abs(a[1]-b[1]).max()))
print(g,'UV mismatch parts:',bad)
