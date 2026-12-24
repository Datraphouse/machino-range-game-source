import re,shutil
for f in ('src/anim.js','src/fp.js','src/optics3d.js','pack_series2.py'): shutil.copy(f,f+'.pre_amx')
rd=lambda f: open(f,encoding='utf8',newline='').read()
def wr(f,s): open(f,'w',encoding='utf8',newline='').write(s)
s=rd('src/anim.js'); i=s.index('  asm: { label'); j=s.index('\n',i); L=s[i:j]
def sb(p,b):
    global L
    L,n=re.subn(p,b,L); assert n==1,p
sb(r", anchor: \[[^\]]*\]",", rcol: 0x7cff7a, gcol2: 0xffb040, anchor: [-1043.4, -66.8]"); sb(r"lt: \[[^\]]*\]",'lt: [-700, -90]'); sb(r"sight: \[[^\]]*\]",'sight: [-900, 65]'); sb(r"muzzle: \[[^\]]*\]",'muzzle: [0, 0]')
sb(r"mech: 'none'","mech: 'bolt'"); sb(r"parts: \{[^}]*\}","parts: { Magazine: 'mag', Trigger: 'trigger', Bolt: 'bolt' }")
sb(r"groups: \{[^}]*\}(, hide: \[[^\]]*\])?","groups: { "+", ".join("%s: '%s'"%(n,g) for g,ns in (('upper',['Hood','Underrail','Collar','Barrel','Frontguard','Wings','Deck','GlowCyan','GlowAlt']),('lower',['Handguard','Canister','Struts','Receiver','Scope','OpticGlass']),('attach',['Magazine','Trigger','Guard','Bolt','Stock'])) for n in ns)+" }, hide: []")
wr('src/anim.js',s[:i]+L+s[j:])
for f,a,b in (('src/fp.js',"NOTUN = new Set(['art'","NOTUN = new Set(['asm', 'art'"),('src/optics3d.js',"['art', 'ana', 'abd', 'asr'","['asm', 'art', 'ana', 'abd', 'asr'")):
    t=rd(f); assert t.count(a)==1,a; wr(f,t.replace(a,b))
t=rd('src/fp.js'); a="if (FPG.abd) FPG.abd.pip"; assert t.count(a)==1; k=t.index(a); wr('src/fp.js',t[:k]+"if (FPG.asm) FPG.asm.pip = { r: 0.0132, zoom: 5.5, col: 0x7cff7a };   // Asmodeus: 28 mm round eyepiece\n"+t[k:])
t=rd('pack_series2.py'); t,k=re.subn(r"'asm': ?'[^']*',? ?",'',t); print('removed',k)
for a,b in (("GLBN = {'art'","GLBN = {'asm': 'amx.glb', 'art'"),("GUNS = {'art'","GUNS = {'asm': 'assets_uc_amx', 'art'"),("FULLRES = {'art'","FULLRES = {'asm', 'art'")): assert a in t,a; t=t.replace(a,b,1)
wr('pack_series2.py',t)
