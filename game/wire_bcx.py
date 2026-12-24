import re,shutil
for f in ('src/anim.js','src/fp.js','src/optics3d.js','pack_series2.py'): shutil.copy(f,f+'.pre_bcx')
rd=lambda f: open(f,encoding='utf8',newline='').read()
def wr(f,s): open(f,'w',encoding='utf8',newline='').write(s)
s=rd('src/anim.js'); i=s.index('  bcb: { label'); j=s.index('\n',i); L=s[i:j]
def sb(p,b):
    global L
    L,n=re.subn(p,b,L); assert n==1,p
sb(r", anchor: \[[^\]]*\]",", rcol: 0xffc248, anchor: [-581.2, -108.2]"); sb(r"lt: \[[^\]]*\]",'magAx: [0, 0, -1], magH: 0.12, lt: [-197.8, -130]'); sb(r"sight: \[[^\]]*\]",'sight: [-208, 98]')
sb(r", magAx: \[0, 0, -1\], magH: 0.139",''); sb(r", carry: \{[^}]*\}",'')
sb(r"groups: \{[^}]*\}(, hide: \[[^\]]*\])?","groups: { "+", ".join("%s: '%s'"%(n,g) for g,ns in (('upper',['Head','Jaw','Muzzle','Wings','Hood','GlowCyan','GlowAlt']),('lower',['Body','Core','Bar','Rail','Rolls','Sight','OpticGlass']),('attach',['Drum','Latch','Receiver','Fore','Stock','Grip','Trigger'])) for n in ns)+" }, hide: []")
wr('src/anim.js',s[:i]+L+s[j:])
for f,a,b in (('src/fp.js',"NOTUN = new Set(['azz'","NOTUN = new Set(['bcb', 'azz'"),('src/optics3d.js',"['azz', 'asm', 'art'","['bcb', 'azz', 'asm', 'art'")):
    t=rd(f); assert t.count(a)==1,a; wr(f,t.replace(a,b))
t=rd('pack_series2.py'); t,k=re.subn(r"'bcb': ?'[^']*',? ?",'',t); print('removed',k)
for a,b in (("GLBN = {'azz'","GLBN = {'bcb': 'bcx.glb', 'azz'"),("GUNS = {'azz'","GUNS = {'bcb': 'assets_uc_bcx', 'azz'"),("FULLRES = {'azz'","FULLRES = {'bcb', 'azz'")): assert a in t,a; t=t.replace(a,b,1)
wr('pack_series2.py',t)
