import re,shutil,os
F=['src/anim.js','src/fp.js','src/optics3d.js','src/sights.js','pack_series2.py']
for f in F:
    b=re.sub(r'(\.\w+)$',r'.pre_dkh\1',f)
    if not os.path.exists(b): shutil.copy(f,b)
a=open(F[0],encoding='utf8',newline='').read(); L=re.search(r'^  dkh: \{[^\r\n]*',a,re.M).group(0)
N='''  dkh: { label: "DUCK HUNTA — rope-lashed twin-bore hunting rifle", base: 'rifle', bd: 1, leg: 1, lfx: 1, env: 0.7, cls: 'sniper', gcol: 0xff4020, fcol: 0xff4020, gcol2: 0xffa060, anchor: [-1112, -96], lt: [-770, -70], muzzle: [0, 0], sight: [-1048, 106.6], auto: 0, flash: 1.6, mag: 5, rate: 1.1, mech: 'none', parts: { Trigger: 'trigger', Bolt: 'bolt', Mag: 'mag' }, groups: { Barrel: 'upper', Wood: 'upper', Trinkets: 'upper', Scope: 'upper', GlowCyan: 'upper', Receiver: 'lower', Bolt: 'lower', Trigger: 'lower', Grip: 'lower', Mag: 'lower', Wraps: 'attach', Stock: 'attach' }, hide: [] },'''
a=a.replace(L,N)
x="else if (n.startsWith('GlassTubes')) { o.material = new THREE.MeshStandardMaterial({ color:"
if 'cfg.shell)' not in a: assert a.count(x)==1; a=a.replace(x,"else if (n.startsWith('GlassTubes') && cfg.shell) { o.material = new THREE.MeshStandardMaterial({ color: cfg.shell, emissive: cfg.shell, emissiveIntensity: 0.1, roughness: 0.06, metalness: 0.1, envMapIntensity: 1.2, transparent: true, opacity: cfg.shellA || 0.26, depthWrite: false }); o.renderOrder = 2; o.castShadow = false; }   // clear tinted casing over real insides\n      "+x)
open(F[0],'w',encoding='utf8',newline='').write(a); print('tier',re.findall(r"\bdkh: *'?\w+'?",a)[:6])
for f in F[1:3]+[F[4]]:
    t=open(f,encoding='utf8',newline='').read()
    if f.endswith('.py'):
        t=re.sub(r"(?<=[ ,{])'dkh': '[^']*', ?",'',t)
        for x,y in (("GLBN = {'ddo'","GLBN = {'dkh': 'dkx.glb', 'ddo'"),("GUNS = {'ddo'","GUNS = {'dkh': 'assets_uc_dkx', 'ddo'"),("FULLRES = {'ddo'","FULLRES = {'dkh', 'ddo'")): assert x in t,x; t=t.replace(x,y)
    else: assert "['ddo', 'dgm', 'nob', 'fcb'" in t,f; t=t.replace("['ddo', 'dgm', 'nob', 'fcb'","['dkh', 'ddo', 'dgm', 'nob', 'fcb'")
    if f=='src/fp.js' and 'FPG.dkh)' not in t:
        k="if (FPG.ddo) Object.assign(FPG.ddo"; assert k in t; t=t.replace(k,"if (FPG.dkh) Object.assign(FPG.dkh, { near: 0.03 });\n"+k,1)
    open(f,'w',encoding='utf8',newline='').write(t)
t=open(F[3],encoding='utf8',newline='').read(); print('sights had dkh:',re.findall(r".{30}\bdkh\b.{60}",t)[:4])
if not re.search(r"STYLE = \{[^}]*\bdkh:",t): t=t.replace("STYLE = { ddo: 'irons'","STYLE = { dkh: 'scope', ddo: 'irons'")
open(F[3],'w',encoding='utf8',newline='').write(t); print(re.findall(r"STYLE = \{.{50}",t))
