import re,shutil,os
F=['src/anim.js','src/fp.js','src/optics3d.js','src/sights.js','pack_series2.py']
for f in F:
    b=re.sub(r'(\.\w+)$',r'.pre_fou\1',f)
    if not os.path.exists(b): shutil.copy(f,b)
a=open(F[0],encoding='utf8',newline='').read(); L=re.search(r'^  fou: \{[^\r\n]*',a,re.M).group(0)
N='''  fou: { label: "FINEST OF USES — pearl & rose-gold energy rifle", base: 'rifle', bd: 1, leg: 1, lfx: 1, env: 1.0, cls: 'ar', gcol: 0x40f0ff, fcol: 0x40f0ff, gcol2: 0xc8968a, shell: 0xb8a0f0, shellA: 0.24, anchor: [-592, -108], lt: [-270, -76], muzzle: [0, 0], sight: [-491, 95.0], auto: 1, flash: 0.8, mag: 30, rate: 0.09, mech: 'none', parts: { Mag: 'mag', Trigger: 'trigger' }, groups: { Barrel: 'upper', Hood: 'upper', Nose: 'upper', Blade: 'upper', Rail: 'upper', GlowCyan: 'upper', OpticGlass: 'upper', GlassTubes: 'upper', Receiver: 'lower', Frame: 'lower', Trigger: 'lower', Foregrip: 'lower', Sight: 'lower', Mag: 'attach', Stock: 'attach' }, hide: [] },'''
a=a.replace(L,N); open(F[0],'w',encoding='utf8',newline='').write(a); print('tier',re.findall(r"\bfou: *'?\w+'?",a)[:6])
for f in F[1:3]+[F[4]]:
    t=open(f,encoding='utf8',newline='').read()
    if f.endswith('.py'):
        t=re.sub(r"(?<=[ ,{])'fou': '[^']*', ?",'',t)
        for x,y in (("GLBN = {'ftl'","GLBN = {'fou': 'fox.glb', 'ftl'"),("GUNS = {'ftl'","GUNS = {'fou': 'assets_uc_fox', 'ftl'"),("FULLRES = {'ftl'","FULLRES = {'fou', 'ftl'")): assert x in t,x; t=t.replace(x,y)
    else: assert "['ftl', 'ezm', 'dkh', 'ddo'" in t,f; t=t.replace("['ftl', 'ezm', 'dkh', 'ddo'","['fou', 'ftl', 'ezm', 'dkh', 'ddo'")
    if f=='src/fp.js':
        print('FPG',re.findall(r"[^\n]*FPG\.fou[^\n]*",t)[:3], re.findall(r"if \(FPG\.dkh\)[^\n]*",t)[:1]); k="if (FPG.ezm) Object.assign(FPG.ezm"; assert k in t
        if 'FPG.fou)' not in t: t=t.replace(k,"if (FPG.fou) Object.assign(FPG.fou, { near: 0.03 });\n"+k,1)
    open(f,'w',encoding='utf8',newline='').write(t)
t=open(F[3],encoding='utf8',newline='').read(); print('sights had:',re.findall(r".{30}\bfou\b.{60}",t)[:4])
if not re.search(r"STYLE = \{[^}]*\bfou:",t): t=t.replace("STYLE = { ftl: 'scope'","STYLE = { fou: 'irons', ftl: 'scope'")
open(F[3],'w',encoding='utf8',newline='').write(t); print(re.findall(r"STYLE = \{.{50}",t))
