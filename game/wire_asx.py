import re,shutil
for f in ('src/anim.js','src/fp.js','src/optics3d.js','pack_series2.py'): shutil.copy(f,f+'.pre_asx')
rd=lambda f: open(f,encoding='utf8',newline='').read()
def wr(f,s): open(f,'w',encoding='utf8',newline='').write(s)
s=rd('src/anim.js'); i=s.index('  asr: { label'); j=s.index('\n',i); L=s[i:j]
def sb(p,b):
    global L
    L,n=re.subn(p,b,L); assert n==1,p
sb(r", anchor: \[[^\]]*\]",', rcol: 0xff3a3a, anchor: [-922.9, -101.1]'); sb(r"lt: \[[^\]]*\]",'lt: [-446.3, -68.0]'); sb(r"sight: \[[^\]]*\]",'sight: [-548.0, 64.7]'); sb(r"muzzle: \[[^\]]*\]",'muzzle: [3.8, 0]')
sb(r"groups: \{[^}]*\}(, hide: \[[^\]]*\])?","groups: { "+", ".join("%s: '%s'"%(n,g) for g,ns in (('upper',['Brake','Barrel','Cap','Handguard','GlowCyan','GlowAlt','OpticGlass']),('lower',['Strap','Receiver','Bolt','Mag','Trigger']),('attach',['Frame','Stock','Scope','Cell'])) for n in ns)+" }, hide: []"); sb(r"mech: '[^']*'","mech: 'bolt'"); sb(r"parts: \{[^}]*\}","parts: { Mag: 'mag', Trigger: 'trigger', Bolt: 'bolt' }")
wr('src/anim.js',s[:i]+L+s[j:])
for f,a,b in (('src/fp.js',"NOTUN = new Set(['wdm'","NOTUN = new Set(['asr', 'wdm'"),('src/optics3d.js',"['wdm', 'wke', 'vsp', 'thc'","['asr', 'wdm', 'wke', 'vsp', 'thc'")):
    t=rd(f); assert t.count(a)==1,a; wr(f,t.replace(a,b))
t=rd('pack_series2.py'); t,k=re.subn(r"'asr': ?'[^']*',? ?",'',t); print('removed',k)
for a,b in (("GLBN = {'wdm'","GLBN = {'asr': 'asx.glb', 'wdm'"),("GUNS = {'wdm'","GUNS = {'asr': 'assets_uc_asx', 'wdm'"),("FULLRES = {'wdm'","FULLRES = {'asr', 'wdm'")): assert a in t,a; t=t.replace(a,b,1)
wr('pack_series2.py',t)
