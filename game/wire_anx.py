import re,shutil
for f in ('src/anim.js','src/fp.js','src/optics3d.js','pack_series2.py'): shutil.copy(f,f+'.pre_anx')
rd=lambda f: open(f,encoding='utf8',newline='').read()
def wr(f,s): open(f,'w',encoding='utf8',newline='').write(s)
s=rd('src/anim.js'); i=s.index('  ana: { label'); j=s.index('\n',i); L=s[i:j]
def sb(p,b):
    global L
    L,n=re.subn(p,b,L); assert n==1,p
sb(r", anchor: \[[^\]]*\]",', rk: \'shells\', rcol: 0xe2a4ff, anchor: [-664.8, -125.5]'); sb(r"lt: \[[^\]]*\]",'lt: [-200.6, -84.6]'); sb(r"sight: \[[^\]]*\]",'sight: [-452.1, 72.4]'); sb(r"muzzle: \[[^\]]*\]",'muzzle: [8, 0]')
sb(r"gcol: 0xa040ff",'gcol: 0xa236ff'); sb(r"gcol2: 0x9060ff",'gcol2: 0xe2a4ff')
sb(r"groups: \{[^}]*\}(, hide: \[[^\]]*\])?","groups: { "+", ".join("%s: '%s'"%(n,g) for g,ns in (('upper',['Brake','Nose','Collar','Shroud','Core','Pump','GlowCyan','GlowAlt']),('lower',['Tube','Receiver','Gems','Rail','Optic','Trigger','Lower','OpticGlass']),('attach',['Stock','Butt','Grip'])) for n in ns)+" }, hide: []")
wr('src/anim.js',s[:i]+L+s[j:])
for f,a,b in (('src/fp.js',"NOTUN = new Set(['abd'","NOTUN = new Set(['ana', 'abd'"),('src/optics3d.js',"['abd', 'asr', 'wdm', 'wke', 'vsp', 'thc'","['ana', 'abd', 'asr', 'wdm', 'wke', 'vsp', 'thc'")):
    t=rd(f); assert t.count(a)==1,a; wr(f,t.replace(a,b))
t=rd('pack_series2.py'); t,k=re.subn(r"'ana': ?'[^']*',? ?",'',t); print('removed',k)
for a,b in (("GLBN = {'abd'","GLBN = {'ana': 'anx.glb', 'abd'"),("GUNS = {'abd'","GUNS = {'ana': 'assets_uc_anx', 'abd'"),("FULLRES = {'abd'","FULLRES = {'ana', 'abd'")): assert a in t,a; t=t.replace(a,b,1)
wr('pack_series2.py',t)
