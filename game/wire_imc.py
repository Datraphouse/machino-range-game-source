import re,shutil,os
F=['src/anim.js','src/fp.js','src/optics3d.js','src/sights.js','pack_series2.py']
for f in F:
    b=re.sub(r'(\.\w+)$',r'.pre_imc\1',f)
    if not os.path.exists(b): shutil.copy(f,b)
a=open(F[0],encoding='utf8',newline='').read(); L=re.search(r'^  imc: \{[^\r\n]*',a,re.M).group(0)
N='''  imc: { label: "IMPROVISED COUNTERMEASURES — cobalt crystal SMG", base: 'rifle', bd: 1, leg: 1, lfx: 1, env: 0.95, cls: 'smg', gcol: 0x38ecdc, fcol: 0x38ecdc, gcol2: 0xb060ff, anchor: [-388, -112], lt: [-262, -112], muzzle: [0, 0], sight: [-337, 81], auto: 1, flash: 0.8, mag: 32, rate: 0.085, mech: 'none', parts: { Trigger: 'trigger', Magazine: 'mag' }, groups: { Barrel: 'upper', Frame: 'upper', Body: 'upper', GlowCyan: 'upper', Glow2: 'upper', OpticGlass: 'upper', Sight: 'upper', Receiver: 'lower', Grip: 'lower', Lower: 'lower', Trigger: 'lower', Magazine: 'lower', Stock: 'attach', Pod: 'attach', Foregrip: 'attach' }, hide: [] },'''
a=a.replace(L,N); open(F[0],'w',encoding='utf8',newline='').write(a); print('tier',re.findall(r"\bimc: *'?\w+'?",a)[:6])
for f in F[1:3]+[F[4]]:
    t=open(f,encoding='utf8',newline='').read()
    if f.endswith('.py'):
        t=re.sub(r"(?<=[ ,{])'imc': '[^']*', ?",'',t)
        for x,y in (("GLBN = {'hgg'","GLBN = {'imc': 'imq.glb', 'hgg'"),("GUNS = {'hgg'","GUNS = {'imc': 'assets_uc_imq', 'hgg'"),("FULLRES = {'hgg'","FULLRES = {'imc', 'hgg'")): assert x in t,x; t=t.replace(x,y)
    else: assert "['hgg', 'gti', 'gdn', 'fou'" in t,f; t=t.replace("['hgg', 'gti', 'gdn', 'fou'","['imc', 'hgg', 'gti', 'gdn', 'fou'")
    if f=='src/fp.js':
        print('FPG',re.findall(r"[^\n]*FPG\.imc[^\n]*",t)[:3], re.findall(r"if \(FPG\.dkh\)[^\n]*",t)[:1]); k="if (FPG.ezm) Object.assign(FPG.ezm"; assert k in t
        if 'FPG.imc)' not in t: t=t.replace(k,"if (FPG.imc) Object.assign(FPG.imc, { near: 0.03 });\n"+k,1)
    open(f,'w',encoding='utf8',newline='').write(t)
t=open(F[3],encoding='utf8',newline='').read(); print('sights had:',re.findall(r".{30}\bimc\b.{60}",t)[:4])
if not re.search(r"STYLE = \{[^}]*\bimc:",t): t=t.replace("STYLE = { hgg: 'scope'","STYLE = { imc: 'holo', hgg: 'scope'")
open(F[3],'w',encoding='utf8',newline='').write(t); print(re.findall(r"STYLE = \{.{50}",t))
