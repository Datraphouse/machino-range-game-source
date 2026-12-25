import re,shutil,os
F=['src/anim.js','src/fp.js','src/optics3d.js','src/sights.js','pack_series2.py']
for f in F:
    b=re.sub(r'(\.\w+)$',r'.pre_mmv\1',f)
    if not os.path.exists(b): shutil.copy(f,b)
rd=lambda f: open(f,encoding='utf8',newline='').read()
def wr(f,t): open(f,'w',encoding='utf8',newline='').write(t)
a=rd(F[0]); L=re.search(r'^  mmv: \{[^\r\n]*',a,re.M).group(0)
N='''  mmv: { label: "MARKSMAN'S MOST VALUABLE — crimson DMR", base: 'rifle', bd: 1, leg: 1, lfx: 1, env: 1.1, cls: 'marksman', gcol: 0xa060ff, fcol: 0xa060ff, gcol2: 0x30e8f0, anchor: [-828, -82], lt: [-560, -50], muzzle: [0, 0], sight: [-787, 86], auto: 0, flash: 2.0, mag: 10, rate: 4, mech: 'none', parts: { Mag: 'mag', Trigger: 'trigger' }, carry: { Glow2: 'Mag', GlassTubes: 'Mag' }, groups: { Suppressor: 'upper', Barrel: 'upper', Shroud: 'upper', Rail: 'upper', Scope: 'upper', OpticGlass: 'upper', Chassis: 'lower', Receiver: 'lower', Action: 'lower', Lines: 'lower', Guard: 'lower', Trigger: 'lower', GlowCyan: 'lower', GlowAlt: 'lower', Glow2: 'lower', GlassTubes: 'lower', Stock: 'attach', Grip: 'attach', Mag: 'attach' }, hide: [] },'''
a=a.replace(L,N); wr(F[0],a)
for f in F[1:3]:
    t=rd(f); k="['mtd', 'mgj', 'mgm', 'lcf'"; assert k in t,f; t=t.replace(k,"['mmv', 'mtd', 'mgj', 'mgm', 'lcf'")
    if f==F[1]:
        k="if (FPG.mtd) Object.assign(FPG.mtd, { near: 0.03 });"; assert k in t; t=t.replace(k,k+"\nif (FPG.mmv) Object.assign(FPG.mmv, { near: 0.03, adsZ: 0.12, pipAds: 1, pip: { r: 0.0096, zoom: 4, gain: 1.7, col: 0xa060ff } });")
    wr(f,t)
t=rd(F[3]); print('style',re.findall(r"\bmmv: *'\w+'",t)); k="const STYLE = { "; assert k in t; t=t.replace(k,k+"mmv: 'scope', ",1); wr(F[3],t)
t=rd(F[4]); t=re.sub(r"(?<=[ ,{])'mmv': '[^']*', ?",'',t)
for x,y in (("GLBN = {'mtd'","GLBN = {'mmv': 'mvq.glb', 'mtd'"),("GUNS = {'mtd'","GUNS = {'mmv': 'assets_uc_mvq', 'mtd'"),("FULLRES = {'mtd'","FULLRES = {'mmv', 'mtd'")): assert x in t,x; t=t.replace(x,y)
wr(F[4],t); print('ok')
