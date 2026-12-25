import re,shutil,os
F=['src/anim.js','src/fp.js','src/optics3d.js','src/sights.js','pack_series2.py']
for f in F:
    b=re.sub(r'(\.\w+)$',r'.pre_lbt\1',f)
    if not os.path.exists(b): shutil.copy(f,b)
rd=lambda f: open(f,encoding='utf8',newline='').read()
def wr(f,t): open(f,'w',encoding='utf8',newline='').write(t)
a=rd(F[0]); L=re.search(r'^  lbt: \{[^\r\n]*',a,re.M).group(0)
N='''  lbt: { label: "LASER BLASTA — pearl coil laser rifle", base: 'rifle', bd: 1, leg: 1, lfx: 1, env: 1.0, cls: 'ar', gcol: 0x2af0d4, fcol: 0x30f0d0, gcol2: 0x12a894, anchor: [-778, -92], lt: [-300, -71], muzzle: [0, -1], sight: [-667.3, 98], auto: 1, flash: 1.2, mag: 24, rate: 8, mech: 'none', parts: { Trigger: 'trigger' }, groups: { Barrel: 'upper', Rails: 'upper', Receiver: 'upper', GlowCyan: 'upper', Glow2: 'upper', OpticGlass: 'upper', Hull: 'lower', Lower: 'lower', Trigger: 'lower', Grip: 'lower', Leg: 'lower', Foot: 'lower', Hood: 'attach', Shell: 'attach', Stock: 'attach', Butt: 'attach', Sight: 'attach' }, hide: [] },'''
a=a.replace(L,N); wr(F[0],a); print('tier',re.findall(r"\blbt: *'\w+'",a))
t=rd(F[1]); k="['krk', 'knm', 'kgp'"; assert k in t; t=t.replace(k,"['lbt', 'krk', 'knm', 'kgp'"); k="if (FPG.krk) Object"; assert k in t; t=t.replace(k,"if (FPG.lbt) Object.assign(FPG.lbt, { near: 0.03 });\n"+k,1); wr(F[1],t)
t=rd(F[2]); k="['krk', 'knm', 'kgp'"; assert k in t; wr(F[2],t.replace(k,"['lbt', 'krk', 'knm', 'kgp'"))
t=rd(F[3]); t=t.replace("STYLE = { kgp: 'irons'","STYLE = { lbt: 'irons', kgp: 'irons'",1); assert "lbt: 'irons'" in t; wr(F[3],t)
t=rd(F[4]); t=re.sub(r"(?<=[ ,{])'lbt': '[^']*', ?",'',t)
for x,y in (("GLBN = {'krk'","GLBN = {'lbt': 'ltq.glb', 'krk'"),("GUNS = {'krk'","GUNS = {'lbt': 'assets_uc_ltq', 'krk'"),("FULLRES = {'krk'","FULLRES = {'lbt', 'krk'")): assert x in t,x; t=t.replace(x,y)
wr(F[4],t); print('ok')
