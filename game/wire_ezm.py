import re,shutil,os
F=['src/anim.js','src/fp.js','src/optics3d.js','src/sights.js','pack_series2.py']
for f in F:
    b=re.sub(r'(\.\w+)$',r'.pre_ezm\1',f)
    if not os.path.exists(b): shutil.copy(f,b)
a=open(F[0],encoding='utf8',newline='').read(); L=re.search(r'^  ezm: \{[^\r\n]*',a,re.M).group(0)
N='''  ezm: { label: "EZMG-EXE — copper cell SMG", base: 'rifle', bd: 1, leg: 1, lfx: 1, env: 0.8, cls: 'smg', gcol: 0xff9020, fcol: 0xff8a1a, gcol2: 0xffb050, ltf: [-0.030, 0, 0], anchor: [-402, -122], lt: [-108, -130], muzzle: [0, 0], sight: [-205, 80], auto: 1, flash: 0.5, mag: 45, rate: 0.07, mech: 'none', parts: { Mag: 'mag', Trigger: 'trigger', Drum: 'cylinder' }, groups: { Barrel: 'upper', Shroud: 'upper', Cells: 'upper', Receiver: 'upper', GlowCyan: 'upper', Glow2: 'upper', OpticGlass: 'upper', Frame: 'lower', ForeGrip: 'lower', Well: 'lower', Mag: 'lower', Trigger: 'lower', Stock: 'lower', Sight: 'attach', Drum: 'attach', Hoses: 'attach' }, hide: [] },'''
a=a.replace(L,N)
x="else if (n.startsWith('GlassTubes')) { o.material = new THREE.MeshStandardMaterial({ color:"
if 'cfg.shell)' not in a: assert a.count(x)==1; a=a.replace(x,"else if (n.startsWith('GlassTubes') && cfg.shell) { o.material = new THREE.MeshStandardMaterial({ color: cfg.shell, emissive: cfg.shell, emissiveIntensity: 0.1, roughness: 0.06, metalness: 0.1, envMapIntensity: 1.2, transparent: true, opacity: cfg.shellA || 0.26, depthWrite: false }); o.renderOrder = 2; o.castShadow = false; }   // clear tinted casing over real insides\n      "+x)
open(F[0],'w',encoding='utf8',newline='').write(a); print('tier',re.findall(r"\bezm: *'?\w+'?",a)[:6])
for f in F[1:3]+[F[4]]:
    t=open(f,encoding='utf8',newline='').read()
    if f.endswith('.py'):
        t=re.sub(r"(?<=[ ,{])'ezm': '[^']*', ?",'',t)
        for x,y in (("GLBN = {'dkh'","GLBN = {'ezm': 'ezx.glb', 'dkh'"),("GUNS = {'dkh'","GUNS = {'ezm': 'assets_uc_ezx', 'dkh'"),("FULLRES = {'dkh'","FULLRES = {'ezm', 'dkh'")): assert x in t,x; t=t.replace(x,y)
    else: assert "['dkh', 'ddo', 'dgm', 'nob', 'fcb'" in t,f; t=t.replace("['dkh', 'ddo', 'dgm', 'nob', 'fcb'","['ezm', 'dkh', 'ddo', 'dgm', 'nob', 'fcb'")
    if f=='src/fp.js' and 'FPG.ezm)' not in t:
        k="if (FPG.dkh) Object.assign(FPG.dkh"; assert k in t; t=t.replace(k,"if (FPG.ezm) Object.assign(FPG.ezm, { near: 0.03, adsZ: 0.2, zoom: 1.3 });\n"+k,1)
    open(f,'w',encoding='utf8',newline='').write(t)
t=open(F[3],encoding='utf8',newline='').read(); print('sights had ezm:',re.findall(r".{30}\bezm\b.{60}",t)[:4])
if not re.search(r"STYLE = \{[^}]*\bezm:",t): t=t.replace("STYLE = { dkh: 'scope'","STYLE = { ezm: 'irons', dkh: 'scope'")
open(F[3],'w',encoding='utf8',newline='').write(t); print(re.findall(r"STYLE = \{.{50}",t))
