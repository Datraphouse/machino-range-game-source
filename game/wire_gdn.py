import re,shutil,os
F=['src/anim.js','src/fp.js','src/optics3d.js','src/sights.js','pack_series2.py']
for f in F:
    b=re.sub(r'(\.\w+)$',r'.pre_gdn\1',f)
    if not os.path.exists(b): shutil.copy(f,b)
a=open(F[0],encoding='utf8',newline='').read(); L=re.search(r'^  gdn: \{[^\r\n]*',a,re.M).group(0)
N='''  gdn: { label: "GENEROUS DONATOR — violet & gold void revolver", base: 'pistol', bd: 1, leg: 1, lfx: 1, env: 1.0, cls: 'hcannon', ltf: [-0.0004, 0.2701, -0.0491], pistolClass: 1, gcol: 0x9a40ff, fcol: 0xa040ff, gcol2: 0x30f0e0, gcol3: 0xe070ff, shell: 0x8a60ff, shellA: 0.2, anchor: [-361, -86], muzzle: [0, 0], sight: [-267, 34.4], auto: 0, flash: 1.4, mag: 6, rate: 0.45, mech: 'none', carry: { GlassTubes: 'Cylinder', Glow3: 'Cylinder' }, parts: { Trigger: 'trigger', Hammer: 'aux', Cylinder: 'cylinder' }, groups: { Barrel: 'upper', Shroud: 'upper', Lug: 'upper', GlowCyan: 'upper', Glow2: 'upper', OpticGlass: 'upper', GlassTubes: 'upper', Sight: 'upper', Frame: 'lower', Backplate: 'lower', Lower: 'lower', Trigger: 'lower', Hammer: 'lower', Crane: 'lower', Cylinder: 'attach', Glow3: 'attach', Grip: 'attach' }, hide: [] },'''
a=a.replace(L,N); open(F[0],'w',encoding='utf8',newline='').write(a); print('tier',re.findall(r"\bgdn: *'?\w+'?",a)[:6])
for f in F[1:3]+[F[4]]:
    t=open(f,encoding='utf8',newline='').read()
    if f.endswith('.py'):
        t=re.sub(r"(?<=[ ,{])'gdn': '[^']*', ?",'',t)
        for x,y in (("GLBN = {'fou'","GLBN = {'gdn': 'gdx.glb', 'fou'"),("GUNS = {'fou'","GUNS = {'gdn': 'assets_uc_gdx', 'fou'"),("FULLRES = {'fou'","FULLRES = {'gdn', 'fou'")): assert x in t,x; t=t.replace(x,y)
    else: assert "['fou', 'ftl', 'ezm', 'dkh'" in t,f; t=t.replace("['fou', 'ftl', 'ezm', 'dkh'","['gdn', 'fou', 'ftl', 'ezm', 'dkh'")
    if f=='src/fp.js':
        print('FPG',re.findall(r"[^\n]*FPG\.gdn[^\n]*",t)[:3], re.findall(r"if \(FPG\.dkh\)[^\n]*",t)[:1]); k="if (FPG.ezm) Object.assign(FPG.ezm"; assert k in t
        if 'FPG.gdn)' not in t: t=t.replace(k,"if (FPG.gdn) Object.assign(FPG.gdn, { near: 0.03, zoom: 1.35 });\n"+k,1)
    open(f,'w',encoding='utf8',newline='').write(t)
t=open(F[3],encoding='utf8',newline='').read(); print('sights had:',re.findall(r".{30}\bgdn\b.{60}",t)[:4])
if not re.search(r"STYLE = \{[^}]*\bgdn:",t): t=t.replace("STYLE = { fou: 'irons'","STYLE = { gdn: 'irons', fou: 'irons'")
open(F[3],'w',encoding='utf8',newline='').write(t); print(re.findall(r"STYLE = \{.{50}",t))
