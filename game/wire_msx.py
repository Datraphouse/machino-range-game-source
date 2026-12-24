import re,shutil
for f in ('src/anim.js','src/fp.js','src/optics3d.js','pack_series2.py'): shutil.copy(f,f+'.pre_msx')
rd=lambda f: open(f,encoding='utf8',newline='').read()
def wr(f,s): open(f,'w',encoding='utf8',newline='').write(s)
s=rd('src/anim.js'); i=s.index('  mse: { label'); j=s.index('\n',i); L=s[i:j]
def sb(p,b):
    global L
    L,n=re.subn(p,b,L); assert n==1,p
sb(r", anchor: \[[^\]]*\]",', rcol: 0x58fff0, anchor: [-677.4, -170.9]'); sb(r"lt: \[[^\]]*\]",'lt: [-299.5, -184.2]'); sb(r"sight: \[[^\]]*\]",'sight: [-432.4, 139.4]')
sb(r"groups: \{[^}]*\}(, hide: \[[^\]]*\])?","groups: { Barrel: 'upper', Collar: 'upper', Body: 'upper', Sight: 'upper', GlowCyan: 'upper', OpticGlass: 'upper', Conduit: 'lower', Lower: 'lower', Coupler: 'lower', Tube: 'lower', Tail: 'lower', Receiver: 'attach', Frame: 'attach', Grip: 'attach', Stock: 'attach', Trigger: 'attach' }, hide: []")
wr('src/anim.js',s[:i]+L+s[j:]); print(L)
f=rd('src/fp.js'); assert f.count("NOTUN = new Set(['mam'")==1; wr('src/fp.js',f.replace("NOTUN = new Set(['mam'","NOTUN = new Set(['mse', 'mam'"))
o=rd('src/optics3d.js'); print(o.count("['mam', 'lzb'")); o=o.replace("['mam', 'lzb'","['mse', 'mam', 'lzb'"); wr('src/optics3d.js',o)
r=rd('src/rls_parts.js'); assert "NO_BAKE = new Set(['sep'" in r; wr('src/rls_parts.js',r.replace("NO_BAKE = new Set(['sep'","NO_BAKE = new Set(['mse', 'sep'"))
g=rd('src/sights.js'); a="mse: { shape: 'shield', frame: '#8a6a3a', trim: '#2a2016', glow: '#ffd060', ret: 'wings', brand: 'EAGLE-SEEK'"; assert a in g; wr('src/sights.js',g.replace(a,"mse: { shape: 'oct', frame: '#234a99', trim: '#4a5056', glow: '#58e8ff', ret: 'wings', brand: 'AQUILA EAGLE-SEEK'"))
t=rd('pack_series2.py'); t,k=re.subn(r"'mse': ?'[^']*',? ?",'',t); print('removed',k)
for a,b in (("GLBN = {'mam'","GLBN = {'mse': 'msx.glb', 'mam'"),("GUNS = {'mam'","GUNS = {'mse': 'assets_uc_msx', 'mam'"),("FULLRES = {'mam'","FULLRES = {'mse', 'mam'")): assert a in t,a; t=t.replace(a,b,1)
wr('pack_series2.py',t)
