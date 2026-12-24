import re,shutil
for f in ('src/anim.js','src/fp.js','src/optics3d.js','pack_series2.py'): shutil.copy(f,f+'.pre_azx')
rd=lambda f: open(f,encoding='utf8',newline='').read()
def wr(f,s): open(f,'w',encoding='utf8',newline='').write(s)
s=rd('src/anim.js'); i=s.index('  azz: { label'); j=s.index('\n',i); L=s[i:j]
def sb(p,b):
    global L
    L,n=re.subn(p,b,L); assert n==1,p
sb(r", anchor: \[[^\]]*\]",", rcol: 0xb43cff, gcol2: 0xff3ca0, anchor: [-918, -125.3]"); sb(r"lt: \[[^\]]*\]",'magAx: [0, 0, -1], magH: 0.13, lt: [-556, -120.8]');  # muzzle [-3, 2] set after __muz sb(r"sight: \[[^\]]*\]",'sight: [-730.5, 99.4]')
sb(r", magAx: \[0, 0, -1\], magH: 0.1",''); sb(r"mech: 'none'","mech: 'bolt'"); sb(r"parts: \{[^}]*\}","parts: { Drum: 'mag', Trigger: 'trigger', Bolt: 'bolt' }")
sb(r"groups: \{[^}]*\}(, hide: \[[^\]]*\])?","groups: { "+", ".join("%s: '%s'"%(n,g) for g,ns in (('upper',['Muzzle','Housing','Cover','Panel','Core','Lattice','Ram','GlowCyan','GlowAlt']),('lower',['Rail','Fore','Cell','Receiver','Toprail','Sight','OpticGlass']),('attach',['Drum','Stock','Grip','Trigger','Bolt'])) for n in ns)+" }, hide: []")
wr('src/anim.js',s[:i]+L+s[j:])
for f,a,b in (('src/fp.js',"NOTUN = new Set(['asm'","NOTUN = new Set(['azz', 'asm'"),('src/optics3d.js',"['asm', 'art', 'ana', 'abd', 'asr'","['azz', 'asm', 'art', 'ana', 'abd', 'asr'")):
    t=rd(f); assert t.count(a)==1,a; wr(f,t.replace(a,b))
t=rd('pack_series2.py'); t,k=re.subn(r"'azz': ?'[^']*',? ?",'',t); print('removed',k)
for a,b in (("GLBN = {'asm'","GLBN = {'azz': 'azx.glb', 'asm'"),("GUNS = {'asm'","GUNS = {'azz': 'assets_uc_azx', 'asm'"),("FULLRES = {'asm'","FULLRES = {'azz', 'asm'")): assert a in t,a; t=t.replace(a,b,1)
wr('pack_series2.py',t)
