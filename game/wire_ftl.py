import re,shutil,os
F=['src/anim.js','src/fp.js','src/optics3d.js','src/sights.js','pack_series2.py']
for f in F:
    b=re.sub(r'(\.\w+)$',r'.pre_ftl\1',f)
    if not os.path.exists(b): shutil.copy(f,b)
a=open(F[0],encoding='utf8',newline='').read(); L=re.search(r'^  ftl: \{[^\r\n]*',a,re.M).group(0)
N='''  ftl: { label: "FINE TOOLED — engraved teal & brass SMG", base: 'rifle', bd: 1, leg: 1, lfx: 1, env: 0.95, cls: 'smg', gcol: 0x40f0e8, fcol: 0x30f0ff, gcol2: 0x80ffe0, shell: 0x9fe8e4, shellA: 0.2, ltf: [-0.010, 0, 0], anchor: [-342, -120], lt: [-172, -112], muzzle: [0, 0], sight: [-272, 90.8], auto: 1, flash: 0.5, mag: 32, rate: 0.07, mech: 'none', parts: { Mag: 'mag', Trigger: 'trigger' }, groups: { Barrel: 'upper', Shroud: 'upper', Rail: 'upper', Receiver: 'upper', GlowCyan: 'upper', Glow2: 'upper', OpticGlass: 'upper', GlassTubes: 'upper', Pod: 'lower', Scope: 'lower', Foregrip: 'lower', Trigger: 'lower', Guard: 'lower', Grip: 'attach', Mag: 'attach', Stock: 'attach', Strap: 'attach' }, hide: [] },'''
a=a.replace(L,N); open(F[0],'w',encoding='utf8',newline='').write(a); print('tier',re.findall(r"\bftl: *'?\w+'?",a)[:6])
for f in F[1:3]+[F[4]]:
    t=open(f,encoding='utf8',newline='').read()
    if f.endswith('.py'):
        t=re.sub(r"(?<=[ ,{])'ftl': '[^']*', ?",'',t)
        for x,y in (("GLBN = {'ezm'","GLBN = {'ftl': 'ftx.glb', 'ezm'"),("GUNS = {'ezm'","GUNS = {'ftl': 'assets_uc_ftx', 'ezm'"),("FULLRES = {'ezm'","FULLRES = {'ftl', 'ezm'")): assert x in t,x; t=t.replace(x,y)
    else: assert "['ezm', 'dkh', 'ddo'" in t,f; t=t.replace("['ezm', 'dkh', 'ddo'","['ftl', 'ezm', 'dkh', 'ddo'")
    if f=='src/fp.js':
        print('FPG',re.findall(r"[^\n]*FPG\.ftl[^\n]*",t)[:3], re.findall(r"if \(FPG\.dkh\)[^\n]*",t)[:1]); k="if (FPG.ezm) Object.assign(FPG.ezm"; assert k in t
        if 'FPG.ftl)' not in t: t=t.replace(k,"if (FPG.ftl) Object.assign(FPG.ftl, { near: 0.03 });\n"+k,1)
    open(f,'w',encoding='utf8',newline='').write(t)
t=open(F[3],encoding='utf8',newline='').read(); print('sights had:',re.findall(r".{30}\bftl\b.{60}",t)[:4])
if not re.search(r"STYLE = \{[^}]*\bftl:",t): t=t.replace("STYLE = { ezm: 'irons'","STYLE = { ftl: 'scope', ezm: 'irons'")
open(F[3],'w',encoding='utf8',newline='').write(t); print(re.findall(r"STYLE = \{.{50}",t))
