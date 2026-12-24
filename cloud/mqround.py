# mqround.py plan <used_bytes>        : rounds that fit the free space (upload -> switch index -> delete the replaced packs)
# mqround.py stage new=blob ...       : point the index at uploaded compact packs (urls filled in, every file re-read), print the old packs nothing uses any more
import json,os,sys,gzip,shutil
os.chdir(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0,'.'); P=json.load(open('mqc/plan.json')); CAP=1073741824; MARGIN=2_500_000
good={int(p):r for p,r in P.items() if r['size']<r['old']*.88}
if sys.argv[1]=='plan':
    free=CAP-int(sys.argv[2])-MARGIN; left=sorted(good,key=lambda p:good[p]['size']/good[p]['old']); n=0; R=[]
    while left:
        up=[]; s=0
        for p in list(left):
            z=good[p]['size']
            if s+z<=min(free,62_000_000) and len(up)<25: up.append(p); s+=z; left.remove(p)
        if not up: print('stuck',left); break
        o=sum(good[p]['old'] for p in up); n+=1; free+=o-s; R.append(up); print('round',n,'upload',len(up),'packs %.1f MB, then delete %.1f MB -> free %.1f MB'%(s/1e6,o/1e6,(free+MARGIN)/1e6))
    json.dump(R,open('mqc/rounds.json','w'))
else:
    I=json.load(open('vfs_index.json')); gz=set(I['gz']); byn={r['new']:(p,r) for p,r in good.items()}; todel=[]
    import hashlib; SH={hashlib.sha256(open(f'mqc/pack{n}.zip','rb').read()).hexdigest()[:10]:n for n in byn}     # argument = blob:first 10 of its sha256, matched to the pack by content
    for a in sys.argv[2:]:
        b,h=a.split(':'); assert len(b)==32 and h in SH,a; n=SH[h]; p,r=byn[n]
        while len(I['urls'])<=n: I['urls'].append(''); I['packs'].append(0)
        I['urls'][n]='/_blob/'+b; I['packs'][n]=r['size']; Q=open(f'mqc/pack{n}.zip','rb').read()
        if not os.path.exists(f'pack{n}.zip'): os.link(f'mqc/pack{n}.zip',f'pack{n}.zip')
        for k,(s,g) in r['files'].items():
            assert I['files'][k][0][0]==p,k; d=Q[s[1]:s[1]+s[2]]; assert len(d)==s[2]; g and gzip.decompress(d); I['files'][k]=[s]; gz.discard(k); g and gz.add(k)
        todel.append(p)
    I['gz']=sorted(gz); use={x[0] for s in I['files'].values() for x in s}; assert not use&set(todel); assert all(len(I['urls'][n])==39 for n in use)
    json.dump(I,open('vfs_index.json','w')); shutil.copy('vfs_index.json','C:/Users/USER/Downloads/Armor Wars Royale/cloud_upload/vfs_index.json'); print('files',len(I['files']),'; unused now:',[(p,I['urls'][p][7:]) for p in todel])
