import re,shutil
for f in ('src/anim.js','src/fp.js','src/optics3d.js','pack_series2.py'): shutil.copy(f,f+'.pre_hgx')
rd=lambda f: open(f,encoding='utf8',newline='').read()
def wr(f,s): open(f,'w',encoding='utf8',newline='').write(s)
s=rd('src/anim.js'); i=s.index('  hgl: { label'); j=s.index('\n',i); L=s[i:j]
def sb(p,b):
    global L
    L,n=re.subn(p,b,L); assert n==1,p
sb(r", anchor: \[[^\]]*\]",', rcol: 0x58fff0, anchor: [-398.1, -94.6]'); sb(r"sight: \[[^\]]*\]",'sight: [-293.2, 51.6]')
sb(r"parts: \{[^}]*\}","parts: { Cylinder: 'cylinder', Trigger: 'trigger' }")
sb(r"groups: \{[^}]*\}(, hide: \[[^\]]*\])?","groups: { Barrel: 'upper', Shell: 'upper', Cables: 'upper', Optic: 'upper', GlowCyan: 'upper', OpticGlass: 'upper', Shroud: 'lower', Cylinder: 'lower', Mech: 'lower', Trigger: 'lower', Frame: 'attach', Guard: 'attach', Grip: 'attach' }, hide: []")
sb(r"mag: 6, rate: 0.5, mech: 'none'","mag: 8, rate: 0.5, mech: 'revolver', chambers: 8")
s=s[:i]+L+s[j:]
a=s.index('  cyc: { label'); b=s.index('\n',a); C=s[a:b]; assert "mech: 'none'" in C; s=s[:a]+C.replace("mech: 'none'","mech: 'revolver'")+s[b:]
wr('src/anim.js',s); print(L)
f=rd('src/fp.js')
A="for (let i = 0; i < 6; i++) { const a = i * Math.PI / 3, r = new THREE.Mesh(new THREE.CylinderGeometry(0.0045, 0.0045, 0.034, 10), brass); r.position.set(Math.cos(a) * 0.011, 0.023, Math.sin(a) * 0.011); LOADER.add(r); }"
assert f.count(A)==1; f=f.replace(A,"LOADER.userData.r = []; for (let i = 0; i < 8; i++) { const r = new THREE.Mesh(new THREE.CylinderGeometry(0.0045, 0.0045, 0.034, 10), brass); LOADER.userData.r.push(r); LOADER.add(r); }")
A="LOADER.visible = true; } };"; assert f.count(A)==1; f=f.replace(A,"LOADER.visible = true; const nC = (GUNS[g] || {}).chambers || 6; if (LOADER.userData.n !== nC) { LOADER.userData.n = nC; LOADER.userData.r.forEach((r, i) => { r.visible = i < nC; const a = i * 2 * Math.PI / nC, q = nC > 6 ? 0.0135 : 0.011; r.position.set(Math.cos(a) * q, 0.023, Math.sin(a) * q); }); } } };")
f=f.replace("NOTUN = new Set(['hns'","NOTUN = new Set(['hgl', 'hns'",1); assert "['hgl', 'hns'" in f; wr('src/fp.js',f)
o=rd('src/optics3d.js'); assert o.count("['hns', 'fng', 'fal', 'dom', 'dog', 'cyc'")==1; o=o.replace("['hns', 'fng', 'fal', 'dom', 'dog', 'cyc'","['hgl', 'hns', 'fng', 'fal', 'dom', 'dog', 'cyc'"); print([l[:200] for l in o.split('\n') if re.search(r'\bhgl\b',l)][:4]); wr('src/optics3d.js',o)
t=rd('pack_series2.py'); t,k=re.subn(r"'hgl': ?'[^']*',? ?",'',t); print('removed',k)
for a,b in (("GLBN = {'hns'","GLBN = {'hgl': 'hgx.glb', 'hns'"),("GUNS = {'hns'","GUNS = {'hgl': 'assets_uc_hgx', 'hns'"),("FULLRES = {'hns'","FULLRES = {'hgl', 'hns'")): assert a in t,a; t=t.replace(a,b,1)
wr('pack_series2.py',t)
