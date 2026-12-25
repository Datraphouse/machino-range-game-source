import re,shutil,os
F=['src/anim.js','src/fp.js','src/optics3d.js','src/sights.js','pack_series2.py']
for f in F:
    b=re.sub(r'(\.\w+)$',r'.pre_otb\1',f)
    if not os.path.exists(b): shutil.copy(f,b)
rd=lambda f: open(f,encoding='utf8',newline='').read()
def wr(f,t): open(f,'w',encoding='utf8',newline='').write(t)
a=rd(F[0]); L=re.search(r'^  otb: \{[^\r\n]*',a,re.M).group(0)
N='''  otb: { label: "ONE OF THE BEST — void pump shotgun", base: 'shotgun', bd: 1, leg: 1, lfx: 1, env: 1.0, cls: 'pump', gcol: 0xa044ff, fcol: 0xb060ff, gcol2: 0x50f4f8, anchor: [-640, -110], lt: [-230, -95], muzzle: [0, 0], sight: [-525, 49], auto: 0, flash: 1.8, mag: 8, rate: 1.4, mech: 'pump', parts: { Pump: 'pump', Trigger: 'trigger' }, groups: { Barrel: 'upper', Shroud: 'upper', Rib: 'upper', Cover: 'upper', OpticGlass: 'upper', Magtube: 'lower', Collar: 'lower', Receiver: 'lower', Lower: 'lower', Trigger: 'lower', Optic: 'lower', GlowCyan: 'lower', Glow2: 'lower', Pump: 'attach', Grip: 'attach' }, hide: [] },'''
a=a.replace(L,N); wr(F[0],a)
for f in F[1:3]:
    t=rd(f); k="['irbk', 'nmg', 'mmv', 'mtd', 'mgj', 'mgm', 'lcf'"; assert k in t,f; t=t.replace(k,"['otb', 'irbk', 'nmg', 'mmv', 'mtd', 'mgj', 'mgm', 'lcf'")
    if f==F[1]:
        k="if (FPG.irbk) Object.assign(FPG.irbk, { near: 0.03 });"; assert k in t; t=t.replace(k,k+"\nif (FPG.otb) Object.assign(FPG.otb, { near: 0.03 });")
    wr(f,t)
print('style',re.findall(r"\botb: *'\w+'",rd(F[3])))
t=rd(F[4]); t=re.sub(r"(?<=[ ,{])'otb': '[^']*', ?",'',t)
for x,y in (("GLBN = {'irbk'","GLBN = {'otb': 'obq.glb', 'irbk'"),("GUNS = {'irbk'","GUNS = {'otb': 'assets_uc_obq', 'irbk'"),("FULLRES = {'irbk'","FULLRES = {'otb', 'irbk'")): assert x in t,x; t=t.replace(x,y)
wr(F[4],t); print('ok')
