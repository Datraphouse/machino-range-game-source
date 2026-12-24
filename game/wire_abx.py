import re,shutil
for f in ('src/anim.js','src/fp.js','src/optics3d.js','pack_series2.py'): shutil.copy(f,f+'.pre_abx')
rd=lambda f: open(f,encoding='utf8',newline='').read()
def wr(f,s): open(f,'w',encoding='utf8',newline='').write(s)
s=rd('src/anim.js'); i=s.index('  abd: { label'); j=s.index('\n',i); L=s[i:j]
def sb(p,b):
    global L
    L,n=re.subn(p,b,L); assert n==1,p
sb(r", anchor: \[[^\]]*\]",', rk: \'rear\', rcol: 0xcf6cff, anchor: [-820.4, -128.0]'); sb(r"lt: \[[^\]]*\]",'lt: [-484.8, -73.9]'); sb(r"sight: \[[^\]]*\]",'sight: [-776.0, 83.0]'); sb(r"muzzle: \[[^\]]*\]",'muzzle: [-6, 0]')
sb(r"groups: \{[^}]*\}(, hide: \[[^\]]*\])?","groups: { "+", ".join("%s: '%s'"%(n,g) for g,ns in (('upper',['Barrel','Shroud','Pod','Handguard','Underrail','Toprail','GlowCyan']),('lower',['Core','Receiver','Scope','Bolt','Trigger']),('attach',['Magwell','Frame','Stock','Butt','Mag'])) for n in ns)+" }, hide: []"); sb(r"mech: '[^']*'","mech: 'bolt'"); sb(r"parts: \{[^}]*\}","parts: { Mag: 'mag', Trigger: 'trigger', Bolt: 'bolt' }")
wr('src/anim.js',s[:i]+L+s[j:])
for f,a,b in (('src/fp.js',"NOTUN = new Set(['asr'","NOTUN = new Set(['abd', 'asr'"),('src/fp.js',"for (const g of ['fal', 'vsp', 'wdm',","for (const g of ['fal', 'vsp', 'wdm', 'abd',"),('src/optics3d.js',"['asr', 'wdm', 'wke', 'vsp', 'thc'","['abd', 'asr', 'wdm', 'wke', 'vsp', 'thc'")):
    t=rd(f); assert t.count(a)==1,a; wr(f,t.replace(a,b))
t=rd('pack_series2.py'); t,k=re.subn(r"'abd': ?'[^']*',? ?",'',t); print('removed',k)
for a,b in (("GLBN = {'asr'","GLBN = {'abd': 'abx.glb', 'asr'"),("GUNS = {'asr'","GUNS = {'abd': 'assets_uc_abx', 'asr'"),("FULLRES = {'asr'","FULLRES = {'abd', 'asr'")): assert a in t,a; t=t.replace(a,b,1)
wr('pack_series2.py',t)
