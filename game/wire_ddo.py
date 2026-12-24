import re,shutil,os
F=['src/anim.js','src/fp.js','src/optics3d.js','src/sights.js','pack_series2.py']
for f in F:
    b=re.sub(r'(\.\w+)$',r'.pre_ddo\1',f)
    if not os.path.exists(b): shutil.copy(f,b)
a=open(F[0],encoding='utf8',newline='').read(); L=re.search(r'^  ddo: \{[^\r\n]*',a,re.M).group(0)
N='''  ddo: { label: "DIDDLY DOO — violet-coil bullpup plasma rifle", base: 'rifle', bd: 1, leg: 1, lfx: 1, env: 0.6, cls: 'ar', gcol: 0x8a30ff, fcol: 0xa040ff, gcol2: 0xe0a8ff, anchor: [-645, -112], lt: [-300, -41], muzzle: [1, 0], sight: [-625, 89], auto: 1, flash: 1.2, mag: 30, rate: 0.095, mech: 'none', parts: { Trigger: 'trigger', Mag: 'mag' }, groups: { Barrel: 'upper', Shell: 'upper', Reactor: 'upper', Sight: 'upper', GlowCyan: 'upper', Glow2: 'upper', Receiver: 'lower', Coil: 'lower', Foregrip: 'lower', Guard: 'lower', Trigger: 'lower', Grip: 'lower', Carbon: 'attach', Mag: 'attach', Stock: 'attach' }, hide: [] },'''
a=a.replace(L,N)
x="else if (n.startsWith('GlassTubes')) { o.material = new THREE.MeshStandardMaterial({ color:"
if 'cfg.shell)' not in a: assert a.count(x)==1; a=a.replace(x,"else if (n.startsWith('GlassTubes') && cfg.shell) { o.material = new THREE.MeshStandardMaterial({ color: cfg.shell, emissive: cfg.shell, emissiveIntensity: 0.1, roughness: 0.06, metalness: 0.1, envMapIntensity: 1.2, transparent: true, opacity: cfg.shellA || 0.26, depthWrite: false }); o.renderOrder = 2; o.castShadow = false; }   // clear tinted casing over real insides\n      "+x)
open(F[0],'w',encoding='utf8',newline='').write(a); print('tier',re.findall(r"\bddo: *'?\w+'?",a)[:6])
for f in F[1:3]+[F[4]]:
    t=open(f,encoding='utf8',newline='').read()
    if f.endswith('.py'):
        t=re.sub(r"(?<=[ ,{])'ddo': '[^']*', ?",'',t)
        for x,y in (("GLBN = {'dgm'","GLBN = {'ddo': 'ddx.glb', 'dgm'"),("GUNS = {'dgm'","GUNS = {'ddo': 'assets_uc_ddx', 'dgm'"),("FULLRES = {'dgm'","FULLRES = {'ddo', 'dgm'")): assert x in t,x; t=t.replace(x,y)
    else: assert "['dgm', 'nob', 'fcb'" in t,f; t=t.replace("['dgm', 'nob', 'fcb'","['ddo', 'dgm', 'nob', 'fcb'")
    if f=='src/fp.js' and 'FPG.ddo)' not in t:
        k="if (FPG.dgm) Object.assign(FPG.dgm"; assert k in t; t=t.replace(k,"if (FPG.ddo) Object.assign(FPG.ddo, { near: 0.03, adsZ: 0.2, zoom: 1.4 });\n"+k,1)
    open(f,'w',encoding='utf8',newline='').write(t)
t=open(F[3],encoding='utf8',newline='').read(); print('sights had ddo:',re.findall(r".{30}\bddo\b.{60}",t)[:4])
if not re.search(r"STYLE = \{[^}]*\bddo:",t): t=t.replace("STYLE = { dgm: 'irons'","STYLE = { ddo: 'irons', dgm: 'irons'")
open(F[3],'w',encoding='utf8',newline='').write(t); print(re.findall(r"STYLE = \{.{50}",t))
