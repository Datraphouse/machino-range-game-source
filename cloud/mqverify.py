# every file the live index names, decoded and compared with the local game (gun models within the compact limits, the rest byte for byte)
import json,gzip,os,sys; from multiprocessing import Pool
os.chdir(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0,'.'); import mq; D='../game/dist/anim/'
def f(a):
    p,fs=a; Q=open(f'pack{p}.zip','rb').read(); r=[0,0,[],[]]
    for k,s,g in fs:
        b=b''.join(Q[o:o+l] for _,o,l in s); b=gzip.decompress(b) if g else b
        if not os.path.exists(D+k): r[3].append(k); continue
        x=open(D+k,'rb').read()
        if b[:4]==b'MQ1\0':
            r[1]+=1
            if mq.check(x,b)[0]>.02: r[2].append(k)
        elif b==x: r[0]+=1
        else: r[2].append(k)
    return r
if __name__=='__main__':
    I=json.load(open('vfs_index.json')); gz=set(I['gz']); P={}
    for k,s in I['files'].items(): P.setdefault(s[0][0],[]).append((k,s,k in gz))
    with Pool(4) as q: R=q.map(f,sorted(P.items()),chunksize=2)
    print('packs',len(P),'identical',sum(r[0] for r in R),'compact models ok',sum(r[1] for r in R),'WRONG',sum((r[2] for r in R),[])[:20],'not in local',sum((r[3] for r in R),[])[:20])
