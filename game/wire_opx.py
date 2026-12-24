import re,shutil
for f in ('src/anim.js','src/fp.js','src/optics3d.js','src/rls_parts.js','pack_series2.py'): shutil.copy(f,f+'.pre_opx')
rd=lambda f: open(f,encoding='utf8',newline='').read()
def wr(f,s): open(f,'w',encoding='utf8',newline='').write(s)
s=rd('src/anim.js'); i=s.index('  ops: { label'); j=s.index('\n',i); L=s[i:j]
def sb(p,b):
    global L
    L,n=re.subn(p,b,L); assert n==1,p
sb(r", anchor: \[[^\]]*\]",', rcol: 0x58fff0, anchor: [-417.8, -161.5]'); sb(r"lt: \[[^\]]*\]",'lt: [-200, -141]'); sb(r"muzzle: \[[^\]]*\]",'muzzle: [4, 0]'); sb(r"sight: \[[^\]]*\]",'sight: [-208.5, 97.0]')
sb(r"groups: \{[^}]*\}(, hide: \[[^\]]*\])?","groups: { Bell: 'upper', Housing: 'upper', Bay: 'upper', Rail: 'upper', Scope: 'upper', GlowCyan: 'upper', OpticGlass: 'upper', Tube: 'lower', Frame: 'lower', Bipod: 'lower', Grip: 'attach', Stock: 'attach', Mag: 'attach', Trigger: 'attach' }, hide: []")
wr('src/anim.js',s[:i]+L+s[j:])
f=rd('src/fp.js'); a="NOTUN = new Set(['mna'"; assert f.count(a)==1; wr('src/fp.js',f.replace(a,"NOTUN = new Set(['ops', 'mna'"))
o=rd('src/optics3d.js'); a="['mna', 'mse', 'mam', 'lzb'"; assert o.count(a)==1; wr('src/optics3d.js',o.replace(a,"['ops', "+a[1:]))
r=rd('src/rls_parts.js'); a="NO_BAKE = new Set(['mse'"; assert a in r; wr('src/rls_parts.js',r.replace(a,"NO_BAKE = new Set(['ops', 'mse'"))
t=rd('pack_series2.py'); t,k=re.subn(r"'ops': ?'[^']*',? ?",'',t); print('removed',k)
for a,b in (("GLBN = {'mna'","GLBN = {'ops': 'opx.glb', 'mna'"),("GUNS = {'mna'","GUNS = {'ops': 'assets_uc_opx', 'mna'"),("FULLRES = {'mna'","FULLRES = {'ops', 'mna'")): assert a in t,a; t=t.replace(a,b,1)
wr('pack_series2.py',t)
