import re,shutil
for f in ('src/anim.js','src/fp.js','src/optics3d.js','pack_series2.py'): shutil.copy(f,f+'.pre_mnx')
rd=lambda f: open(f,encoding='utf8',newline='').read()
def wr(f,s): open(f,'w',encoding='utf8',newline='').write(s)
s=rd('src/anim.js'); i=s.index('  mna: { label'); j=s.index('\n',i); L=s[i:j]
def sb(p,b):
    global L
    L,n=re.subn(p,b,L); assert n==1,p
sb(r", anchor: \[[^\]]*\]",', rcol: 0x58fff0, anchor: [-446.4, -63.2]'); sb(r"muzzle: \[[^\]]*\]",'muzzle: [1, 0]'); sb(r"sight: \[[^\]]*\]",'sight: [-269.4, 70.5]')
sb(r"mag: 6",'mag: 8'); sb(r"mech: 'none'","mech: 'revolver', chambers: 8")
sb(r"groups: \{[^}]*\}(, hide: \[[^\]]*\])?","groups: { Brake: 'upper', Shroud: 'upper', Optic: 'upper', GlowCyan: 'upper', OpticGlass: 'upper', Frame: 'lower', Works: 'lower', Guard: 'lower', Cylinder: 'attach', Rear: 'attach', Trigger: 'attach', Hammer: 'attach', Grip: 'attach' }, hide: []")
s=s[:i]+L+s[j:]; assert s.count('mna: 1.27')==1; s=s.replace('mna: 1.27','mna: 1.11'); wr('src/anim.js',s); print(L)
f=rd('src/fp.js'); a="NOTUN = new Set(['mse'"; assert f.count(a)==1; wr('src/fp.js',f.replace(a,"NOTUN = new Set(['mna', 'mse'"))
o=rd('src/optics3d.js'); m=re.findall(r"\['(?:mse', '|)mam', 'lzb'",o); print(m); assert len(m)==1; wr('src/optics3d.js',o.replace(m[0],"['mna', "+m[0][1:]))
print([l[:200] for l in o.split('\n') if re.search(r'\bmna\b',l)][:4])
t=rd('pack_series2.py'); t,k=re.subn(r"'mna': ?'[^']*',? ?",'',t); print('removed',k)
for a,b in (("GLBN = {'mse'","GLBN = {'mna': 'mnx.glb', 'mse'"),("GUNS = {'mse'","GUNS = {'mna': 'assets_uc_mnx', 'mse'"),("FULLRES = {'mse'","FULLRES = {'mna', 'mse'")): assert a in t,a; t=t.replace(a,b,1)
wr('pack_series2.py',t)
