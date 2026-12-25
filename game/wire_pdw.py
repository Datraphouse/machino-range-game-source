import re,shutil,os
F=['src/anim.js','src/fp.js','src/optics3d.js','src/sights.js','pack_series2.py']
for f in F:
    b=re.sub(r'(\.\w+)$',r'.pre_pdw\1',f)
    if not os.path.exists(b): shutil.copy(f,b)
rd=lambda f: open(f,encoding='utf8',newline='').read()
def wr(f,t): open(f,'w',encoding='utf8',newline='').write(t)
a=rd(F[0]); L=re.search(r'^  pdw: \{[^\r\n]*',a,re.M).group(0)
N='''  pdw: { label: "PORTABLE DEFENSE WEAPON — plasma core pistol", base: 'pistol', bd: 1, leg: 1, lfx: 1, env: 0.95, cls: 'hcannon', ltf: [-0.0004, 0.2701, -0.0491], pistolClass: 1, gcol: 0xa860ff, fcol: 0xb070ff, gcol2: 0x60ff90, gcol3: 0xb888ff, shell: 0x9a70f0, anchor: [-262, -92], muzzle: [0, 0], sight: [-272, 33], auto: 0, flash: 1.0, mag: 14, rate: 4, mech: 'none', parts: { Trigger: 'trigger' }, groups: { Shroud: 'upper', Barrel: 'upper', Rail: 'upper', GlowCyan: 'upper', Glow3: 'upper', Receiver: 'lower', Core: 'lower', Glow2: 'lower', GlassTubes: 'lower', Frame: 'attach', Grip: 'attach', Trigger: 'attach' }, hide: [] },'''
a=a.replace(L,N); wr(F[0],a)
for f in F[1:3]:
    t=rd(f); k="['ptb', 'ptl', 'pkp', 'otb', 'irbk', 'nmg', 'mmv', 'mtd', 'mgj', 'mgm', 'lcf'"; assert k in t,f; t=t.replace(k,"['pdw', 'ptb', 'ptl', 'pkp', 'otb', 'irbk', 'nmg', 'mmv', 'mtd', 'mgj', 'mgm', 'lcf'")
    if f==F[1]:
        k="if (FPG.ptb) Object.assign(FPG.ptb, { near: 0.03 });"; assert k in t; t=t.replace(k,k+"\nif (FPG.pdw) Object.assign(FPG.pdw, { near: 0.03 });")
    wr(f,t)
print('style',re.findall(r"\bpdw: *'\w+'",rd(F[3])))
t=rd(F[4]); t=re.sub(r"(?<=[ ,{])'pdw': '[^']*', ?",'',t)
for x,y in (("GLBN = {'ptb'","GLBN = {'pdw': 'pdq.glb', 'ptb'"),("GUNS = {'ptb'","GUNS = {'pdw': 'assets_uc_pdq', 'ptb'"),("FULLRES = {'ptb'","FULLRES = {'pdw', 'ptb'")): assert x in t,x; t=t.replace(x,y)
wr(F[4],t); print('ok')
