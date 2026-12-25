import re,shutil,os
F=['src/anim.js','src/fp.js','src/optics3d.js','src/sights.js','pack_series2.py']
for f in F:
    b=re.sub(r'(\.\w+)$',r'.pre_ptb\1',f)
    if not os.path.exists(b): shutil.copy(f,b)
rd=lambda f: open(f,encoding='utf8',newline='').read()
def wr(f,t): open(f,'w',encoding='utf8',newline='').write(t)
a=rd(F[0]); L=re.search(r'^  ptb: \{[^\r\n]*',a,re.M).group(0)
N='''  ptb: { label: "POINT BLANK — Crimson Vanguard pump shotgun", base: 'shotgun', bd: 1, leg: 1, lfx: 1, env: 0.95, cls: 'pump', gcol: 0x30f0e0, fcol: 0x30f0e0, gcol2: 0x9a50ff, gcol3: 0x30f0e0, anchor: [-536, -120], lt: [-190, -88], muzzle: [0, 0], sight: [-546, 58], auto: 0, flash: 1.8, mag: 6, rate: 1.4, mech: 'pump', carry: { Glow3: 'Pump' }, parts: { Pump: 'pump', Trigger: 'trigger' }, groups: { Slide: 'upper', Shroud: 'upper', Tube: 'upper', GlowCyan: 'upper', Receiver: 'lower', Frame: 'lower', Optic: 'lower', Pump: 'lower', Glow3: 'lower', Glow2: 'lower', OpticGlass: 'lower', Grip: 'attach', Trigger: 'attach', Stock: 'attach' }, hide: [] },'''
a=a.replace(L,N); wr(F[0],a)
for f in F[1:3]:
    t=rd(f); k="['ptl', 'pkp', 'otb', 'irbk', 'nmg', 'mmv', 'mtd', 'mgj', 'mgm', 'lcf'"; assert k in t,f; t=t.replace(k,"['ptb', 'ptl', 'pkp', 'otb', 'irbk', 'nmg', 'mmv', 'mtd', 'mgj', 'mgm', 'lcf'")
    if f==F[1]:
        k="if (FPG.ptl) Object.assign(FPG.ptl, { near: 0.03 });"; assert k in t; t=t.replace(k,k+"\nif (FPG.ptb) Object.assign(FPG.ptb, { near: 0.03 });")
    if f==F[1]:
        k="(g === 'irbk' || g === 'otb' || g === 'ptl') && o.name === 'OpticGlass'"; assert k in t; t=t.replace(k,"(g === 'irbk' || g === 'otb' || g === 'ptl' || g === 'ptb') && o.name === 'OpticGlass'")
    wr(f,t)
print('style',re.findall(r"\bptb: *'\w+'",rd(F[3])))
t=rd(F[4]); t=re.sub(r"(?<=[ ,{])'ptb': '[^']*', ?",'',t)
for x,y in (("GLBN = {'ptl'","GLBN = {'ptb': 'ptq.glb', 'ptl'"),("GUNS = {'ptl'","GUNS = {'ptb': 'assets_uc_ptq', 'ptl'"),("FULLRES = {'ptl'","FULLRES = {'ptb', 'ptl'")): assert x in t,x; t=t.replace(x,y)
wr(F[4],t); print('ok')
