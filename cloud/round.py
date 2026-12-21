# round.py <lastnew> id=blob ... : fill in the uploaded blob ids, move the live index as far as the uploaded compact packs allow, list old packs nothing uses any more
import json,os,sys,shutil
R=json.load(open('compact/rounds.json')); F=json.load(open('compact/index_final.json')); I=json.load(open('vfs_index.json')); N0=116
S=json.load(open('compact/state.json')) if os.path.exists('compact/state.json') else {}
for a in sys.argv[1:]: n,b=a.split('='); S[n]='/_blob/'+b
json.dump(S,open('compact/state.json','w'))
while len(I['urls'])<len(F['urls']): i=len(I['urls']); I['urls'].append(''); I['packs'].append(F['packs'][i])
for n,u in S.items(): I['urls'][int(n)]=u
gz=set(I['gz']); fz=set(F['gz'])
for k,s in F['files'].items():
    n=s[0][0]
    if n<N0 or str(n) in S:
        I['files'][k]=s; gz.discard(k); 
        if k in fz: gz.add(k)
I['gz']=sorted(gz); json.dump(I,open('vfs_index.json','w')); shutil.copy('vfs_index.json','C:/Users/USER/Downloads/Armor Wars Royale/cloud_upload/vfs_index.json')
use={x[0] for s in I['files'].values() for x in s}; assert all(I['urls'][n].startswith('/_blob/') for n in use)
for n in S: 
    if not os.path.exists(f'pack{n}.zip'): os.link(f'compact/pack{n}.zip',f'pack{n}.zip')
print('files',len(I['files']),'free to delete:'); [print(p,I['urls'][p][7:]) for p in R['delete'] if p not in use]
