import re,shutil,os
F=['src/anim.js','src/fp.js','src/optics3d.js','src/sights.js','pack_series2.py']
for f in F:
    b=re.sub(r'(\.\w+)$',r'.pre_nmg\1',f)
    if not os.path.exists(b): shutil.copy(f,b)
rd=lambda f: open(f,encoding='utf8',newline='').read()
def wr(f,t): open(f,'w',encoding='utf8',newline='').write(t)
a=rd(F[0]); L=re.search(r'^  nmg: \{[^\r\n]*',a,re.M).group(0)
N='''  nmg: { label: "NO MANS GUN — gryphon PDW", base: 'rifle', bd: 1, leg: 1, lfx: 1, env: 1.1, cls: 'smg', gcol: 0x30f0e0, fcol: 0x30f0e0, gcol2: 0xc8a868, anchor: [-424, -95], lt: [-112, -80], muzzle: [0, 0], sight: [-362, 83.8], auto: 1, flash: 1.0, mag: 36, rate: 12, mech: 'none', parts: { Mag: 'mag', Trigger: 'trigger' }, groups: { Barrel: 'upper', Rail: 'upper', Block: 'upper', Upper: 'upper', Sights: 'upper', Panel: 'lower', Nose: 'lower', Frame: 'lower', Trigger: 'lower', Rear: 'lower', GlowCyan: 'lower', Hinge: 'attach', Stock: 'attach', Grip: 'attach', Mag: 'attach' }, hide: [] },'''
a=a.replace(L,N); wr(F[0],a)
for f in F[1:3]:
    t=rd(f); k="['mmv', 'mtd', 'mgj', 'mgm', 'lcf'"; assert k in t,f; t=t.replace(k,"['nmg', 'mmv', 'mtd', 'mgj', 'mgm', 'lcf'")
    if f==F[1]:
        k="if (FPG.mtd) Object.assign(FPG.mtd, { near: 0.03 });"; assert k in t; t=t.replace(k,k+"\nif (FPG.nmg) Object.assign(FPG.nmg, { near: 0.03 });")
    wr(f,t)
t=rd(F[3]); print('style',re.findall(r"\bnmg: *'\w+'",t)); k="const STYLE = { "; assert k in t; t=t.replace(k,k+"nmg: 'irons', ",1); wr(F[3],t)
t=rd(F[4]); t=re.sub(r"(?<=[ ,{])'nmg': '[^']*', ?",'',t)
for x,y in (("GLBN = {'mmv'","GLBN = {'nmg': 'ngq.glb', 'mmv'"),("GUNS = {'mmv'","GUNS = {'nmg': 'assets_uc_ngq', 'mmv'"),("FULLRES = {'mmv'","FULLRES = {'nmg', 'mmv'")): assert x in t,x; t=t.replace(x,y)
wr(F[4],t); print('ok')
