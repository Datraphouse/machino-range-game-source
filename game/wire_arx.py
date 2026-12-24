import re,shutil
for f in ('src/anim.js','src/fp.js','src/optics3d.js','pack_series2.py'): shutil.copy(f,f+'.pre_arx')
rd=lambda f: open(f,encoding='utf8',newline='').read()
def wr(f,s): open(f,'w',encoding='utf8',newline='').write(s)
s=rd('src/anim.js'); i=s.index('  art: { label'); j=s.index('\n',i); L=s[i:j]
def sb(p,b):
    global L
    L,n=re.subn(p,b,L); assert n==1,p
sb(r", anchor: \[[^\]]*\]",', rcol: 0x8ad4ff, anchor: [-298.3, -77.4]'); sb(r"sight: \[[^\]]*\]",'sight: [-137.0, 57.0]')
sb(r"gcol: 0x60d8ff",'gcol: 0x8ad4ff'); sb(r"fcol: 0x60d8ff",'fcol: 0x8ad4ff'); sb(r"gcol2: 0xffc040",'gcol2: 0xffc458'); sb(r"mech: 'none'","mech: 'revolver', chambers: 6")
sb(r"parts: \{[^}]*\}","parts: { Trigger: 'trigger', Cylinder: 'cylinder', Hammer: 'aux' }")
sb(r"groups: \{[^}]*\}(, hide: \[[^\]]*\])?","groups: { "+", ".join("%s: '%s'"%(n,g) for g,ns in (('upper',['Muzzle','Daggers','Body','Rail','Guard','Sightf','GlowCyan','GlowAlt']),('lower',['Clamp','Scope','Ring','Strap','Offhand','Frame','Trigger','OpticGlass']),('attach',['Cylinder','Hammer','Grip'])) for n in ns)+" }, hide: []")
s=s[:i]+L+s[j:]; assert s.count(' art: 18,')==1; s=s.replace(' art: 18,','',1); assert s.count('art: 1.74')==1; s=s.replace('art: 1.74','art: 1.0'); wr('src/anim.js',s)
for f,a,b in (('src/fp.js',"NOTUN = new Set(['ana'","NOTUN = new Set(['art', 'ana'"),('src/optics3d.js',"['ana', 'abd', 'asr', 'wdm'","['art', 'ana', 'abd', 'asr', 'wdm'")):
    t=rd(f); assert t.count(a)==1,a; wr(f,t.replace(a,b))
t=rd('pack_series2.py'); t,k=re.subn(r"'art': ?'[^']*',? ?",'',t); print('removed',k)
for a,b in (("GLBN = {'ana'","GLBN = {'art': 'arx.glb', 'ana'"),("GUNS = {'ana'","GUNS = {'art': 'assets_uc_arx', 'ana'"),("FULLRES = {'ana'","FULLRES = {'art', 'ana'")): assert a in t,a; t=t.replace(a,b,1)
wr('pack_series2.py',t)
