import re,shutil,os
F=['src/anim.js','src/fp.js','src/optics3d.js','src/sights.js','pack_series2.py']
for f in F:
    b=re.sub(r'(\.\w+)$',r'.pre_hgg\1',f)
    if not os.path.exists(b): shutil.copy(f,b)
a=open(F[0],encoding='utf8',newline='').read(); L=re.search(r'^  hgg: \{[^\r\n]*',a,re.M).group(0)
N='''  hgg: { label: "HIGH GRADE GRADUATE — teal & violet bullpup marksman", base: 'rifle', bd: 1, leg: 1, lfx: 1, env: 1.0, cls: 'marksman', gcol: 0x30f0d8, fcol: 0x30f0d8, gcol2: 0x30f060, anchor: [-588, -76], lt: [-240, -30], muzzle: [0, 0], sight: [-566, 58], auto: 0, flash: 1.4, mag: 12, rate: 0.3, mech: 'none', parts: { Trigger: 'trigger', Magazine: 'mag' }, groups: { Barrel: 'upper', Guard: 'upper', Core: 'upper', GlowCyan: 'upper', Glow2: 'upper', OpticGlass: 'upper', Scope: 'upper', Receiver: 'lower', Grip: 'lower', Lower: 'lower', Trigger: 'lower', Magazine: 'lower', Stock: 'attach', Cheek: 'attach' }, hide: [] },'''
a=a.replace(L,N); open(F[0],'w',encoding='utf8',newline='').write(a); print('tier',re.findall(r"\bhgg: *'?\w+'?",a)[:6])
for f in F[1:3]+[F[4]]:
    t=open(f,encoding='utf8',newline='').read()
    if f.endswith('.py'):
        t=re.sub(r"(?<=[ ,{])'hgg': '[^']*', ?",'',t)
        for x,y in (("GLBN = {'gti'","GLBN = {'hgg': 'hgq.glb', 'gti'"),("GUNS = {'gti'","GUNS = {'hgg': 'assets_uc_hgq', 'gti'"),("FULLRES = {'gti'","FULLRES = {'hgg', 'gti'")): assert x in t,x; t=t.replace(x,y)
    else: assert "['gti', 'gdn', 'fou', 'ftl'" in t,f; t=t.replace("['gti', 'gdn', 'fou', 'ftl'","['hgg', 'gti', 'gdn', 'fou', 'ftl'")
    if f=='src/fp.js':
        print('FPG',re.findall(r"[^\n]*FPG\.hgg[^\n]*",t)[:3], re.findall(r"if \(FPG\.dkh\)[^\n]*",t)[:1]); k="if (FPG.ezm) Object.assign(FPG.ezm"; assert k in t
        if 'FPG.hgg)' not in t: t=t.replace(k,"if (FPG.hgg) Object.assign(FPG.hgg, { near: 0.03, adsZ: 0.12, pipAds: 1, pip: { r: 0.0096, zoom: 4, gain: 1.7, col: 0x40f0e8 } });\n"+k,1)
    open(f,'w',encoding='utf8',newline='').write(t)
t=open(F[3],encoding='utf8',newline='').read(); print('sights had:',re.findall(r".{30}\bhgg\b.{60}",t)[:4])
if not re.search(r"STYLE = \{[^}]*\bhgg:",t): t=t.replace("STYLE = { gti: 'irons'","STYLE = { hgg: 'scope', gti: 'irons'")
open(F[3],'w',encoding='utf8',newline='').write(t); print(re.findall(r"STYLE = \{.{50}",t))
