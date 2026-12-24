import re,shutil,os
F=['src/anim.js','src/fp.js','src/optics3d.js','src/sights.js','pack_series2.py']
for f in F:
    b=re.sub(r'(\.\w+)$',r'.pre_fcb\1',f)
    if not os.path.exists(b): shutil.copy(f,b)
a=open(F[0],encoding='utf8',newline='').read(); L=re.search(r'^  fcb: \{[^\r\n]*',a,re.M).group(0)
N='''  fcb: { label: "FACE BLASTER — plasma pump shotgun", base: 'shotgun', bd: 1, leg: 1, lfx: 1, env: 0.6, cls: 'pump', gcol: 0x7a2cff, fcol: 0x9a40ff, gcol2: 0xeab0ff, gcol3: 0xffa030, anchor: [-655, -115], lt: [-190, -72], muzzle: [2, 0], sight: [-596, 39.8], auto: 0, flash: 2.4, mag: 6, rate: 1.0, mech: 'pump', pumpT: 0.05, parts: { Trigger: 'trigger', Pump: 'pump' }, groups: { Shroud: 'upper', Barrel: 'upper', Upper: 'upper', Sight: 'upper', GlowCyan: 'upper', Glow2: 'upper', Glow3: 'upper', Lower: 'lower', Bolt: 'lower', Grip: 'lower', Trigger: 'lower', Pump: 'lower', MagTube: 'lower', Collar: 'attach', Stock: 'attach' }, hide: [] },'''
a=a.replace(L,N)
x="else if (n.startsWith('Glow') && cfg.lfx) {"; assert a.count(x)==1
if 'gcol3)' not in a: a=a.replace(x,"else if (/^Glow3/.test(n) && cfg.gcol3) { o.material = lfxMat(name, 'glow3', cfg.gcol3); o.castShadow = false; }   // Glow3: steady third colour\n      "+x)
open(F[0],'w',encoding='utf8',newline='').write(a); print('tier',re.findall(r"\bfcb: *'?\w+'?",a)[:6])
for f in F[1:3]+[F[4]]:
    t=open(f,encoding='utf8',newline='').read()
    if f.endswith('.py'):
        t=re.sub(r"(?<=[ ,{])'fcb': '[^']*', ?",'',t)
        for x,y in (("GLBN = {'cnb'","GLBN = {'fcb': 'fcz.glb', 'cnb'"),("GUNS = {'cnb'","GUNS = {'fcb': 'assets_uc_fcz', 'cnb'"),("FULLRES = {'cnb'","FULLRES = {'fcb', 'cnb'")): assert x in t,x; t=t.replace(x,y)
    else: assert "['cnb', 'brb', 'bdl'" in t,f; t=t.replace("['cnb', 'brb', 'bdl'","['fcb', 'cnb', 'brb', 'bdl'")
    if f=='src/fp.js':
        k="if (FPG.cnb) Object.assign(FPG.cnb"; assert k in t; t=t.replace(k,"if (FPG.fcb) Object.assign(FPG.fcb, { adsZ: 0.19, near: 0.03, zoom: 1.4 });\n"+k,1)
    open(f,'w',encoding='utf8',newline='').write(t)
t=open(F[3],encoding='utf8',newline='').read(); print('sights had fcb:',re.findall(r".{30}\bfcb\b.{40}",t)[:4])
if not re.search(r"STYLE = \{[^}]*\bfcb:",t): t=t.replace("STYLE = { cnb: 'irons'","STYLE = { fcb: 'irons', cnb: 'irons'")
open(F[3],'w',encoding='utf8',newline='').write(t); print(re.findall(r"STYLE = \{.{50}",t))
