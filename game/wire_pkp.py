import re,shutil,os
F=['src/anim.js','src/fp.js','src/optics3d.js','src/sights.js','pack_series2.py']
for f in F:
    b=re.sub(r'(\.\w+)$',r'.pre_pkp\1',f)
    if not os.path.exists(b): shutil.copy(f,b)
rd=lambda f: open(f,encoding='utf8',newline='').read()
def wr(f,t): open(f,'w',encoding='utf8',newline='').write(t)
a=rd(F[0]); L=re.search(r'^  pkp: \{[^\r\n]*',a,re.M).group(0)
N='''  pkp: { label: "PACKIN PISTUL — winged energy pistol", base: 'pistol', pistolClass: 1, bd: 1, leg: 1, lfx: 1, env: 1.0, cls: 'hcannon', ltf: [-0.0004, 0.2701, -0.0491], gcol: 0x30f0e0, fcol: 0x30f0e0, anchor: [-235, -85], muzzle: [0, 0], sight: [-268, 47], auto: 0, flash: .9, mag: 12, rate: 3, mech: 'none', parts: { Trigger: 'trigger' }, groups: { Muzzle: 'upper', Collar: 'upper', Slide: 'upper', Pods: 'upper', Shell: 'lower', Plate: 'lower', GlowCyan: 'lower', Frame: 'attach', Trigger: 'attach', Grip: 'attach' }, hide: [] },'''
a=a.replace(L,N); wr(F[0],a)
for f in F[1:3]:
    t=rd(f); k="['otb', 'irbk', 'nmg', 'mmv', 'mtd', 'mgj', 'mgm', 'lcf'"; assert k in t,f; t=t.replace(k,"['pkp', 'otb', 'irbk', 'nmg', 'mmv', 'mtd', 'mgj', 'mgm', 'lcf'")
    if f==F[1]:
        k="if (FPG.otb) Object.assign(FPG.otb, { near: 0.03 });"; assert k in t; t=t.replace(k,k+"\nif (FPG.pkp) Object.assign(FPG.pkp, { near: 0.03 });")
    wr(f,t)
print('style',re.findall(r"\bpkp: *'\w+'",rd(F[3])))
t=rd(F[4]); t=re.sub(r"(?<=[ ,{])'pkp': '[^']*', ?",'',t)
for x,y in (("GLBN = {'otb'","GLBN = {'pkp': 'ppq.glb', 'otb'"),("GUNS = {'otb'","GUNS = {'pkp': 'assets_uc_ppq', 'otb'"),("FULLRES = {'otb'","FULLRES = {'pkp', 'otb'")): assert x in t,x; t=t.replace(x,y)
wr(F[4],t); print('ok')
