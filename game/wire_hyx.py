import re,shutil
for f in ('src/anim.js','src/fp.js','src/optics3d.js','pack_series2.py'): shutil.copy(f,f+'.pre_hyx')
rd=lambda f: open(f,encoding='utf8',newline='').read()
def wr(f,s): open(f,'w',encoding='utf8',newline='').write(s)
s=rd('src/anim.js'); i=s.index('  hyl: { label'); j=s.index('\n',i); L=s[i:j]
def sb(p,b):
    global L
    L,n=re.subn(p,b,L); assert n==1,p
sb(r", anchor: \[[^\]]*\]",', rcol: 0x58fff0, anchor: [-463.3, -107.4]'); sb(r"lt: \[[^\]]*\]",'lt: [-230.1, -64.0]'); sb(r"sight: \[[^\]]*\]",'sight: [-495.6, 87.6]')
sb(r"groups: \{[^}]*\}(, hide: \[[^\]]*\])?","groups: { Barrel: 'upper', Hood: 'upper', Window: 'upper', Cables: 'upper', Sight: 'upper', GlowCyan: 'upper', OpticGlass: 'upper', Shroud: 'lower', Under: 'lower', Rear: 'lower', Stock: 'lower', Frame: 'attach', Trigger: 'attach', Mag: 'attach' }, hide: []")
wr('src/anim.js',s[:i]+L+s[j:]); print(L)
f=rd('src/fp.js'); assert f.count("NOTUN = new Set(['hgl'")==1; wr('src/fp.js',f.replace("NOTUN = new Set(['hgl'","NOTUN = new Set(['hyl', 'hgl'"))
o=rd('src/optics3d.js'); assert o.count("['hgl', 'hns', 'fng'")==1; wr('src/optics3d.js',o.replace("['hgl', 'hns', 'fng'","['hyl', 'hgl', 'hns', 'fng'")); print([l[:200] for l in o.split('\n') if re.search(r'\bhyl\b',l)][:4])
t=rd('pack_series2.py'); t,k=re.subn(r"'hyl': ?'[^']*',? ?",'',t); print('removed',k)
for a,b in (("GLBN = {'hgl'","GLBN = {'hyl': 'hyx.glb', 'hgl'"),("GUNS = {'hgl'","GUNS = {'hyl': 'assets_uc_hyx', 'hgl'"),("FULLRES = {'hgl'","FULLRES = {'hyl', 'hgl'")): assert a in t,a; t=t.replace(a,b,1)
wr('pack_series2.py',t)
