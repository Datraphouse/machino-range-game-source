import re,shutil,os
F=['src/anim.js','src/fp.js','src/optics3d.js','src/sights.js','pack_series2.py']
for f in F:
    b=re.sub(r'(\.\w+)$',r'.pre_dgm\1',f)
    if not os.path.exists(b): shutil.copy(f,b)
a=open(F[0],encoding='utf8',newline='').read(); L=re.search(r'^  dgm: \{[^\r\n]*',a,re.M).group(0)
N='''  dgm: { label: "DAD GUM — pearl & bronze plasma hand cannon", base: 'pistol', bd: 1, leg: 1, lfx: 1, env: 0.6, cls: 'hcannon', ltf: [-0.0004, 0.2701, -0.0491], pistolClass: 1, gcol: 0x9a40ff, fcol: 0xa040ff, gcol2: 0xecd8ff, anchor: [-388, -62], muzzle: [1, 0], sight: [-343, 46.2], auto: 0, flash: 2.2, mag: 6, rate: 0.42, mech: 'none', parts: { Trigger: 'trigger', Hammer: 'aux' }, groups: { Barrel: 'upper', Shroud: 'upper', Rib: 'upper', Sights: 'upper', GlowCyan: 'upper', Glow2: 'upper', Frame: 'lower', Guard: 'lower', Trigger: 'lower', Hammer: 'lower', Grip: 'lower', Cylinder: 'attach', CoilBox: 'attach' }, hide: [] },'''
a=a.replace(L,N)
x="else if (n.startsWith('GlassTubes')) { o.material = new THREE.MeshStandardMaterial({ color:"
if 'cfg.shell)' not in a: assert a.count(x)==1; a=a.replace(x,"else if (n.startsWith('GlassTubes') && cfg.shell) { o.material = new THREE.MeshStandardMaterial({ color: cfg.shell, emissive: cfg.shell, emissiveIntensity: 0.1, roughness: 0.06, metalness: 0.1, envMapIntensity: 1.2, transparent: true, opacity: cfg.shellA || 0.26, depthWrite: false }); o.renderOrder = 2; o.castShadow = false; }   // clear tinted casing over real insides\n      "+x)
open(F[0],'w',encoding='utf8',newline='').write(a); print('tier',re.findall(r"\bdgm: *'?\w+'?",a)[:6])
for f in F[1:3]+[F[4]]:
    t=open(f,encoding='utf8',newline='').read()
    if f.endswith('.py'):
        t=re.sub(r"(?<=[ ,{])'dgm': '[^']*', ?",'',t)
        for x,y in (("GLBN = {'nob'","GLBN = {'dgm': 'nox.glb', 'nob'"),("GUNS = {'nob'","GUNS = {'dgm': 'assets_uc_nox', 'nob'"),("FULLRES = {'nob'","FULLRES = {'dgm', 'nob'")): assert x in t,x; t=t.replace(x,y)
    else: assert "['nob', 'fcb', 'cnb'" in t,f; t=t.replace("['nob', 'fcb', 'cnb'","['dgm', 'nob', 'fcb', 'cnb'")
    if f=='src/fp.js' and 'FPG.dgm)' not in t:
        k="if (FPG.nob) Object.assign(FPG.nob"; assert k in t; t=t.replace(k,"if (FPG.dgm) Object.assign(FPG.dgm, { near: 0.03, zoom: 1.35 });\n"+k,1)
    open(f,'w',encoding='utf8',newline='').write(t)
t=open(F[3],encoding='utf8',newline='').read(); print('sights had dgm:',re.findall(r".{30}\bdgm\b.{60}",t)[:4])
if not re.search(r"STYLE = \{[^}]*\bdgm:",t): t=t.replace("STYLE = { nob: 'irons'","STYLE = { dgm: 'irons', nob: 'irons'")
open(F[3],'w',encoding='utf8',newline='').write(t); print(re.findall(r"STYLE = \{.{50}",t))
