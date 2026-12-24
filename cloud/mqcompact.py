# mqcompact.py : rebuild each cloud pack that shrinks well with its gun models in compact form (cloud/mq.py). One new pack per old pack, same files.
# writes mqc/pack<N>.zip, mqc/plan.json {old:{new,size,oldsize}}, mqc/files.json. Every file is read back: models through mq.check, the rest byte for byte. Nothing live is touched.
import json,gzip,os,sys,zipfile
from multiprocessing import Pool
os.chdir(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0,'.'); import mq
def work(a):
    p,files,gz,N=a; R=open(f'pack{p}.zip','rb').read(); src={k:b''.join(R[o:o+l] for _,o,l in s) for k,s in files.items()}; out={}; was={}
    for k,b in src.items():
        raw=gzip.decompress(b) if k in gz else b; e=None
        if k.endswith('.glb') and not k.startswith(('rls_','machino','mx_')) and '/' not in k: e=mq.enc(raw)
        if e is not None: out[k]=(gzip.compress(e,9,mtime=0),True); was[k]=('m',raw)
        else: out[k]=(b,k in gz); was[k]=('b',raw)
    if not any(w[0]=='m' for w in was.values()): return p,None
    f=f'mqc/pack{N}.zip'
    with zipfile.ZipFile(f,'w',zipfile.ZIP_STORED) as z:
        for k,(b,_) in out.items(): z.writestr(zipfile.ZipInfo(k),b)
    Q=open(f,'rb').read(); F={}; worst=[0,0,0]
    with zipfile.ZipFile(f) as z:
        for m in z.infolist():
            h=m.header_offset; o=h+30+int.from_bytes(Q[h+26:h+28],'little')+int.from_bytes(Q[h+28:h+30],'little'); b=Q[o:o+m.file_size]; g=out[m.filename][1]; d=gzip.decompress(b) if g else b; t,raw=was[m.filename]
            if t=='m': worst=[max(x,y) for x,y in zip(worst,mq.check(raw,d))]
            else: assert d==raw
            F[m.filename]=[[N,o,m.file_size],g]
    return p,{'new':N,'size':len(Q),'old':len(R),'files':F,'worst':worst}
if __name__=='__main__':
    I=json.load(open('vfs_index.json')); assert 'PENDING' not in json.dumps(I['urls']); gz=set(I['gz']); per={}; os.makedirs('mqc',exist_ok=True)
    for k,s in I['files'].items(): assert len(s)==1; per.setdefault(s[0][0],{})[k]=s
    N0=len(I['packs']); jobs=[(p,f,{k for k in f if k in gz},N0+i) for i,(p,f) in enumerate(sorted(per.items()))]
    with Pool(4) as P: R=[r for r in P.imap_unordered(work,jobs) if r[1]]
    good={p:r for p,r in R if r['size']<r['old']*.88}; json.dump({str(p):r for p,r in R},open('mqc/plan.json','w'))
    w=[max(r['worst'][i] for _,r in R) for i in range(3)]; print('packs rebuilt',len(R),'worth swapping',len(good),'; old %.1f -> new %.1f MB'%(sum(r['old'] for r in good.values())/1e6,sum(r['size'] for r in good.values())/1e6),'; worst mm/uv/deg',[round(x,5) for x in w])
