import re,shutil
for f in ('src/anim.js','src/fp.js','src/optics3d.js','pack_series2.py'): shutil.copy(f,f+'.pre_hnx')
rd=lambda f: open(f,encoding='utf8',newline='').read()
def wr(f,s): open(f,'w',encoding='utf8',newline='').write(s)
s=rd('src/anim.js'); i=s.index('  hns: { label'); j=s.index('\n',i); L=s[i:j]
def sb(p,b):
    global L
    L,n=re.subn(p,b,L); assert n==1,p
sb(r", anchor: \[[^\]]*\]",', rcol: 0x50f4f0, anchor: [-894.4, -139.5]'); sb(r"lt: \[[^\]]*\]",'lt: [-494.1, -118.9]'); sb(r"sight: \[[^\]]*\]",'sight: [-669.2, 79.5]')
sb(r"groups: \{[^}]*\}, hide: \[[^\]]*\]","groups: { Barrel: 'upper', Shroud: 'upper', Rails: 'upper', Emitter: 'upper', Cowl: 'upper', Sight: 'upper', GlowCyan: 'upper', OpticFrostHolo: 'upper', Light: 'lower', Pump: 'lower', Receiver: 'lower', Lower: 'lower', Trigger: 'lower', Grip: 'attach', Stock: 'attach' }, hide: []")
s=s[:i]+L+s[j:]; wr('src/anim.js',s); print(L)
f=rd('src/fp.js'); f=f.replace("NOTUN = new Set(['fng'","NOTUN = new Set(['hns', 'fng'",1); assert "['hns', 'fng'" in f; wr('src/fp.js',f)
o=rd('src/optics3d.js'); assert o.count("['fng', 'fal', 'dom', 'dog', 'cyc', 'cob'")==1; o=o.replace("['fng', 'fal', 'dom', 'dog', 'cyc', 'cob'","['hns', 'fng', 'fal', 'dom', 'dog', 'cyc', 'cob'"); print([l[:200] for l in o.split('\n') if re.search(r'\bhns\b',l)][:4]); wr('src/optics3d.js',o)
t=rd('pack_series2.py'); t,k=re.subn(r"'hns': ?'[^']*',? ?",'',t); print('removed',k)
for a,b in (("GLBN = {'fng'","GLBN = {'hns': 'hnx.glb', 'fng'"),("GUNS = {'fng'","GUNS = {'hns': 'assets_uc_hnx', 'fng'"),("FULLRES = {'fng'","FULLRES = {'hns', 'fng'")): assert a in t,a; t=t.replace(a,b,1)
wr('pack_series2.py',t)
