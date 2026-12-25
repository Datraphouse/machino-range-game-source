import re,shutil,os
F=['src/anim.js','src/fp.js','src/optics3d.js','src/sights.js','pack_series2.py']
for f in F:
    b=re.sub(r'(\.\w+)$',r'.pre_jkg\1',f)
    if not os.path.exists(b): shutil.copy(f,b)
a=open(F[0],encoding='utf8',newline='').read(); L=re.search(r'^  jkg: \{[^\r\n]*',a,re.M).group(0)
N='''  jkg: { label: "JACKKER GUN — navy & gold carbine", base: 'rifle', bd: 1, leg: 1, lfx: 1, env: 0.95, cls: 'ar', gcol: 0x30e8e0, fcol: 0x30e8e0, gcol2: 0x108c94, anchor: [-582, -88], lt: [-255, -44], muzzle: [0, 0], sight: [-599, 82], auto: 1, flash: 1.0, mag: 30, rate: 10, mech: 'none', parts: { Trigger: 'trigger', Magazine: 'mag' }, groups: { Barrel: 'upper', Gas: 'upper', Rails: 'upper', Handguard: 'upper', GlowCyan: 'upper', Glow2: 'upper', OpticGlass: 'upper', Optic: 'upper', Receiver: 'lower', Lower: 'lower', Grip: 'lower', Trigger: 'lower', Magazine: 'lower', Endplate: 'attach', Stock: 'attach' }, hide: [] },'''
a=a.replace(L,N); open(F[0],'w',encoding='utf8',newline='').write(a); print('tier',re.findall(r"\bjkg: *'?\w+'?",a)[:6])
for f in F[1:3]+[F[4]]:
    t=open(f,encoding='utf8',newline='').read()
    if f.endswith('.py'):
        t=re.sub(r"(?<=[ ,{])'jkg': '[^']*', ?",'',t)
        for x,y in (("GLBN = {'imc'","GLBN = {'jkg': 'jkq.glb', 'imc'"),("GUNS = {'imc'","GUNS = {'jkg': 'assets_uc_jkq', 'imc'"),("FULLRES = {'imc'","FULLRES = {'jkg', 'imc'")): assert x in t,x; t=t.replace(x,y)
    else: assert "['imc', 'hgg', 'gti', 'gdn', 'fou'" in t,f; t=t.replace("['imc', 'hgg', 'gti', 'gdn', 'fou'","['jkg', 'imc', 'hgg', 'gti', 'gdn', 'fou'")
    if f=='src/fp.js':
        print('FPG',re.findall(r"[^\n]*FPG\.jkg[^\n]*",t)[:3], re.findall(r"if \(FPG\.dkh\)[^\n]*",t)[:1]); k="if (FPG.ezm) Object.assign(FPG.ezm"; assert k in t
        if 'FPG.jkg)' not in t: t=t.replace(k,"if (FPG.jkg) Object.assign(FPG.jkg, { near: 0.03 });\n"+k,1)
    open(f,'w',encoding='utf8',newline='').write(t)
t=open(F[3],encoding='utf8',newline='').read(); print('sights had:',re.findall(r".{30}\bjkg\b.{60}",t)[:4])
if not re.search(r"STYLE = \{[^}]*\bjkg:",t): t=t.replace("STYLE = { imc: 'holo'","STYLE = { jkg: 'irons', imc: 'holo'")
open(F[3],'w',encoding='utf8',newline='').write(t); print(re.findall(r"STYLE = \{.{50}",t))
