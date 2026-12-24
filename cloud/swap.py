# swap.py plan | stage <n1> <url1> [<n2> <url2> ...]  : staged switch from the old packs to compact/packN.zip
# stage = index where every file living in the uploaded new packs points there and everything else stays put; prints the old packs nothing uses any more.
import json,os,sys,gzip
os.chdir(os.path.dirname(os.path.abspath(__file__))); I=json.load(open('vfs_index.before_compact3.json')); F=json.load(open('compact/index_final.json')); R=json.load(open('compact/rounds.json')); N=[n for n,_ in R['new']]; SZ=dict(R['new']); OLD=R['delete']
sz=lambda p: SZ[p] if p in SZ else os.path.getsize(f'pack{p}.zip')
def state(up):
    J=json.loads(json.dumps(I)); gz=set(I['gz']); fg=set(F['gz'])
    for k,s in F['files'].items():
        if s[0][0] in up and s[0][0] in N:
            J['files'][k]=s; gz.discard(k); 
            if k in fg: gz.add(k)
    J['gz']=sorted(gz); live={n for s in J['files'].values() for n,_,_ in s}; return J,[p for p in OLD if p not in live]
if sys.argv[1]=='plan':
    used=1055537841-5100787; up=set(); gone=set(); batch=[]
    for n in N:
        if used+SZ[n]>1073741824-300000: print('NO ROOM for',n); break
        used+=SZ[n]; up.add(n); batch.append(n); d=[p for p in state(up)[1] if p not in gone]
        print('up',n,'free',round((1073741824-used)/1e6,1),'then delete',d); used-=sum(sz(p) for p in d); gone|=set(d)
    print('final free',round((1073741824-used)/1e6,1),'gone',len(gone),'of',len(OLD))
else:
    a=sys.argv[2:]; U={int(a[i]):'/_blob/'+a[i+1].split('/')[-1] for i in range(0,len(a),2)}; J,free=state(set(U)); J['packs']=F['packs']; J['urls']=[U.get(i,u) for i,u in enumerate(F['urls'])]
    rd=lambda s:b''.join((lambda f:(f.seek(a),f.read(n))[1])(open((f'compact/pack{p}.zip' if p in N else f'pack{p}.zip'),'rb')) for p,a,n in s)
    g0,g1=set(I['gz']),set(J['gz']); bad=0
    for k,s in J['files'].items():
        if s!=I['files'][k]:
            x,y=rd(s),rd(I['files'][k]); bad+=(gzip.decompress(x) if k in g1 else x)!=(gzip.decompress(y) if k in g0 else y)
    assert not bad and set(J['files'])==set(I['files']); assert all('PENDING' not in J['urls'][n] for s in J['files'].values() for n,_,_ in s)
    json.dump(J,open('vfs_index.json','w')); L='C:/Users/USER/Downloads/Armor Wars Royale/cloud_upload/vfs_index.json'; json.dump(J,open(L,'w')); print('stage ok, moved files identical; unused old packs:',[(p,I['urls'][p].split('/')[-1]) for p in free])
