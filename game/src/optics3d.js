// Real 3D optics for guns whose modelled optic is a solid slab (no glass): the slab meshes are hidden and a proper optic is built in
// the same bounding box - tube scopes get a lathed body (eyepiece bell, tube, saddle, objective bell), turrets, ring mounts, tinted
// glass at both ends with a glow rim; reflex / holo boxes get a chamfered base, an open hood frame with a tinted glass pane, emitter,
// battery cap and buttons. Guns whose optic has no glass but is not a slab get glass lenses fitted to both ends of the optic.
// Frame: built along +X (to the muzzle), +Y up, +Z side, then rotated onto the gun's own axes (measured from its meshes).
import { OPTK } from './scopes.js';
export const SLAB_OPT = new Set(['bab', 'bzg', 'dlt', 'gsx', 'hgg', 'ltl', 'mse', 'mxs', 'ofb', 'snp', 'vld']);
const OPTRE = /^(Optic|Scope|Sight)(?!s)/, GLASSRE = /Lens|Glass|Frost|Tint|Dot|Holo|Reticle/;

let WEAR = null;
function wearTex(THREE) {   // 512px tileable worn-metal set: anodised base + mottling, edge-scuff speckle, long scratches, dirt in low spots
  if (WEAR) return WEAR; const N = 512, mk = () => { const c = document.createElement('canvas'); c.width = c.height = N; return c; };
  const cc = mk(), rc = mk(), bc = mk(), x = cc.getContext('2d'), r = rc.getContext('2d'), b = bc.getContext('2d'); let q = 1234567; const R = () => (q = (q * 1103515245 + 12345) >>> 0) / 4294967296;
  x.fillStyle = '#8a8d92'; x.fillRect(0, 0, N, N); r.fillStyle = '#6a6a6a'; r.fillRect(0, 0, N, N); b.fillStyle = '#808080'; b.fillRect(0, 0, N, N);
  for (let i = 0; i < 900; i++) { const px = R() * N, py = R() * N, rr = 6 + R() * 40, a = 0.04 + R() * 0.06, d = R() < 0.5;   // mottling
    for (const [ctx, col] of [[x, d ? `rgba(40,40,44,${a})` : `rgba(170,172,176,${a * 0.6})`], [r, d ? `rgba(200,200,200,${a})` : `rgba(40,40,40,${a})`]]) { const gr = ctx.createRadialGradient(px, py, 0, px, py, rr); gr.addColorStop(0, col); gr.addColorStop(1, 'rgba(0,0,0,0)'); ctx.fillStyle = gr; ctx.fillRect(px - rr, py - rr, rr * 2, rr * 2); } }
  for (let i = 0; i < 260; i++) { const px = R() * N, py = R() * N, a = R() * Math.PI, l = 10 + R() * 70, w = 0.5 + R() * 1.2;   // scratches: bright bare metal, glossy, cut in
    for (const [ctx, col] of [[x, 'rgba(225,228,232,0.55)'], [r, 'rgba(20,20,20,0.7)'], [b, 'rgba(40,40,40,0.6)']]) { ctx.strokeStyle = col; ctx.lineWidth = w; ctx.beginPath(); ctx.moveTo(px, py); ctx.quadraticCurveTo(px + Math.cos(a) * l * 0.5 + R() * 4, py + Math.sin(a) * l * 0.5, px + Math.cos(a) * l, py + Math.sin(a) * l); ctx.stroke(); } }
  for (let i = 0; i < 2500; i++) { const px = R() * N, py = R() * N, s2 = R() * 2.2 + 0.4;   // chips + pits
    x.fillStyle = R() < 0.6 ? 'rgba(210,212,216,0.5)' : 'rgba(30,26,22,0.6)'; x.fillRect(px, py, s2, s2); b.fillStyle = 'rgba(30,30,30,0.5)'; b.fillRect(px, py, s2, s2); }
  for (let i = 0; i < 120; i++) { const px = R() * N, py = R() * N, rr = 10 + R() * 30, gr = x.createRadialGradient(px, py, 0, px, py, rr); gr.addColorStop(0, 'rgba(60,48,34,0.18)'); gr.addColorStop(1, 'rgba(0,0,0,0)'); x.fillStyle = gr; x.fillRect(px - rr, py - rr, rr * 2, rr * 2); }
  const T = (c, srgb) => { const t = new THREE.CanvasTexture(c); t.wrapS = t.wrapT = THREE.RepeatWrapping; t.repeat.set(2, 2); t.anisotropy = 4; if (srgb) t.colorSpace = THREE.SRGBColorSpace; return t; };
  return (WEAR = { map: T(cc, 1), rough: T(rc), bump: T(bc) }); }
