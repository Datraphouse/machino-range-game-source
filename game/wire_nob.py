import re,shutil,os
F=['src/anim.js','src/fp.js','src/optics3d.js','src/sights.js','pack_series2.py']
for f in F:
    b=re.sub(r'(\.\w+)$',r'.pre_nob\1',f)
    if not os.path.exists(b): shutil.copy(f,b)
a=open(F[0],encoding='utf8',newline='').read(); L=re.search(r'^  nob: \{[^\r\n]*',a,re.M).group(0)
N='''  nob: { label: "NIGHT OPS BLASTER RIFLE — JR-03 bullpup blaster", base: 'rifle', bd: 1, leg: 1, lfx: 1, env: 0.6, cls: 'ar', gcol: 0x30a8ff, fcol: 0x48b8ff, gcol2: 0x40ff70, gcol3: 0xffb020, shell: 0x1f8cff, shellA: 0.26, anchor: [-577, -172], lt: [-255, -94], muzzle: [1, 0], sight: [-565, 74], auto: 0.09, flash: 0.9, mag: 30, rate: 0.09, mech: 'none', parts: { Trigger: 'trigger', Magazine: 'mag' }, groups: { Shroud: 'upper', Barrel: 'upper', Cover: 'upper', Gearbox: 'upper', Sight: 'upper', GlowCyan: 'upper', Glow2: 'upper', Glow3: 'upper', GlassTubes: 'upper', OpticGlass: 'upper', Frame: 'lower', Foregrip: 'lower', Grip: 'lower', Trigger: 'lower', Magazine: 'lower', Housing: 'attach', Tube: 'attach', Stock: 'attach' }, hide: [] },'''
a=a.replace(L,N)
x="else if (n.startsWith('GlassTubes')) { o.material = new THREE.MeshStandardMaterial({ color:"
if 'cfg.shell)' not in a: assert a.count(x)==1; a=a.replace(x,"else if (n.startsWith('GlassTubes') && cfg.shell) { o.material = new THREE.MeshStandardMaterial({ color: cfg.shell, emissive: cfg.shell, emissiveIntensity: 0.1, roughness: 0.06, metalness: 0.1, envMapIntensity: 1.2, transparent: true, opacity: cfg.shellA || 0.26, depthWrite: false }); o.renderOrder = 2; o.castShadow = false; }   // clear tinted casing over real insides\n      "+x)
open(F[0],'w',encoding='utf8',newline='').write(a); print('tier',re.findall(r"\bnob: *'?\w+'?",a)[:6])
for f in F[1:3]+[F[4]]:
    t=open(f,encoding='utf8',newline='').read()
    if f.endswith('.py'):
        t=re.sub(r"(?<=[ ,{])'nob': '[^']*', ?",'',t)
        for x,y in (("GLBN = {'fcb'","GLBN = {'nob': 'nox.glb', 'fcb'"),("GUNS = {'fcb'","GUNS = {'nob': 'assets_uc_nox', 'fcb'"),("FULLRES = {'fcb'","FULLRES = {'nob', 'fcb'")): assert x in t,x; t=t.replace(x,y)
    else: assert "['fcb', 'cnb', 'brb'" in t,f; t=t.replace("['fcb', 'cnb', 'brb'","['nob', 'fcb', 'cnb', 'brb'")
    if f=='src/fp.js' and 'FPG.nob)' not in t:
        k="if (FPG.fcb) Object.assign(FPG.fcb"; assert k in t; t=t.replace(k,"if (FPG.nob) Object.assign(FPG.nob, { adsZ: 0.2, near: 0.03, zoom: 1.4 });\n"+k,1)
    open(f,'w',encoding='utf8',newline='').write(t)
t=open(F[3],encoding='utf8',newline='').read(); print('sights had nob:',re.findall(r".{30}\bnob\b.{60}",t)[:4])
if not re.search(r"STYLE = \{[^}]*\bnob:",t): t=t.replace("STYLE = { fcb: 'irons'","STYLE = { nob: 'irons', fcb: 'irons'")
open(F[3],'w',encoding='utf8',newline='').write(t); print(re.findall(r"STYLE = \{.{50}",t))
