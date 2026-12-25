import re,shutil,os
F=['src/anim.js','src/fp.js','src/optics3d.js','src/sights.js','pack_series2.py']
for f in F:
    b=re.sub(r'(\.\w+)$',r'.pre_ptl\1',f)
    if not os.path.exists(b): shutil.copy(f,b)
rd=lambda f: open(f,encoding='utf8',newline='').read()
def wr(f,t): open(f,'w',encoding='utf8',newline='').write(t)
a=rd(F[0]); L=re.search(r'^  ptl: \{[^\r\n]*',a,re.M).group(0)
N='''  ptl: { label: "PLATINUM LASER — Voidstrider bullpup laser", base: 'rifle', bd: 1, leg: 1, lfx: 1, env: 1.0, cls: 'ar', gcol: 0xb060ff, fcol: 0xb060ff, gcol2: 0x50f4f8, gcol3: 0xc070ff, shell: 0xb890ff, shellA: 0.22, anchor: [-655, -215], lt: [-330, -135], muzzle: [0, 0], sight: [-655, 83], auto: 1, flash: 1.6, mag: 30, rate: 9, mech: 'none', carry: { GlassTubes: 'Magazine', Glow3: 'Magazine' }, parts: { Magazine: 'mag', Trigger: 'trigger' }, groups: { Front: 'upper', Nose: 'upper', Barrel: 'upper', Torch: 'upper', Frame: 'upper', Receiver: 'lower', Cables: 'lower', Stock: 'lower', Optic: 'lower', GlowCyan: 'lower', Glow2: 'lower', OpticGlass: 'lower', Magazine: 'attach', Grip: 'attach', Trigger: 'attach', GlassTubes: 'attach', Glow3: 'attach' }, hide: [] },'''
a=a.replace(L,N); wr(F[0],a)
for f in F[1:3]:
    t=rd(f); k="['pkp', 'otb', 'irbk', 'nmg', 'mmv', 'mtd', 'mgj', 'mgm', 'lcf'"; assert k in t,f; t=t.replace(k,"['ptl', 'pkp', 'otb', 'irbk', 'nmg', 'mmv', 'mtd', 'mgj', 'mgm', 'lcf'")
    if f==F[1]:
        k="if (FPG.pkp) Object.assign(FPG.pkp, { near: 0.03 });"; assert k in t; t=t.replace(k,k+"\nif (FPG.ptl) Object.assign(FPG.ptl, { near: 0.03 });")
    if f==F[1]:
        k="(g === 'irbk' || g === 'otb') && o.name === 'OpticGlass'"; assert k in t; t=t.replace(k,"(g === 'irbk' || g === 'otb' || g === 'ptl') && o.name === 'OpticGlass'")
    wr(f,t)
print('style',re.findall(r"\bptl: *'\w+'",rd(F[3])))
t=rd(F[4]); t=re.sub(r"(?<=[ ,{])'ptl': '[^']*', ?",'',t)
for x,y in (("GLBN = {'pkp'","GLBN = {'ptl': 'plq.glb', 'pkp'"),("GUNS = {'pkp'","GUNS = {'ptl': 'assets_uc_plq', 'pkp'"),("FULLRES = {'pkp'","FULLRES = {'ptl', 'pkp'")): assert x in t,x; t=t.replace(x,y)
wr(F[4],t); print('ok')
