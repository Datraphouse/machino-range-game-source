import json,glob,collections,statistics as st,os,sys
J=[json.load(open(f)) for f in sorted(glob.glob(sys.argv[1]+'/*.json'))]
print('files',len(J))
rig=[j for j in J if j['bones']]
print('with armature',len(rig),[os.path.basename(j['file']) for j in rig])
pn=collections.Counter()
for j in J:
  for p in j['parts']: pn[p['name'].split('.')[0]]+=1
print('part names',pn.most_common(45))
bn=collections.Counter(b['name'] for j in rig for b in j['bones'])
print('bone names',bn.most_common(40))
print('actions',[(os.path.basename(j['file']),[a['name'] for a in j['actions']][:6]) for j in J if j['actions']][:20])
print('constraints',collections.Counter(c[1] for j in J for c in j.get('constraints',[])))
print('drivers',sum(j['drivers'] for j in J))
# per-gun ratios along -Y bore
rows=[]
for j in J:
  if 'dims' not in j: continue
  P={p['name'].split('.')[0]:p for p in j['parts']}
  ymin,ymax=j['bbox_min'][1],j['bbox_max'][1]; L=ymax-ymin; H=j['dims'][2]; W=j['dims'][0]
  g=lambda n,k,i: P[n][k][i] if n in P else None
  bar=P.get('Barrel'); 
  r=dict(name=os.path.basename(j['file'])[:-6],rar=j['rarity'],L=L,H=H,W=W,tris=j['tris'],axis=j['long_axis'],
    muzzle=-ymin, stock=ymax, barrel=(bar['max'][1]-bar['min'][1])/L if bar else None,
    sight_z=g('Sights','max',2), mag_z=g('Magazine','min',2), mag_y=(P['Magazine']['min'][1]+P['Magazine']['max'][1])/2 if 'Magazine' in P else None)
  rows.append(r)
json.dump(rows,open(sys.argv[1]+'/../rows.json','w'),indent=0)
for r in rows: print(r['rar'][:3],r['name'][:26].ljust(26),r['axis'],'L%.3f H%.3f W%.3f'%(r['L'],r['H'],r['W']),'muz%.3f stk%.3f'%(r['muzzle'],r['stock']),'bar',None if r['barrel'] is None else round(r['barrel'],2),'sz',r['sight_z'] and round(r['sight_z'],3),'mz',r['mag_z'] and round(r['mag_z'],3),'my',r['mag_y'] and round(r['mag_y'],3),r['tris'])
