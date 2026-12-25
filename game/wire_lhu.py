import re,shutil,os
F=['src/anim.js','src/fp.js','src/optics3d.js','src/sights.js','pack_series2.py']
for f in F:
    b=re.sub(r'(\.\w+)$',r'.pre_lhu\1',f)
    if not os.path.exists(b): shutil.copy(f,b)
rd=lambda f: open(f,encoding='utf8',newline='').read()
def wr(f,t): open(f,'w',encoding='utf8',newline='').write(t)
a=rd(F[0]); L=re.search(r'^  lhu: \{[^\r\n]*',a,re.M).group(0)
N='''  lhu: { label: "LIL HUSTLA — candy-blue lowrider pistol", base: 'pistol', bd: 1, leg: 1, lfx: 1, env: 1.0, cls: 'carbine', ltf: [-0.0004, 0.2701, -0.0491], pistolClass: 1, gcol: 0xffb84a, fcol: 0xffb84a, gcol2: 0xb0741e, anchor: [-174, -39], muzzle: [2, 0], sight: [-196, 18], auto: 0, flash: 0.4, mag: 17, rate: 0.16, mech: 'slide', parts: { Slide: 'slide', Trigger: 'trigger', Mag: 'mag' }, carry: { Ribs: 'Slide', Sights: 'Slide', Pins: 'Slide', GlowSlide: 'Slide', Glow2Slide: 'Slide' }, groups: { Slide: 'upper', Ribs: 'upper', Barrel: 'upper', Sights: 'upper', Pins: 'upper', GlowSlide: 'upper', Glow2Slide: 'upper', Frame: 'lower', Light: 'lower', Controls: 'lower', Trigger: 'lower', GlowCyan: 'lower', Glow2: 'lower', Grips: 'attach', Mag: 'attach' }, hide: [] },'''
a=a.replace(L,N); wr(F[0],a); print('tier',re.findall(r"\blhu: *'\w+'",a))
for f in F[1:3]:
    t=rd(f); k="['lbs', 'lkc'"; print(f,k in t, "'lhu'" in t, t.count('lhu')); 
    if k in t: t=t.replace(k,"['lhu', 'lbs', 'lkc'",1)
    if f==F[1]: k="if (FPG.lkc) Object"; assert k in t; t=t.replace(k,"if (FPG.lhu) Object.assign(FPG.lhu, { near: 0.02 });\n"+k,1)
    wr(f,t)
t=rd(F[3]); print('style',re.findall(r"\blhu: *'\w+'",t)); t=t.replace("STYLE = { lbs: 'irons'","STYLE = { lhu: 'irons', lbs: 'irons'",1); wr(F[3],t)
t=rd(F[4]); print(re.findall(r"'lhu': '[^']*'",t)); t=re.sub(r"(?<=[ ,{])'lhu': '[^']*', ?",'',t)
for x,y in (("GLBN = {'lbs'","GLBN = {'lhu': 'lhq.glb', 'lbs'"),("GUNS = {'lbs'","GUNS = {'lhu': 'assets_uc_lhq', 'lbs'"),("FULLRES = {'lbs'","FULLRES = {'lhu', 'lbs'")): assert x in t,x; t=t.replace(x,y)
wr(F[4],t); print('ok')
