# mq.py : compact form of a gun GLB for the cloud copy (the .glb files on disk stay as they are; game/src/mq.js turns it back into a normal GLB at load).
#   positions 16 bit on one grid per part, uvs 16 bit, normals 12+12 bit octahedral, indices as distance from the newest vertex; all delta coded and split into byte planes so gzip bites.
# enc(glb bytes) -> bytes, or None when the file has anything unusual in it.   python mq.py gun... prints sizes and the worst error after a round trip
import json,struct,sys,gzip,numpy as np
NB=12
def parse(b):
    n=struct.unpack('<I',b[12:16])[0]; return json.loads(b[20:20+n]),b[28+n:]
def arr(J,D,i):
    a=J['accessors'][i]; v=J['bufferViews'][a['bufferView']]; c={'SCALAR':1,'VEC2':2,'VEC3':3}[a['type']]
    if v.get('byteStride') or 'sparse' in a: raise ValueError
    return np.frombuffer(D,{5126:'<f4',5123:'<u2',5125:'<u4'}[a['componentType']],a['count']*c,v.get('byteOffset',0)+a.get('byteOffset',0)).reshape(-1,c)
zz=lambda d:((d<<1)^(d>>31)).astype(np.uint32)
def planes(u,k): return b''.join(((u>>(8*i))&255).astype(np.uint8).tobytes() for i in range(k))
def oct_(n):
    s=np.abs(n).sum(1,keepdims=True); s[s==0]=1; p=n/s; q=p[:,:2].copy(); m=p[:,2]<0; sg=np.where(q>=0,1.,-1.); q[m]=((1-np.abs(p[:,1::-1]))*sg)[m]; return np.round((q*.5+.5)*(2**NB-1)).astype(np.int32)
def enc(b):
    try:
        J,D=parse(b)
        if J.get('images') or J.get('skins') or J.get('animations'): return None
        kind={}
        for m in J['meshes']:
            for p in m['primitives']:
                if set(p['attributes'])-{'POSITION','NORMAL','TEXCOORD_0'} or 'indices' not in p or p.get('targets'): return None
                for k,i in list(p['attributes'].items())+[('I',p['indices'])]: kind[i]=k
        if len(kind)!=len(J['accessors']): return None
        S=[]; M=[]
        for i in range(len(J['accessors'])):
            k=kind[i]; x=arr(J,D,i)
            if k=='I':
                x=x[:,0].astype(np.int64); hw=np.concatenate([[0],np.maximum.accumulate(x)[:-1]+1]); d=(hw-x).astype(np.int32); w=4 if len(x) and zz(d).max()>>16 else 2; S.append(planes(zz(d),w)); M.append([0,w]); continue
            if not np.isfinite(x).all(): return None
            if k=='NORMAL':
                l=np.linalg.norm(x,axis=1)
                if (abs(l-1)>.01).any(): return None
                q=oct_(x.astype(np.float64)); M.append([2])
            else:
                x=x.astype(np.float64); lo=x.min(0); r=(x.max(0)-lo); st=np.full(x.shape[1],max(r.max(),1e-9)/65535) if k=='POSITION' else np.maximum(r,1e-9)/65535
                q=np.round((x-lo)/st).astype(np.int32); M.append([1,lo.tolist(),st.tolist()])
            d=np.diff(q,axis=0,prepend=0)
            d=((d+32768)%65536-32768).astype(np.int32)
            for c in range(q.shape[1]): S.append(planes(zz(d[:,c])&0xffff,2))
        for a in J['accessors']: a.pop('bufferView',None); a.pop('byteOffset',None)
        J.pop('bufferViews'); J.pop('buffers'); h=json.dumps({'j':J,'m':M},separators=(',',':')).encode(); return b'MQ1\0'+struct.pack('<I',len(h))+h+b''.join(S)
    except (KeyError,ValueError): return None
def dec(b):
    n=struct.unpack('<I',b[4:8])[0]; H=json.loads(b[8:8+n]); J=H['j']; o=8+n; B=np.frombuffer(b,np.uint8); out=[]
    def rd(k,cnt):
        nonlocal o; u=np.zeros(cnt,np.uint32)
        for i in range(k): u|=B[o:o+cnt].astype(np.uint32)<<np.uint32(8*i); o+=cnt
        return (u>>1).astype(np.int64)^-(u&1).astype(np.int64)
    for a,m in zip(J['accessors'],H['m']):
        c=a['count']
        if m[0]==0:
            d=rd(m[1],c); x=np.empty(c,np.int64); hw=0
            for i,v in enumerate(d.tolist()): t=hw-v; x[i]=t; hw=t+1 if t>=hw else hw
            out.append(x); continue
        q=np.stack([np.cumsum(rd(2,c))&65535 for _ in range(2 if m[0]==2 or a['type']=='VEC2' else 3)],1)
        if m[0]==1: out.append((q*np.array(m[2])+np.array(m[1])).astype('<f4')); continue
        f=q/(2**NB-1)*2-1; z=1-abs(f).sum(1); t=np.maximum(-z,0)[:,None]; f=f-np.where(f>=0,t,-t); v=np.concatenate([f,z[:,None]],1); out.append((v/np.linalg.norm(v,axis=1,keepdims=True)).astype('<f4'))
    return J,out
def check(b,e):     # worst position error mm, uv error, normal error deg; indices must be identical
    J,D=parse(b); K,O=dec(e); kind={}; E=[0,0,0]
    for m in J['meshes']:
        for p in m['primitives']:
            for k,i in list(p['attributes'].items())+[('I',p['indices'])]:
                x=arr(J,D,i); y=O[i]
                if k=='I': assert (x[:,0]==y).all(); continue
                if k=='NORMAL': E[2]=max(E[2],float(np.degrees(2*np.arcsin(np.minimum(1,np.linalg.norm(x-y,axis=1)/2))).max())); continue
                j=0 if k=='POSITION' else 1; E[j]=max(E[j],float(abs(x-y).max())*(1000 if j==0 else 1))
    return E
if __name__=='__main__':
    A=C=0
    for g in sys.argv[1:]:
        b=open(f'../game/dist/anim/{g}.glb','rb').read(); e=enc(b)
        if e is None: print(g,'left as is'); continue
        z0,z1=len(gzip.compress(b,9)),len(gzip.compress(e,9)); A+=z0; C+=z1; E=check(b,e); print(g,'%.2f -> %.2f MB'%(z0/1e6,z1/1e6),'worst: %.4f mm, uv %.6f, normal %.3f deg'%tuple(E))
    print('total %.1f -> %.1f MB'%(A/1e6,C/1e6))
