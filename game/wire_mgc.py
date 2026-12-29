import re
def sub(f,a,b):
    s=open(f,encoding='utf8',newline='').read(); assert s.count(a)==1,(f,s.count(a),a[:60]); return s.replace(a,b)
s=open('src/anim.js',encoding='utf8',newline='').read()
i=s.index('  mgc: { label: "MAGMA CANNON'); j=s.index('\n',i)
new='''  mgc: { label: "MAGMA CANNON — Mythic volcanic pump shotgun", base: 'rifle', bd: 1, leg: 1, lfx: 1, env: 0.95, f90: 0.09, lux: 1, cls: 'pump', gcol: 0xffa626, fcol: 0xff7a18, gcol2: 0xff4a08, gcol3: 0xd02404, anchor: [-722.0, -146.0], lt: [-318.0, -138.0], muzzle: [0, 0], sight: [-645.0, 53.5], auto: 0, flash: 2.6, mag: 5, rate: 0.85, mech: 'pump', parts: { Slide: 'pump', Trigger: 'trigger' }, groups: { Rail: 'upper', Muzzle: 'upper', Receiver: 'upper', GlowCyan: 'upper', Glow2: 'upper', Glow3: 'upper', Chin: 'lower', Body: 'lower', Slide: 'lower', Tube: 'lower', SpinCore: 'lower', Frame: 'attach', Trigger: 'attach', Grip: 'attach', Stock: 'attach' }, hide: [] },'''
s=s[:i]+new+s[j:].lstrip('\r') if s[j-1]!='\r' else s[:i]+new+s[j-1:]
i=s.index('  mgc: { vents:'); j=s.index(' };',i)
s=s[:i]+'''  mgc: { vents: [[-78, 29, 2, 28, 7, 1.2], [-157, 29, 2, 28, 7, 1.2], [-240, 29, 2, 28, 7, 1.2], [-322, 29, 2, 26, 7, 1.2],
    [-124, 40, -64, 34, 14, 0.5], [-575, 28, -50, 60, 18, 0.6], [-18, 7, 40, 8, 6, 0.4]], rate: 130, burst: 110, N: 1000, sz: 0.34, sp: 0.35 }'''+s[j:]
assert s.count(', mgc: -50')==1; s=s.replace(', mgc: -50',''); open('src/anim.js','w',encoding='utf8',newline='').write(s)
o=sub('src/fp.js'," mgc: [['SpinCore', 'flick']],",""); open('src/fp.js','w',encoding='utf8',newline='').write(o)
o=sub('src/sights.js',"ltl: 'own',","ltl: 'own', mgc: 'own',"); open('src/sights.js','w',encoding='utf8',newline='').write(o)
p=open('pack_series2.py',encoding='utf8',newline='').read()
for a,b in (("GLBN = {","'mgc': 'mgw.glb', "),("GUNS = {","'mgc': 'assets_uc_mgw', "),("FULLRES = {","'mgc', ")): assert p.count(a)==1,a; p=p.replace(a,a+b)
open('pack_series2.py','w',encoding='utf8',newline='').write(p); print('wired')
