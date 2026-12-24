import re,shutil,os
F=['src/anim.js','src/fp.js','src/optics3d.js','src/sights.js','pack_series2.py']
for f in F:
    b=re.sub(r'(\.\w+)$',r'.pre_cnb\1',f)
    if not os.path.exists(b): shutil.copy(f,b)
a=open(F[0],encoding='utf8',newline='').read(); L=re.search(r'^  cnb: \{[^\r\n]*',a,re.M).group(0)
N='''  cnb: { label: "CANNONBLASTER — violet-gold plasma chamber shotgun", base: 'shotgun', bd: 1, leg: 1, lfx: 1, env: 0.6, cls: 'pump', gcol: 0x08d8d4, fcol: 0x30f0e8, gcol2: 0x70fff6, anchor: [-690, -140], lt: [-290, -118], muzzle: [2, 0], sight: [-572, 36], auto: 0, flash: 2.8, mag: 6, rate: 1.2, mech: 'pump', pumpT: 0.05, parts: { Trigger: 'trigger', Pump: 'pump' }, groups: { Housing: 'upper', Body: 'upper', GlowCyan: 'upper', Glow2: 'upper', Receiver: 'lower', Grip: 'lower', Trigger: 'lower', Pump: 'lower', Shells: 'lower', Chamber: 'attach', Stock: 'attach' }, hide: [] },'''
a=a.replace(L,N); open(F[0],'w',encoding='utf8',newline='').write(a); print('tier',re.findall(r"\bcnb: *'?\w+'?",a)[:6])
for f in F[1:3]+[F[4]]:
    t=open(f,encoding='utf8',newline='').read()
    if f.endswith('.py'):
        t=re.sub(r"(?<=[ ,{])'cnb': '[^']*', ?",'',t)
        for x,y in (("GLBN = {'brb'","GLBN = {'cnb': 'cnx.glb', 'brb'"),("GUNS = {'brb'","GUNS = {'cnb': 'assets_uc_cnx', 'brb'"),("FULLRES = {'brb'","FULLRES = {'cnb', 'brb'")): assert x in t,x; t=t.replace(x,y)
    else: assert "['brb', 'bdl', 'bls'" in t,f; t=t.replace("['brb', 'bdl', 'bls'","['cnb', 'brb', 'bdl', 'bls'")
    if f=='src/fp.js':
        k="if (FPG.brb) Object.assign(FPG.brb"; assert k in t; t=t.replace(k,"if (FPG.cnb) Object.assign(FPG.cnb, { adsZ: 0.2, near: 0.03, zoom: 1.4 });\n"+k,1)
    open(f,'w',encoding='utf8',newline='').write(t)
t=open(F[3],encoding='utf8',newline='').read(); print('sights had cnb:',re.findall(r".{30}\bcnb\b.{40}",t)[:4])
if not re.search(r"STYLE = \{[^}]*\bcnb:",t): t=t.replace("STYLE = { brb: 'irons'","STYLE = { cnb: 'irons', brb: 'irons'")
open(F[3],'w',encoding='utf8',newline='').write(t); print(re.findall(r"STYLE = \{.{50}",t))
