# Repairs every template-based inspector page: atlas by GLB material name, no crash on missing parts, only round drums spin, unnamed parts become clickable.
import re,glob,os
KEEP={'charge','nhk','obr','revolver','rifle','shotgun','sniper','tenna'}
out=[]
for f in sorted(glob.glob('src/*.part.js')):
    g=os.path.basename(f)[:-8]; s=o=open(f,encoding='utf8').read()
    if g in KEEP or 'const GROUP_OF' not in s: continue
    s=s.replace("    else { o.material = atlas[GROUP_OF[part] || 'upper'].clone();","    else if (/^E_/.test(o.material.name)) { o.material.toneMapped = false; }   // glow parts keep their own baked-in material\n    else { const mn = o.material.name; o.material = atlas[mn.startsWith('ATLAS_') ? mn.slice(6) : (GROUP_OF[part] || 'upper')].clone();")
    s=re.sub(r"place\('(Mag|Magazine)', 0\.03 \* S\.rod, 0, -0\.07 \* S\.swing\); P\.\1\.rotation\.x = S\.cyl;",r"place('\1', 0.03 * S.rod, 0, -0.07 * S.swing); if (P.\1 && P.\1.userData.round) P.\1.rotation.x = S.cyl;",s)
    s=re.sub(r"(?<!\) )\bP\.Trigger\.rotation\.z =","if (P.Trigger) P.Trigger.rotation.z =",s)
    if 'P.Frame && P.Frame.userData.rest' in s:
        s=s.replace('if (P.Frame && P.Frame.userData.rest) {','if (model && model.userData.ready) {')
        s=s.replace("  for (const n of Object.keys(EX)) if (P[n]) P[n].userData.rest = P[n].position.clone();","""  for (const n of Object.keys(P)) {   // rest pose + an exploded-view direction for every part this gun really has
    const b = new THREE.Box3().setFromObject(P[n]), q = b.getCenter(V3(0, 0, 0)), z = b.getSize(V3(0, 0, 0));
    P[n].userData.rest = P[n].position.clone(); P[n].userData.round = Math.abs(z.y - z.z) < 0.15 * Math.max(z.y, z.z);
    if (!EX[n] && P[n].parent && P[n].parent.name in P) EX[n] = [q.x * 0.6, q.y * 1.6, 0];
  }
  model.userData.ready = true;""")
        s=s.replace("  model.traverse((o) => { if (o.name && (o.name in PART) && !P[o.name]) P[o.name] = o; });","""  model.traverse((o) => { if (o.isMesh && o.name && !/^(Glow|E_)/.test(o.name) && !(o.name in PART) && !/_\\d+$/.test(o.name)) PART[o.name] = [o.name.replace(/([a-z])([A-Z])/g, '$1 $2'), 'click: inspect', inspect]; });
  model.traverse((o) => { if (o.name && (o.name in PART) && !P[o.name]) P[o.name] = o; });""")
        s=s.replace("for (const n of ['Frame', 'Barrels', 'Optic', 'GlowLens', 'Grip', 'GlowDisplay']) place(n, 0, 0, 0);","for (const n of Object.keys(P)) if (P[n].userData.rest && EX[n]) place(n, 0, 0, 0);")
    if g!='lsk':
        for a,b in (("'Rubber grip + brass medallion'","'Grip'"),("'RUBBER GRIP · BRASS MEDALLION'","'GRIP'"),("'Long-range scope'","'Optic'"),("'LONG-RANGE SCOPE'","'OPTIC'"),("'Brass receiver + lightning cell'","'Frame'"),("'BRASS RECEIVER · ARC CELL'","'FRAME'"),("'Brass bull barrel + muzzle brake'","'Barrel'"),("'BULL BARREL · MUZZLE BRAKE'","'BARREL'"),("'10-round magazine + base coin'","'Magazine'"),("'10-ROUND MAG'","'MAGAZINE'")): s=s.replace(a,b)
    if s!=o: open(f,'w',encoding='utf8').write(s); out.append(g)
print(len(out),' '.join(out))
for f in sorted(glob.glob('src/*.part.js')):   # casings: eject from the bolt, else the receiver/frame
    s=open(f,encoding='utf8').read()
    if 'const GROUP_OF' not in s or os.path.basename(f)[:-8] in KEEP: continue
    t=s.replace('P.RecoilBolt.localToWorld(','(P.RecoilBolt || P.Receiver || P.Frame || rig).localToWorld(')
    if t!=s: open(f,'w',encoding='utf8').write(t)
