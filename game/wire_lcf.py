import re,shutil,os
F=['src/anim.js','src/fp.js','src/optics3d.js','src/sights.js','pack_series2.py']
for f in F:
    b=re.sub(r'(\.\w+)$',r'.pre_lcf\1',f)
    if not os.path.exists(b): shutil.copy(f,b)
rd=lambda f: open(f,encoding='utf8',newline='').read()
def wr(f,t): open(f,'w',encoding='utf8',newline='').write(t)
a=rd(F[0]); L=re.search(r'^  lcf: \{[^\r\n]*',a,re.M).group(0)
N='''  lcf: { label: "LUCIFER — arc-core crimson energy auto rifle", base: 'rifle', bd: 1, leg: 1, lfx: 1, env: 1.0, cls: 'ar', gcol: 0xc060ff, fcol: 0xc060ff, gcol2: 0x5a90e0, anchor: [-660, -90], lt: [-255, -72], muzzle: [2, 0], sight: [-579, 112], auto: 0.08, flash: 0.4, mag: 36, rate: 0.08, mech: 'none', parts: { Trigger: 'trigger', Mag: 'mag' }, groups: { Barrel: 'upper', Collar: 'upper', Tube: 'upper', Cover: 'upper', Fore: 'upper', Sight: 'upper', GlowCyan: 'upper', Glow2: 'upper', Receiver: 'lower', Frame: 'lower', Trigger: 'lower', Rear: 'lower', Plates: 'attach', Mag: 'attach' }, hide: [] },'''
a=a.replace(L,N); wr(F[0],a); print('tier',re.findall(r"\blcf: *'\w+'",a))
for f in F[1:3]:
    t=rd(f); k="['lhu', 'lbs', 'lkc'"; print(f,k in t, "'lcf'" in t, t.count('lcf')); 
    if k in t: t=t.replace(k,"['lcf', 'lhu', 'lbs', 'lkc'",1)
    if f==F[1]: k="if (FPG.lkc) Object"; assert k in t; t=t.replace(k,"if (FPG.lcf) Object.assign(FPG.lcf, { near: 0.03 });\n"+k,1)
    wr(f,t)
t=rd(F[3]); print('style',re.findall(r"\blcf: *'\w+'",t)); t=t.replace("STYLE = { lhu: 'irons'","STYLE = { lcf: 'irons', lhu: 'irons'",1); wr(F[3],t)
t=rd(F[4]); print(re.findall(r"'lcf': '[^']*'",t)); t=re.sub(r"(?<=[ ,{])'lcf': '[^']*', ?",'',t)
for x,y in (("GLBN = {'lhu'","GLBN = {'lcf': 'lcq.glb', 'lhu'"),("GUNS = {'lhu'","GUNS = {'lcf': 'assets_uc_lcq', 'lhu'"),("FULLRES = {'lhu'","FULLRES = {'lcf', 'lhu'")): assert x in t,x; t=t.replace(x,y)
wr(F[4],t); print('ok')
