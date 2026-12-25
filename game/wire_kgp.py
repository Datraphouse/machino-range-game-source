import re,shutil,os
F=['src/anim.js','src/fp.js','src/optics3d.js','src/sights.js','pack_series2.py']
for f in F:
    b=re.sub(r'(\.\w+)$',r'.pre_kgp\1',f)
    if not os.path.exists(b): shutil.copy(f,b)
a=open(F[0],encoding='utf8',newline='').read(); L=re.search(r'^  kgp: \{[^\r\n]*',a,re.M).group(0)
N='''  kgp: { label: "KINGSMAN PORTABLE — void over-under cannon", base: 'pistol', bd: 1, leg: 1, lfx: 1, env: 1.0, cls: 'hcannon', ltf: [-0.0004, 0.2701, -0.0491], pistolClass: 1, gcol: 0xb060ff, fcol: 0x9a4aff, gcol2: 0x30f0e0, gcol3: 0xb060ff, anchor: [-624, -88], muzzle: [0, 0], sight: [-489, 100], auto: 0, flash: 1.5, mag: 6, rate: 0.5, mech: 'none', carry: { Glow3: 'Cylinder' }, parts: { Trigger: 'trigger', Hammer: 'aux', Cylinder: 'cylinder' }, groups: { Tube: 'upper', Slab: 'upper', Rail: 'upper', Under: 'upper', Optic: 'upper', GlowCyan: 'upper', Glow2: 'upper', Glow3: 'upper', OpticGlass: 'upper', Frame: 'lower', Trigger: 'lower', Hammer: 'lower', Grip: 'lower', Cylinder: 'attach', Canister: 'attach' }, hide: [] },'''
a=a.replace(L,N); open(F[0],'w',encoding='utf8',newline='').write(a); print('tier',re.findall(r"\bkgp: *'?\w+'?",a)[:6])
for f in F[1:3]+[F[4]]:
    t=open(f,encoding='utf8',newline='').read()
    if f.endswith('.py'):
        t=re.sub(r"(?<=[ ,{])'kgp': '[^']*', ?",'',t)
        for x,y in (("GLBN = {'jsm'","GLBN = {'kgp': 'kgq.glb', 'jsm'"),("GUNS = {'jsm'","GUNS = {'kgp': 'assets_uc_kgq', 'jsm'"),("FULLRES = {'jsm'","FULLRES = {'kgp', 'jsm'")): assert x in t,x; t=t.replace(x,y)
    else: assert "['jsm', 'jkg', 'imc', 'hgg', 'gti', 'gdn', 'fou'" in t,f; t=t.replace("['jsm', 'jkg', 'imc', 'hgg', 'gti', 'gdn', 'fou'","['kgp', 'jsm', 'jkg', 'imc', 'hgg', 'gti', 'gdn', 'fou'")
    if f=='src/fp.js':
        print('FPG',re.findall(r"[^\n]*FPG\.kgp[^\n]*",t)[:3], re.findall(r"if \(FPG\.dkh\)[^\n]*",t)[:1]); k="if (FPG.ezm) Object.assign(FPG.ezm"; assert k in t
        if 'FPG.kgp)' not in t: t=t.replace(k,"if (FPG.kgp) Object.assign(FPG.kgp, { near: 0.03 });\n"+k,1)
    open(f,'w',encoding='utf8',newline='').write(t)
t=open(F[3],encoding='utf8',newline='').read(); print('sights had:',re.findall(r".{30}\bjsm\b.{60}",t)[:4])
if not re.search(r"STYLE = \{[^}]*\bkgp:",t): t=t.replace("STYLE = { jsm: 'irons'","STYLE = { kgp: 'irons', jsm: 'irons'")
open(F[3],'w',encoding='utf8',newline='').write(t); print(re.findall(r"STYLE = \{.{50}",t))
