import re,shutil,os
F=['src/anim.js','src/fp.js','src/optics3d.js','src/sights.js','pack_series2.py']
for f in F:
    b=re.sub(r'(\.\w+)$',r'.pre_gti\1',f)
    if not os.path.exists(b): shutil.copy(f,b)
a=open(F[0],encoding='utf8',newline='').read(); L=re.search(r'^  gti: \{[^\r\n]*',a,re.M).group(0)
N='''  gti: { label: "GIGANTIC IRON — blued long hand cannon", base: 'pistol', bd: 1, leg: 1, lfx: 1, env: 1.0, cls: 'hcannon', ltf: [-0.0004, 0.2701, -0.0491], pistolClass: 1, gcol: 0x30f0e0, fcol: 0x30f0e0, gcol2: 0x40fff0, gcol3: 0x30f0e0, anchor: [-372, -72], muzzle: [0, 0], sight: [-304, 66.5], auto: 0, flash: 1.5, mag: 6, rate: 0.5, mech: 'none', carry: { Glow3: 'Cylinder' }, parts: { Trigger: 'trigger', Hammer: 'aux', Cylinder: 'cylinder' }, groups: { Barrel: 'upper', Rail: 'upper', Shroud: 'upper', GlowCyan: 'upper', Glow2: 'upper', OpticGlass: 'upper', Sight: 'upper', Chin: 'lower', Crane: 'lower', Frame: 'lower', Trigger: 'lower', Hammer: 'lower', Cylinder: 'attach', Glow3: 'attach', Grip: 'attach', Base: 'attach' }, hide: [] },'''
a=a.replace(L,N); open(F[0],'w',encoding='utf8',newline='').write(a); print('tier',re.findall(r"\bgti: *'?\w+'?",a)[:6])
for f in F[1:3]+[F[4]]:
    t=open(f,encoding='utf8',newline='').read()
    if f.endswith('.py'):
        t=re.sub(r"(?<=[ ,{])'gti': '[^']*', ?",'',t)
        for x,y in (("GLBN = {'gdn'","GLBN = {'gti': 'gtx.glb', 'gdn'"),("GUNS = {'gdn'","GUNS = {'gti': 'assets_uc_gtx', 'gdn'"),("FULLRES = {'gdn'","FULLRES = {'gti', 'gdn'")): assert x in t,x; t=t.replace(x,y)
    else: assert "['gdn', 'fou', 'ftl', 'ezm'" in t,f; t=t.replace("['gdn', 'fou', 'ftl', 'ezm'","['gti', 'gdn', 'fou', 'ftl', 'ezm'")
    if f=='src/fp.js':
        print('FPG',re.findall(r"[^\n]*FPG\.gti[^\n]*",t)[:3], re.findall(r"if \(FPG\.dkh\)[^\n]*",t)[:1]); k="if (FPG.ezm) Object.assign(FPG.ezm"; assert k in t
        if 'FPG.gti)' not in t: t=t.replace(k,"if (FPG.gti) Object.assign(FPG.gti, { near: 0.03, zoom: 1.35 });\n"+k,1)
    open(f,'w',encoding='utf8',newline='').write(t)
t=open(F[3],encoding='utf8',newline='').read(); print('sights had:',re.findall(r".{30}\bgti\b.{60}",t)[:4])
if not re.search(r"STYLE = \{[^}]*\bgti:",t): t=t.replace("STYLE = { gdn: 'irons'","STYLE = { gti: 'irons', gdn: 'irons'")
open(F[3],'w',encoding='utf8',newline='').write(t); print(re.findall(r"STYLE = \{.{50}",t))
