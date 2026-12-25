import re,shutil,os
F=['src/anim.js','src/fp.js','src/optics3d.js','src/sights.js','pack_series2.py']
for f in F:
    b=re.sub(r'(\.\w+)$',r'.pre_lkc\1',f)
    if not os.path.exists(b): shutil.copy(f,b)
rd=lambda f: open(f,encoding='utf8',newline='').read()
def wr(f,t): open(f,'w',encoding='utf8',newline='').write(t)
a=rd(F[0]); L=re.search(r'^  lkc: \{[^\r\n]*',a,re.M).group(0)
N='''  lkc: { label: "LEKTRIC C1T1 — star reactor arc rifle", base: 'rifle', bd: 1, leg: 1, lfx: 1, env: 1.0, cls: 'ar', gcol: 0x2ef0ea, fcol: 0x30f0e0, gcol2: 0x0c9ca0, anchor: [AX_, AZ_], lt: [-330, -80], muzzle: [0, -1], sight: [-492, 122], auto: 1, flash: 1.2, mag: 28, rate: 9, mech: 'none', parts: { Trigger: 'trigger', Magazine: 'mag' }, groups: { Silver: 'upper', Cowl: 'upper', Claws: 'upper', Emitter: 'upper', Optic: 'upper', GlowCyan: 'upper', Glow2: 'upper', OpticGlass: 'upper', Receiver: 'lower', Reactor: 'lower', Foregrip: 'lower', Frame: 'lower', Trigger: 'lower', Stock: 'attach', Magazine: 'attach' }, hide: [] },'''.replace('AX_','-672').replace('AZ_','-62')
a=a.replace(L,N); wr(F[0],a); print('tier',re.findall(r"\blkc: *'\w+'",a))
for f in F[1:3]:
    t=rd(f); k="['lbt', 'krk', 'knm'"; assert k in t; t=t.replace(k,"['lkc', 'lbt', 'krk', 'knm'")
    if f==F[1]: k="if (FPG.lbt) Object"; assert k in t; t=t.replace(k,"if (FPG.lkc) Object.assign(FPG.lkc, { near: 0.03 });\n"+k,1)
    wr(f,t)
t=rd(F[3]); t=t.replace("STYLE = { lbt: 'irons'","STYLE = { lkc: 'irons', lbt: 'irons'",1); assert "lkc: 'irons'" in t; wr(F[3],t)
t=rd(F[4]); t=re.sub(r"(?<=[ ,{])'lkc': '[^']*', ?",'',t)
for x,y in (("GLBN = {'lbt'","GLBN = {'lkc': 'lkq.glb', 'lbt'"),("GUNS = {'lbt'","GUNS = {'lkc': 'assets_uc_lkq', 'lbt'"),("FULLRES = {'lbt'","FULLRES = {'lkc', 'lbt'")): assert x in t,x; t=t.replace(x,y)
wr(F[4],t); print('ok')
