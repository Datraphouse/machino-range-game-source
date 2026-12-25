import re,shutil,os
F=['src/anim.js','src/fp.js','src/optics3d.js','src/sights.js','pack_series2.py']
for f in F:
    b=re.sub(r'(\.\w+)$',r'.pre_jsm\1',f)
    if not os.path.exists(b): shutil.copy(f,b)
a=open(F[0],encoding='utf8',newline='').read(); L=re.search(r'^  jsm: \{[^\r\n]*',a,re.M).group(0)
N='''  jsm: { label: "JERUSULEM — chameleon skeletal PDW", base: 'rifle', bd: 1, leg: 1, lfx: 1, env: 0.95, cls: 'smg', gcol: 0x30f0e0, fcol: 0x30f0e0, gcol2: 0xc8a058, anchor: [-364, -84], lt: [-200, -112], muzzle: [0, 0], sight: [-330, 96], auto: 1, flash: 0.9, mag: 30, rate: 13, mech: 'none', parts: { Trigger: 'trigger', Magazine: 'mag' }, groups: { Barrel: 'upper', Front: 'upper', Shell: 'upper', Core: 'upper', Sight: 'upper', GlowCyan: 'upper', OpticGlass: 'upper', Frame: 'lower', Grip: 'lower', Insert: 'lower', Trigger: 'lower', Magazine: 'lower', Pad: 'attach' }, hide: [] },'''
a=a.replace(L,N); open(F[0],'w',encoding='utf8',newline='').write(a); print('tier',re.findall(r"\bjsm: *'?\w+'?",a)[:6])
for f in F[1:3]+[F[4]]:
    t=open(f,encoding='utf8',newline='').read()
    if f.endswith('.py'):
        t=re.sub(r"(?<=[ ,{])'jsm': '[^']*', ?",'',t)
        for x,y in (("GLBN = {'jkg'","GLBN = {'jsm': 'jsq.glb', 'jkg'"),("GUNS = {'jkg'","GUNS = {'jsm': 'assets_uc_jsq', 'jkg'"),("FULLRES = {'jkg'","FULLRES = {'jsm', 'jkg'")): assert x in t,x; t=t.replace(x,y)
    else: assert "['jkg', 'imc', 'hgg', 'gti', 'gdn', 'fou'" in t,f; t=t.replace("['jkg', 'imc', 'hgg', 'gti', 'gdn', 'fou'","['jsm', 'jkg', 'imc', 'hgg', 'gti', 'gdn', 'fou'")
    if f=='src/fp.js':
        print('FPG',re.findall(r"[^\n]*FPG\.jsm[^\n]*",t)[:3], re.findall(r"if \(FPG\.dkh\)[^\n]*",t)[:1]); k="if (FPG.ezm) Object.assign(FPG.ezm"; assert k in t
        if 'FPG.jsm)' not in t: t=t.replace(k,"if (FPG.jsm) Object.assign(FPG.jsm, { near: 0.03 });\n"+k,1)
    open(f,'w',encoding='utf8',newline='').write(t)
t=open(F[3],encoding='utf8',newline='').read(); print('sights had:',re.findall(r".{30}\bjkg\b.{60}",t)[:4])
if not re.search(r"STYLE = \{[^}]*\bjsm:",t): t=t.replace("STYLE = { jkg: 'irons'","STYLE = { jsm: 'irons', jkg: 'irons'")
open(F[3],'w',encoding='utf8',newline='').write(t); print(re.findall(r"STYLE = \{.{50}",t))
