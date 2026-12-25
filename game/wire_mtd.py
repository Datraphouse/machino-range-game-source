import re,shutil,os
F=['src/anim.js','src/fp.js','src/optics3d.js','src/sights.js','pack_series2.py']
for f in F:
    b=re.sub(r'(\.\w+)$',r'.pre_mtd\1',f)
    if not os.path.exists(b): shutil.copy(f,b)
rd=lambda f: open(f,encoding='utf8',newline='').read()
def wr(f,t): open(f,'w',encoding='utf8',newline='').write(t)
a=rd(F[0]); L=re.search(r'^  mtd: \{[^\r\n]*',a,re.M).group(0)
N='''  mtd: { label: "MARCHING TO DAETH — chrono SMG", base: 'rifle', bd: 1, leg: 1, lfx: 1, env: 1.15, cls: 'smg', gcol: 0x30f0e0, fcol: 0x30f0e0, gcol2: 0xc8a050, anchor: [-350, -60], lt: [-155, -95], muzzle: [0, 0], sight: [-295, 65], auto: 1, flash: 0.9, mag: 40, rate: 13, mech: 'none', parts: { Mag: 'mag', Trigger: 'trigger' }, carry: { Glow2: 'Mag', GlassTubes: 'Mag' }, groups: { Muzzle: 'upper', Block: 'upper', Upper: 'upper', Sights: 'upper', Torch: 'upper', Works: 'upper', Receiver: 'lower', Plate: 'lower', Guard: 'lower', Trigger: 'lower', Grip: 'lower', Foregrip: 'lower', GlowCyan: 'lower', Glow2: 'lower', GlassTubes: 'lower', Mag: 'attach', Stock: 'attach' }, hide: [] },'''
a=a.replace(L,N); wr(F[0],a)
for f in F[1:3]:
    t=rd(f); k="['mgj', 'mgm', 'lcf'"; assert k in t,f; t=t.replace(k,"['mtd', 'mgj', 'mgm', 'lcf'")
    if f==F[1]:
        k="if (FPG.mgj) Object.assign(FPG.mgj, { near: 0.03 });"; assert k in t; t=t.replace(k,k+"\nif (FPG.mtd) Object.assign(FPG.mtd, { near: 0.03 });")
    wr(f,t)
t=rd(F[3]); print('style',re.findall(r"\bmtd: *'\w+'",t)); k="const STYLE = { "; assert k in t; t=t.replace(k,k+"mtd: 'irons', ",1); wr(F[3],t)
t=rd(F[4]); t=re.sub(r"(?<=[ ,{])'mtd': '[^']*', ?",'',t)
for x,y in (("GLBN = {'mgj'","GLBN = {'mtd': 'mdq.glb', 'mgj'"),("GUNS = {'mgj'","GUNS = {'mtd': 'assets_uc_mdq', 'mgj'"),("FULLRES = {'mgj'","FULLRES = {'mtd', 'mgj'")): assert x in t,x; t=t.replace(x,y)
wr(F[4],t); print('ok')
