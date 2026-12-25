import re,shutil,os
F=['src/anim.js','src/fp.js','src/optics3d.js','src/sights.js','pack_series2.py']
for f in F:
    b=re.sub(r'(\.\w+)$',r'.pre_mgj\1',f)
    if not os.path.exists(b): shutil.copy(f,b)
rd=lambda f: open(f,encoding='utf8',newline='').read()
def wr(f,t): open(f,'w',encoding='utf8',newline='').write(t)
a=rd(F[0]); L=re.search(r'^  mgj: \{[^\r\n]*',a,re.M).group(0)
N='''  mgj: { label: "MAGNETIC JOY — drum pump shotgun", base: 'rifle', bd: 1, leg: 1, lfx: 1, env: 1.0, cls: 'pump', gcol: 0x30f0e0, fcol: 0x30f0e0, gcol2: 0xd8a890, anchor: [-718, -88], lt: [-280, -62], muzzle: [0, 0], sight: [-617, 55], auto: 0, flash: 1.6, mag: 20, rate: 2, mech: 'pump', parts: { Pump: 'pump', Drum: 'mag', Trigger: 'trigger' }, pumpT: 0.075, magW: 0.15, magH: 0.16, groups: { Brake: 'upper', Barrel: 'upper', Receiver: 'upper', Shell: 'upper', Sights: 'upper', Pump: 'lower', Drum: 'lower', Mount: 'lower', Grip: 'lower', Guard: 'lower', Trigger: 'lower', GlowCyan: 'lower', Glow2: 'lower', Stock: 'attach', Cheek: 'attach' }, hide: [] },'''
a=a.replace(L,N); wr(F[0],a)
for f in F[1:3]:
    t=rd(f); k="['mgm', 'lcf'"; assert k in t,f; t=t.replace(k,"['mgj', 'mgm', 'lcf'")
    if f==F[1]:
        k="mgj: ['shotgun', 'pump', 0]"; assert k in t; t=t.replace(k,"mgj: ['rifle', 'pump', 0]")
        k="if (FPG.lcf) Object.assign(FPG.lcf, { near: 0.03 });"; assert k in t; t=t.replace(k,k+"\nif (FPG.mgj) Object.assign(FPG.mgj, { near: 0.03 });")
    wr(f,t)
t=rd(F[3]); print('style',re.findall(r"\bmgj: *'\w+'",t)); k="const STYLE = { "; assert k in t; t=t.replace(k,k+"mgj: 'irons', ",1); wr(F[3],t)
t=rd(F[4]); t=re.sub(r"(?<=[ ,{])'mgj': '[^']*', ?",'',t)
for x,y in (("GLBN = {'mgm'","GLBN = {'mgj': 'mjq.glb', 'mgm'"),("GUNS = {'mgm'","GUNS = {'mgj': 'assets_uc_mjq', 'mgm'"),("FULLRES = {'mgm'","FULLRES = {'mgj', 'mgm'")): assert x in t,x; t=t.replace(x,y)
wr(F[4],t); print('ok')
