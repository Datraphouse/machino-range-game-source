import re,shutil
for f in ('src/anim.js','src/fp.js','src/optics3d.js','pack_series2.py'): shutil.copy(f,f+'.pre_blx')
rd=lambda f: open(f,encoding='utf8',newline='').read()
def wr(f,s): open(f,'w',encoding='utf8',newline='').write(s)
s=rd('src/anim.js'); i=s.index('  bel: { label'); j=s.index('\n',i); L=s[i:j]
def sb(p,b):
    global L
    L,n=re.subn(p,b,L); assert n==1,p
sb(r"gcol: 0xff40c0, fcol: 0xff40c0","gcol: 0x52f0ec, fcol: 0xff4cc4, gcol2: 0xff4cc4, rk: 'shells'"); sb(r"anchor: \[[^\]]*\]","anchor: [-638.6, -125.9]"); sb(r"lt: \[[^\]]*\]",'lt: [-262, -92]'); sb(r"sight: \[[^\]]*\]",'sight: [-620, 48.5]')
sb(r"groups: \{[^}]*\}(, hide: \[[^\]]*\])?","groups: { "+", ".join("%s: '%s'"%(n,g) for g,ns in (('upper',['Muzzle','Rail','Shroud','GlowCyan','GlowAlt']),('lower',['Core','Receiver']),('attach',['Pump','Grip','Trigger','Stock'])) for n in ns)+" }, hide: []")
wr('src/anim.js',s[:i]+L+s[j:]); print(L)
for f,a,b in (('src/fp.js',"NOTUN = new Set(['bcb'","NOTUN = new Set(['bel', 'bcb'"),('src/optics3d.js',"['bcb', 'azz', 'asm', 'art'","['bel', 'bcb', 'azz', 'asm', 'art'")):
    t=rd(f); assert t.count(a)==1,a; wr(f,t.replace(a,b))
t=rd('pack_series2.py'); t,k=re.subn(r"'bel': ?'[^']*',? ?",'',t); print('removed',k)
for a,b in (("GLBN = {'bcb'","GLBN = {'bel': 'blx.glb', 'bcb'"),("GUNS = {'bcb'","GUNS = {'bel': 'assets_uc_blx', 'bcb'"),("FULLRES = {'bcb'","FULLRES = {'bel', 'bcb'")): assert a in t,a; t=t.replace(a,b,1)
wr('pack_series2.py',t)