function knurlTex(THREE) { const c = document.createElement('canvas'); c.width = c.height = 64; const x = c.getContext('2d'); x.fillStyle = '#909090'; x.fillRect(0, 0, 64, 64); x.strokeStyle = '#202020'; x.lineWidth = 3;
  for (let i = -64; i < 128; i += 8) { x.beginPath(); x.moveTo(i, 0); x.lineTo(i + 64, 64); x.stroke(); x.beginPath(); x.moveTo(i + 64, 0); x.lineTo(i, 64); x.stroke(); }
  const t = new THREE.CanvasTexture(c); t.wrapS = t.wrapT = THREE.RepeatWrapping; t.repeat.set(10, 2); return t; }
function textTex(THREE, txt, col) { const c = document.createElement('canvas'); c.width = 512; c.height = 64; const x = c.getContext('2d'); x.clearRect(0, 0, 512, 64); x.font = 'bold 40px sans-serif'; x.fillStyle = col; x.textBaseline = 'middle'; x.fillText(txt, 8, 34);
  const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; return t; }

export function upgradeOptic(THREE, g, root, gcol = 0x60e0ff, keep = SLAB_OPT.has(g) ? 0 : 1) {
  const k = OPTK[g]; if (!k || k[0] === 'i' || ['pkh', 'pcm', 'prd', 'pdw', 'ptb', 'ptl', 'pkp', 'otb', 'irbk', 'nmg', 'mmv', 'mtd', 'mgj', 'mgm', 'lcf', 'lhu', 'lbs', 'lkc', 'lbt', 'krk', 'knm', 'kgp', 'jsm', 'jkg', 'imc', 'hgg', 'gti', 'gdn', 'fou', 'ftl', 'ezm', 'dkh', 'ddo', 'dgm', 'nob', 'fcb', 'cnb', 'brb', 'bdl', 'bls', 'bkc', 'bab', 'bel', 'bcb', 'azz', 'asm', 'art', 'ana', 'abd', 'asr', 'wdm', 'wke', 'vsp', 'thc', 'tmk', 'shi', 'rbz', 'rwb', 'pnk', 'ops', 'mna', 'mse', 'mam', 'lzb', 'kbl', 'hyl', 'hgl', 'hns', 'fng', 'fal', 'dom', 'dog', 'cyc', 'cob', 'bdg', 'bby', 'atm', 'anr', 'lot', 'ltm', 'icn', 'dyb', 'pat', 'pain', 'vgd', 'crs', 'bhn', 'jir', 'bmx', 'spz', 'wkb', 'irb', 'ots', 'bfb', 'nby', 'six', 'mag', 'tkd', 'tim', 'wdc', 'ped', 'hmb', 'gsx', 'wkl', 'ykz', 'asg', 'smx', 'aru', 'hak', 'dio', 'ol2', 'dgs', 'grd', 'b11', 'dnd', 'fen', 'lmu', 'clm', 'omn', 'vpr', 'cga', 'cgs', 'bps', 'c6', 'src', 'odr', 'cdb', 'lch'].includes(g)) return null;
  root.updateMatrixWorld(true); const inv = root.matrixWorld.clone().invert();
  const bbOf = (o) => { o.geometry.computeBoundingBox(); return o.geometry.boundingBox.clone().applyMatrix4(inv.clone().multiply(o.matrixWorld)); };
  const om = [], all = new THREE.Box3(), ob = new THREE.Box3(); let glass = false; const named = {};
  root.traverse((o) => { if (!o.isMesh) return; const b = bbOf(o); all.union(b); if (OPTRE.test(o.name)) { if (GLASSRE.test(o.name)) glass = true; else { om.push(o); ob.union(b); } }
    if (/Muzzle|Barrel|Comp|Brake|Suppress/i.test(o.name)) (named.m = named.m || new THREE.Box3()).union(b); if (/Grip|Stock|Butt/i.test(o.name)) (named.s = named.s || new THREE.Box3()).union(b); });
  if (!om.length || (keep && glass)) return null;
  const sz = all.getSize(new THREE.Vector3()), ax = sz.x >= sz.y && sz.x >= sz.z ? 'x' : sz.y >= sz.z ? 'y' : 'z';
  const gc = all.getCenter(new THREE.Vector3()), oc = ob.getCenter(new THREE.Vector3()), V3 = (a, s) => { const v = new THREE.Vector3(); v[a] = s; return v; };
  const others = ['x', 'y', 'z'].filter((a) => a !== ax), upA = Math.abs(oc[others[0]] - gc[others[0]]) / sz[others[0]] > Math.abs(oc[others[1]] - gc[others[1]]) / sz[others[1]] ? others[0] : others[1];
  const up = V3(upA, Math.sign(oc[upA] - gc[upA]) || 1);
  let fs = 1; if (named.m) fs = Math.sign(named.m.getCenter(new THREE.Vector3())[ax] - gc[ax]) || 1; else if (named.s) fs = -Math.sign(named.s.getCenter(new THREE.Vector3())[ax] - gc[ax]) || 1;
  const fwd = V3(ax, fs), side = new THREE.Vector3().crossVectors(fwd, up);
  const osz = ob.getSize(new THREE.Vector3()), L = osz[ax], H = osz[upA], W = osz[['x', 'y', 'z'].find((a) => a !== ax && a !== upA)];
  const G = new THREE.Group(); G.name = 'OpticNew'; G.matrixAutoUpdate = false;
  G.matrix.makeBasis(fwd, up, side).setPosition(oc); G.matrix.premultiply(new THREE.Matrix4()); // in root space
  const col = new THREE.Color(gcol), Wt = wearTex(THREE), kn = knurlTex(THREE), M = {
    body: new THREE.MeshStandardMaterial({ color: 0x3a3e44, map: Wt.map, roughnessMap: Wt.rough, bumpMap: Wt.bump, bumpScale: 0.6, metalness: 0.8, roughness: 0.75 }),
    dark: new THREE.MeshStandardMaterial({ color: 0x24262a, map: Wt.map, roughnessMap: Wt.rough, bumpMap: Wt.bump, bumpScale: 0.5, metalness: 0.55, roughness: 0.9 }),
    knurl: new THREE.MeshStandardMaterial({ color: 0x2a2c30, bumpMap: kn, bumpScale: 2, roughnessMap: kn, metalness: 0.7, roughness: 0.8 }),
    rubber: new THREE.MeshStandardMaterial({ color: 0x141414, bumpMap: Wt.bump, bumpScale: 0.8, metalness: 0, roughness: 0.95 }),
    trim: new THREE.MeshStandardMaterial({ color: col.clone().multiplyScalar(0.55), metalness: 0.85, roughness: 0.3, emissive: col, emissiveIntensity: 0.25 }),
    glass: new THREE.MeshStandardMaterial({ color: col.clone().lerp(new THREE.Color(0x0a1420), 0.75), metalness: 0.9, roughness: 0.04, emissive: col, emissiveIntensity: 0.12, transparent: true, opacity: 0.82 }),
    pane: new THREE.MeshStandardMaterial({ color: col.clone().lerp(new THREE.Color(0x9fd8ff), 0.6), metalness: 0.2, roughness: 0.02, emissive: col, emissiveIntensity: 0.08, transparent: true, opacity: 0.2, depthWrite: false, side: THREE.DoubleSide }),
    glow: new THREE.MeshBasicMaterial({ color: col, toneMapped: false }) };
  const add = (geo, m, name, pos = [0, 0, 0], rot = null) => { const o = new THREE.Mesh(geo, m); o.name = 'OpticNew' + name; o.position.set(...pos); if (rot) o.rotation.set(...rot); o.castShadow = true; G.add(o); return o; };
  const half = [L / 2, H / 2, W / 2];
  if (keep) {   // body is fine, it just has no glass: fit lenses to both ends of the optic + a glow rim
    const r = Math.min(H, W) * 0.36, cy = H / 2 - Math.min(H, W) * 0.5;
    for (const s of [1, -1]) { const lr = s > 0 ? r : r * 0.85; add(new THREE.CircleGeometry(lr, 40), M.glass, 'Glass' + (s > 0 ? 'F' : 'R'), [s * (half[0] + 0.0006), cy, 0], [0, s * Math.PI / 2, 0]);
      add(new THREE.TorusGeometry(lr, lr * 0.06, 6, 40), M.trim, 'Rim' + (s > 0 ? 'F' : 'R'), [s * (half[0] + 0.0008), cy, 0], [0, Math.PI / 2, 0]); }
  } else if (k[0] === 't') {   // tube scope
    const D = Math.min(H * 0.92, W), R = D / 2, rt = R * 0.62, cy = H / 2 - R;
    const prof = [[-0.5, 0.62], [-0.5, 0.96], [-0.47, 1], [-0.3, 0.98], [-0.22, 0.66], [-0.2, rt / R], [0.1, rt / R], [0.12, 0.72], [0.18, 0.72], [0.2, rt / R], [0.24, rt / R], [0.34, 0.8], [0.44, 1], [0.5, 1], [0.5, 0.82]];
    const pts = prof.map(([x, r]) => new THREE.Vector2(r * R, x * L));
    const body = add(new THREE.LatheGeometry(pts, 40), M.body, 'Tube', [0, cy, 0], [0, 0, -Math.PI / 2]); body.material.side = THREE.DoubleSide;
    for (const [x, rr] of [[-0.47, 1.02], [0.44, 1.02], [0.12, 0.74]]) add(new THREE.TorusGeometry(R * rr, R * 0.05, 6, 40), M.trim, 'Band', [x * L, cy, 0], [0, Math.PI / 2, 0]);
    add(new THREE.CircleGeometry(R * 0.9, 40), M.glass, 'GlassF', [L * 0.497, cy, 0], [0, Math.PI / 2, 0]);
    add(new THREE.CircleGeometry(R * 0.58, 40), M.glass, 'GlassR', [-L * 0.497, cy, 0], [0, -Math.PI / 2, 0]);
    add(new THREE.CylinderGeometry(R * 0.86, R * 0.86, L * 0.01, 40, 1, true), M.dark, 'Inner', [L * 0.49, cy, 0], [0, 0, Math.PI / 2]);
    add(new THREE.CylinderGeometry(R * 0.34, R * 0.38, R * 0.55, 20), M.body, 'TurretT', [L * 0.02, cy + rt + R * 0.25, 0]);
    add(new THREE.CylinderGeometry(R * 0.36, R * 0.36, R * 0.08, 20), M.trim, 'TurretTc', [L * 0.02, cy + rt + R * 0.54, 0]);
    add(new THREE.CylinderGeometry(R * 0.3, R * 0.34, R * 0.5, 20), M.body, 'TurretS', [L * 0.02, cy, rt + R * 0.22], [Math.PI / 2, 0, 0]);
    for (let i = 0; i < 10; i++) { const a = i / 10 * Math.PI * 2; add(new THREE.BoxGeometry(R * 0.05, R * 0.5, R * 0.05), M.dark, 'Knurl', [L * 0.02 + Math.cos(a) * R * 0.36, cy + rt + R * 0.25, Math.sin(a) * R * 0.36]); }
    add(new THREE.CylinderGeometry(R * 1.0, R * 1.0, L * 0.09, 40, 1, true), M.knurl, 'EyeKnurl', [-L * 0.38, cy, 0], [0, 0, Math.PI / 2]).material.side = THREE.DoubleSide;
    add(new THREE.CylinderGeometry(R * 0.66, R * 0.66, L * 0.05, 32, 1, true), M.knurl, 'PowerRing', [-L * 0.17, cy, 0], [0, 0, Math.PI / 2]);
    add(new THREE.TorusGeometry(R * 0.98, R * 0.1, 8, 40), M.rubber, 'EyeCup', [-L * 0.5, cy, 0], [0, Math.PI / 2, 0]);
    add(new THREE.CylinderGeometry(R * 0.36, R * 0.36, R * 0.3, 20), M.knurl, 'TurretP', [L * 0.02, cy, -(rt + R * 0.15)], [Math.PI / 2, 0, 0]);
    add(new THREE.BoxGeometry(R * 0.1, R * 0.06, R * 0.06), M.glow, 'TurretMark', [L * 0.02 + R * 0.3, cy + rt + R * 0.55, 0]);
    { const cap = add(new THREE.CylinderGeometry(R * 1.02, R * 1.02, R * 0.12, 32), M.rubber, 'FlipCap', [L * 0.5 + R * 0.35, cy + R * 0.75, 0], [0, 0, 0.35]); void cap; }
    { const tt = new THREE.MeshBasicMaterial({ map: textTex(THREE, (g.toUpperCase() + '-' + Math.round(L * 1000) + ' / ' + (2 + (L * 1000 | 0) % 4) + '-' + (8 + (L * 1000 | 0) % 9) + 'x'), '#c8ccd0'), transparent: true, depthWrite: false });
      for (const s2 of [1, -1]) add(new THREE.PlaneGeometry(L * 0.22, L * 0.0275), tt, 'Stamp', [L * 0.23, cy, s2 * (rt * 1.02)], [0, s2 > 0 ? 0 : Math.PI, 0]); }
    const base = -H / 2;
    for (const x of [-0.12, 0.3]) { add(new THREE.TorusGeometry(rt * 1.08, R * 0.12, 8, 32), M.dark, 'Ring', [x * L, cy, 0], [0, Math.PI / 2, 0]);
      const hh = Math.max(0.002, cy - rt - base); add(new THREE.BoxGeometry(L * 0.07, hh, rt * 1.6), M.dark, 'Mount', [x * L, base + hh / 2, 0]);
      for (const s of [-1, 1]) add(new THREE.CylinderGeometry(R * 0.07, R * 0.07, R * 0.1, 8), M.trim, 'Screw', [x * L, cy + rt * 0.75, s * rt * 1.2], [Math.PI / 2, 0, 0]); }
  } else {   // reflex / holo
    const bh = H * 0.2, fh = H - bh, fw = W, base = -H / 2;
    const bs = new THREE.Shape(); const c = Math.min(bh, W) * 0.35; bs.moveTo(-L / 2, 0); bs.lineTo(L / 2, 0); bs.lineTo(L / 2, bh - c); bs.lineTo(L / 2 - c, bh); bs.lineTo(-L / 2 + c, bh); bs.lineTo(-L / 2, bh - c); bs.closePath();
    add(new THREE.ExtrudeGeometry(bs, { depth: W * 0.9, bevelEnabled: true, bevelSize: W * 0.04, bevelThickness: W * 0.04, bevelSegments: 1 }), M.body, 'Base', [0, base, -W * 0.45]);
    const hood = (depth, x, name) => { const t = Math.min(fw, fh) * 0.12, s = new THREE.Shape(), r = t * 1.2;
      s.moveTo(-fw / 2 + r, 0); s.lineTo(fw / 2 - r, 0); s.quadraticCurveTo(fw / 2, 0, fw / 2, r); s.lineTo(fw / 2, fh - r * 2); s.quadraticCurveTo(fw / 2, fh, fw / 2 - r * 2, fh); s.lineTo(-fw / 2 + r * 2, fh); s.quadraticCurveTo(-fw / 2, fh, -fw / 2, fh - r * 2); s.lineTo(-fw / 2, r); s.quadraticCurveTo(-fw / 2, 0, -fw / 2 + r, 0);
      const hw = fw / 2 - t, hy = t * 0.9, hh2 = fh - t; const p = new THREE.Path(); p.moveTo(-hw, hy); p.lineTo(-hw, hh2 - r); p.quadraticCurveTo(-hw, hh2, -hw + r, hh2); p.lineTo(hw - r, hh2); p.quadraticCurveTo(hw, hh2, hw, hh2 - r); p.lineTo(hw, hy); p.closePath(); s.holes.push(p);
      const o = add(new THREE.ExtrudeGeometry(s, { depth, bevelEnabled: true, bevelSize: t * 0.25, bevelThickness: t * 0.25, bevelSegments: 1, curveSegments: 6 }), M.body, name, [x, base + bh, 0], [0, Math.PI / 2, 0]);
      return { hw, hy, hh2 }; };
    const f = hood(L * 0.2, L / 2 - L * 0.2, 'HoodF'); hood(L * 0.1, -L / 2, 'HoodR');
    add(new THREE.BoxGeometry(L * 0.7, Math.min(fw, fh) * 0.1, fw * 0.5), M.body, 'Bridge', [0, base + H - Math.min(fw, fh) * 0.05, 0]);
    add(new THREE.PlaneGeometry(f.hw * 2, f.hh2 - f.hy), M.pane, 'GlassPane', [L / 2 - L * 0.1, base + bh + (f.hy + f.hh2) / 2, 0], [0, Math.PI / 2, 0]);
    add(new THREE.PlaneGeometry(f.hw * 2 * 0.96, (f.hh2 - f.hy) * 0.96), M.pane, 'GlassPaneR', [-L / 2 + L * 0.05, base + bh + (f.hy + f.hh2) / 2, 0], [0, Math.PI / 2, 0]);
    add(new THREE.BoxGeometry(L * 0.06, bh * 0.3, fw * 0.6), M.trim, 'Edge', [L / 2 - L * 0.1, base + bh + f.hy * 0.5, 0]);
    add(new THREE.CylinderGeometry(bh * 0.5, bh * 0.5, bh * 0.8, 12), M.dark, 'Emitter', [-L * 0.25, base + bh * 1.2, 0]);
    add(new THREE.SphereGeometry(bh * 0.18, 8, 6), M.glow, 'Led', [-L * 0.25, base + bh * 1.62, 0]);
    add(new THREE.CylinderGeometry(bh * 0.7, bh * 0.7, W * 0.25, 16), M.trim, 'Battery', [-L * 0.1, base + bh * 0.9, W * 0.55], [Math.PI / 2, 0, 0]);
    add(new THREE.CylinderGeometry(bh * 0.55, bh * 0.55, W * 0.2, 16), M.knurl, 'Knob', [L * 0.3, base + bh * 0.9, -W * 0.55], [Math.PI / 2, 0, 0]);
    add(new THREE.BoxGeometry(L * 0.18, bh * 0.35, W * 0.12), M.dark, 'Lever', [-L * 0.05, base + bh * 0.25, -W * 0.52], [0, 0, 0.12]);
    add(new THREE.BoxGeometry(L * 0.9, bh * 0.25, W * 1.1), M.dark, 'Clamp', [0, base - bh * 0.1, 0]);
    { const tt = new THREE.MeshBasicMaterial({ map: textTex(THREE, g.toUpperCase() + ' HOLO', '#c8ccd0'), transparent: true, depthWrite: false });
      add(new THREE.PlaneGeometry(L * 0.4, L * 0.05), tt, 'Stamp', [0, base + bh * 0.55, W * 0.502]); }
    for (const x of [0.08, 0.2]) add(new THREE.BoxGeometry(L * 0.07, bh * 0.4, W * 0.1), M.dark, 'Button', [x * L, base + bh * 0.7, W * 0.5]);
    for (const x of [-0.35, 0.35]) for (const s of [-1, 1]) add(new THREE.CylinderGeometry(bh * 0.14, bh * 0.14, W * 0.06, 8), M.trim, 'Screw', [x * L, base + bh * 0.5, s * W * 0.49], [Math.PI / 2, 0, 0]);
  }
  if (!keep) for (const o of om) o.visible = false;
  const holder = new THREE.Group(); holder.name = 'OpticNewHolder'; holder.add(G); root.add(holder);
  // root.add puts G in root's local space = the space we measured in
  return { replaced: !keep, n: G.children.length };
}
