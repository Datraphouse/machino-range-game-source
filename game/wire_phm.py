import re,shutil,os
F=['src/anim.js','src/fp.js','src/optics3d.js','src/sights.js','pack_series2.py']
for f in F:
    b=re.sub(r'(\.\w+)$',r'.pre_phm\1',f)
    if not os.path.exists(b): shutil.copy(f,b)
rd=lambda f: open(f,encoding='utf8',newline='').read()
def wr(f,t): open(f,'w',encoding='utf8',newline='').write(t)
a=rd(F[0]); L=re.search(r'^  phm: \{[^\r\n]*',a,re.M).group(0); print(L[:200])
N='''  phm: { label: "PREMUIM HAMMER — Solaris-G7 hand cannon", base: 'pistol', bd: 1, leg: 1, lfx: 1, env: 0.85, cls: 'hcannon', ltf: [-0.0004, 0.2701, -0.0491], pistolClass: 1, gcol: 0xa040ff, fcol: 0xb060ff, gcol2: 0xb050ff, steady2: 1, anchor: [-494.5, -32.0], muzzle: [-14, 0], sight: [-441, 66.6], auto: 0, flash: 1.6, mag: 6, rate: 2, mech: 'revolver', chambers: 8, parts: { Cylinder: 'cylinder', Trigger: 'trigger' }, carry: { Glow2: 'Cylinder' }, groups: { Shroud: 'upper', Rib: 'upper', Cheek: 'upper', Lower: 'lower', Coil: 'lower', Frame: 'lower', GlowCyan: 'lower', Cylinder: 'attach', Trigger: 'attach', Grip: 'attach', Glow2: 'attach' }, hide: [] },'''
wr(F[0],a.replace(L,N))
t=rd(F[1]); k="if (FPG.prd) Object.assign(FPG.prd, { near: 0.03, scope: 0 });"; assert k in t
if 'FPG.phm)' not in t: t=t.replace(k,k+"\nif (FPG.phm) Object.assign(FPG.phm, { near: 0.03 });")
wr(F[1],t); print('style',re.findall(r"\bphm: *'\w+'",rd(F[3])), 'carry use', a.count('.carry'), 'steady2', a.count('steady2)'))
t=rd(F[4]); t=re.sub(r"(?<=[ ,{])'phm': '[^']*', ?",'',t); t=t.replace("'phm', ",'')
for x,y in (("GLBN = {'prd'","GLBN = {'phm': 'phq.glb', 'prd'"),("GUNS = {'prd'","GUNS = {'phm': 'assets_uc_phq', 'prd'"),("FULLRES = {'prd'","FULLRES = {'phm', 'prd'")): assert x in t,x; t=t.replace(x,y)
wr(F[4],t); print('ok')
