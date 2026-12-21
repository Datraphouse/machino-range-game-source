// Exports every rocket-launcher sight unit (non-emissive parts) as OBJ+MTL in the unit's local frame (metres) for the Blender bake.
// Groups: Housing (screen housing/hood/back), Mount (arm + clamp + bolts, right of the housing), Pod (rangefinder pod + extras above/left).
import * as THREE from 'three';
import fs from 'fs';
import { buildRlsUnit } from './src/rls_parts.js';
const BOX = JSON.parse(fs.readFileSync(process.argv[2], 'utf8')), OUT = process.argv[3];
const hex = (c) => '#' + c.getHexString();
for (const [g, a] of Object.entries(BOX)) {
  const box = new THREE.Box3(new THREE.Vector3(a[0], a[1], a[2]), new THREE.Vector3(a[3], a[4], a[5]));
  const R = buildRlsUnit(THREE, g, box); const U = R.children.find((c) => c.name && c.name.startsWith('RlsSight_')) || R.children[0];
  U.position.set(0, 0, 0); U.quaternion.identity(); U.scale.set(1, 1, 1); U.updateMatrixWorld(true);
  const W = U.userData.W, H = U.userData.H, F = U.userData.F;
  let obj = '', mtl = '', vo = 1; const mats = new Map(); const grp = { Housing: [], Mount: [], Pod: [] };
  U.traverse((o) => { if (!o.isMesh) return; const m = o.material; if (!m || !m.isMeshStandardMaterial) return;
    if (m.transparent || (m.emissive && m.emissive.getHex() !== 0 && m.emissiveIntensity > 0.5)) return;   // glow, glass, LEDs stay live in the game
    const c = new THREE.Box3().setFromObject(o).getCenter(new THREE.Vector3());
    const gname = c.x > W / 2 + F * 1.2 ? 'Mount' : (c.y > H / 2 + F * 0.6 || c.x < -W / 2 - F * 0.6) ? 'Pod' : 'Housing';
    grp[gname].push(o); });
  if (!grp.Pod.length) { const h = grp.Housing.filter((o) => o.geometry.type !== 'ExtrudeGeometry'); if (h.length) grp.Pod.push(...grp.Housing.splice(grp.Housing.indexOf(h[h.length - 1]), 1)); }
  for (const [gname, list] of Object.entries(grp)) {
    obj += `o ${gname}\n`;
    for (const o of list) {
      const m = o.material, key = `m_${hex(m.color).slice(1)}_${Math.round(m.metalness * 100)}_${Math.round(Math.min(1, m.roughness / 1.6) * 100)}`;
      if (!mats.has(key)) { mats.set(key, 1); mtl += `newmtl ${key}\nKd ${m.color.r.toFixed(4)} ${m.color.g.toFixed(4)} ${m.color.b.toFixed(4)}\n\n`; }
      let ge = o.geometry.index ? o.geometry.toNonIndexed() : o.geometry.clone(); ge.applyMatrix4(o.matrixWorld);
      const P = ge.attributes.position; obj += `usemtl ${key}\n`;
      for (let i = 0; i < P.count; i++) obj += `v ${P.getX(i).toFixed(6)} ${P.getY(i).toFixed(6)} ${P.getZ(i).toFixed(6)}\n`;
      for (let i = 0; i < P.count; i += 3) obj += `f ${vo + i} ${vo + i + 1} ${vo + i + 2}\n`;
      vo += P.count;
    }
  }
  fs.writeFileSync(`${OUT}/${g}.obj`, `mtllib ${g}.mtl\n` + obj); fs.writeFileSync(`${OUT}/${g}.mtl`, mtl);
  console.log(g, Object.fromEntries(Object.entries(grp).map(([k, v]) => [k, v.length])));
}
