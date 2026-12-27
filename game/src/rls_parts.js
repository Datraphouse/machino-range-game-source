// Physical side-mounted sight units for the rocket launchers (the 3D counterpart of the RLS screen sights in sights.js).
// Built at runtime from each gun's skin: shaped housing extruded front-to-back, recessed glowing glass, eyecup hood, front lens,
// mount arm + rail clamp to the tube, lock LED, screws, a rangefinder pod variant and one character extra per gun.
import { RLS } from './sights.js';
import { GLTFLoader } from 'three/examples/jsm/loaders/GLTFLoader.js';
// Blender-baked version of each unit (build_rls_<g>.py): rls_<g>.glb + rls_<g>_<upper|lower|attach>_<color|normal|orm>.webp.
// When it loads, the runtime housing/mount/pod meshes are hidden and the baked ones take their place; glow, glass, LEDs stay live.
const BK = {}, NO_BAKE = new Set(['pnk', 'ops', 'mse', 'sep', 'pbl', 'msd', 'xrr', 'bdx', 'fbe', 'fsk']);
export function loadBakedRls(THREE, g) {
  if (g in BK) return BK[g];
  if (NO_BAKE.has(g)) return (BK[g] = Promise.resolve(null));      // these never got a baked sight: the live-built one is used, no pointless 404s
  const tl = new THREE.TextureLoader(), tex = (u, s) => { const t = tl.load(u); t.flipY = false; t.colorSpace = s ? THREE.SRGBColorSpace : THREE.NoColorSpace; t.anisotropy = 8; return t; };
  const mats = {};
  for (const [n, p] of [['Housing', 'upper'], ['Mount', 'lower'], ['Pod', 'attach']]) { const orm = tex(`rls_${g}_${p}_orm.webp`);
    mats[n] = new THREE.MeshStandardMaterial({ map: tex(`rls_${g}_${p}_color.webp`, true), normalMap: tex(`rls_${g}_${p}_normal.webp`), normalScale: new THREE.Vector2(1, -1), aoMap: orm, roughnessMap: orm, metalnessMap: orm, roughness: 1, metalness: 1, envMapIntensity: 1.25 }); }
  return (BK[g] = new GLTFLoader().loadAsync(`rls_${g}.glb`).then((gl) => { const sc = gl.scene;
    sc.traverse((o) => { if (o.isMesh) { const n = Object.keys(mats).find((k) => o.name.startsWith(k) || (o.parent && o.parent.name.startsWith(k))); if (n) o.material = mats[n]; o.frustumCulled = false; o.castShadow = false; } });
    return sc; }).catch(() => null));
}
export function useBakedRls(THREE, R, g) {
  loadBakedRls(THREE, g).then((sc) => { if (!sc || !R) return; const U = R.children.find((c) => c.name && c.name.startsWith('RlsSight_')); if (!U || U.userData.baked) return;
    U.traverse((o) => { if (o.isMesh && o.material && o.material.map) o.visible = false; });
    const b = sc.clone(); b.name = 'RlsBaked'; U.add(b); U.userData.baked = 1; });
}
let WEAR = null;
function wearTex(THREE) {   // shared procedural wear: grain, brushed streaks, scratches, chipped bright spots (colour map is near-white so the skin colour shows; roughness map varies)
  if (WEAR) return WEAR; if (typeof document === 'undefined') return (WEAR = { map: null, rough: null });
  const N = 256, mk = () => { const c = document.createElement('canvas'); c.width = c.height = N; return c; };
  const cc = mk(), rc = mk(), a = cc.getContext('2d'), r = rc.getContext('2d');
  let sd = 7; const rnd = () => ((sd = (sd * 16807) % 2147483647) / 2147483647);
  a.fillStyle = '#e8e8e8'; a.fillRect(0, 0, N, N); r.fillStyle = '#6a6a6a'; r.fillRect(0, 0, N, N);
  for (let i = 0; i < 9000; i++) { const x = rnd() * N, y = rnd() * N, v = 200 + rnd() * 55 | 0; a.fillStyle = `rgb(${v},${v},${v})`; a.fillRect(x, y, 1.5, 1.5); const q = 70 + rnd() * 70 | 0; r.fillStyle = `rgb(${q},${q},${q})`; r.fillRect(x, y, 2, 2); }
  for (let i = 0; i < 140; i++) { const y = rnd() * N, v = 215 + rnd() * 40 | 0; a.strokeStyle = `rgba(${v},${v},${v},0.5)`; a.beginPath(); a.moveTo(0, y); a.lineTo(N, y + rnd() * 4 - 2); a.stroke(); }
  for (let i = 0; i < 60; i++) { const x = rnd() * N, y = rnd() * N, l = 6 + rnd() * 26, t = rnd() * 6.28; a.strokeStyle = 'rgba(255,255,255,0.85)'; r.strokeStyle = 'rgba(40,40,40,0.9)';
    for (const k of [a, r]) { k.lineWidth = 0.8; k.beginPath(); k.moveTo(x, y); k.lineTo(x + Math.cos(t) * l, y + Math.sin(t) * l); k.stroke(); } }
  for (let i = 0; i < 90; i++) { const x = rnd() * N, y = rnd() * N, s = 1 + rnd() * 3; a.fillStyle = 'rgba(120,110,100,0.55)'; a.beginPath(); a.arc(x, y, s, 0, 6.3); a.fill(); r.fillStyle = 'rgba(200,200,200,0.7)'; r.beginPath(); r.arc(x, y, s, 0, 6.3); r.fill(); }
  const t1 = new THREE.CanvasTexture(cc), t2 = new THREE.CanvasTexture(rc);
  for (const t of [t1, t2]) { t.wrapS = t.wrapT = THREE.RepeatWrapping; t.anisotropy = 4; } t1.colorSpace = THREE.SRGBColorSpace;
  return (WEAR = { map: t1, rough: t2 });
}
export function buildRlsUnit(THREE, g, box) {
  const sk = RLS[g]; if (!sk || g === 'knm' || g === 'krk' || g === 'pru' || box.isEmpty()) return null;  // knm, krk and pru carry their own side sights
  const V = (a, b, c) => new THREE.Vector3(a, b, c), L = box.max.y - box.min.y, c = box.getCenter(V());
  const W = THREE.MathUtils.clamp(L * 0.075, 0.05, 0.085), H = W * (sk.shape === 'round' ? 1 : sk.shape === 'eye' ? 0.55 : 0.68), D = W * 0.45, F = W * 0.1;
  const WT = wearTex(THREE), std = (hex, met = 0.55, rough = 0.42, em) => new THREE.MeshStandardMaterial({ color: hex, metalness: met, roughness: Math.min(1, rough * 1.6), ...(em ? {} : { map: WT.map, roughnessMap: WT.rough }), ...(em ? { emissive: em, emissiveIntensity: 1.6 } : {}) });
  const mFrame = std(sk.frame, 0.6, 0.38), mTrim = std(sk.trim, 0.7, 0.35), mDark = std('#121214', 0.4, 0.6), mGlow = std('#000000', 0, 0.3, sk.glow), mLed = std('#200000', 0, 0.4, '#ff2a20');
  const mGlass = new THREE.MeshStandardMaterial({ color: sk.glow, emissive: sk.glow, emissiveIntensity: 0.2, transparent: true, opacity: 0.3, metalness: 0, roughness: 0.05, depthWrite: false });
  const shape = (w, h) => { const S = new THREE.Shape(), r = (x, y) => [x * w / 2, y * h / 2];
    const poly = (pts) => { pts.forEach(([a, b], i) => (i ? S.lineTo(...r(a, b)) : S.moveTo(...r(a, b)))); S.closePath(); };
    const rr = (rad) => { const x0 = -w / 2, y0 = -h / 2; S.moveTo(x0 + rad, y0); S.lineTo(x0 + w - rad, y0); S.quadraticCurveTo(x0 + w, y0, x0 + w, y0 + rad); S.lineTo(x0 + w, y0 + h - rad); S.quadraticCurveTo(x0 + w, y0 + h, x0 + w - rad, y0 + h); S.lineTo(x0 + rad, y0 + h); S.quadraticCurveTo(x0, y0 + h, x0, y0 + h - rad); S.lineTo(x0, y0 + rad); S.quadraticCurveTo(x0, y0, x0 + rad, y0); };
    if (sk.shape === 'capsule') rr(h / 2 * 0.999); else if (sk.shape === 'rect') rr(h * 0.12);
    else if (sk.shape === 'round') S.absellipse(0, 0, w / 2, h / 2, 0, Math.PI * 2);
    else if (sk.shape === 'hex') poly([[-1, 0], [-0.55, -1], [0.55, -1], [1, 0], [0.55, 1], [-0.55, 1]]);
    else if (sk.shape === 'oct') poly([[-1, -0.45], [-0.7, -1], [0.7, -1], [1, -0.45], [1, 0.45], [0.7, 1], [-0.7, 1], [-1, 0.45]]);
    else if (sk.shape === 'shield') poly([[-1, 1], [1, 1], [1, -0.25], [0.45, -1], [-0.45, -1], [-1, -0.25]]);
    else { S.moveTo(-w / 2, 0); S.quadraticCurveTo(0, h * 1.05, w / 2, 0); S.quadraticCurveTo(0, -h * 1.05, -w / 2, 0); }
    return S; };
  // unit local frame: x = screen right, y = up, z = toward the eye (rear). Mapped into gun space below.
  const U = new THREE.Group(); U.name = 'RlsSight_' + g; U.userData = { W, H, D, F };
  const ext = (S, depth, bev, m) => { const ge = new THREE.ExtrudeGeometry(S, { depth, bevelEnabled: bev > 0, bevelSize: bev, bevelThickness: bev, bevelSegments: 2, curveSegments: 24 }); return new THREE.Mesh(ge, m); };
  const hous = shape(W + F * 2, H + F * 2); hous.holes.push(new THREE.Path(shape(W, H).getPoints(32).reverse()));
  const hb = ext(hous, D, F * 0.25, mFrame); U.add(hb);                                                            // housing shell
  const hood = shape(W + F * 0.9, H + F * 0.9); hood.holes.push(new THREE.Path(shape(W, H).getPoints(32).reverse()));
  const hm = ext(hood, F * 1.6, F * 0.15, mTrim); hm.position.z = D; U.add(hm);                                      // eyecup hood (rear)
  const back = ext(shape(W, H), D * 0.15, 0, mDark); back.position.z = D * 0.1; U.add(back);                       // screen back plate
  const gl = new THREE.Mesh(new THREE.ShapeGeometry(shape(W * 0.98, H * 0.98), 24), mGlass); gl.position.z = D * 0.62; gl.renderOrder = 2; U.add(gl);   // glass
  const scr = new THREE.Mesh(new THREE.ShapeGeometry(shape(W * 0.94, H * 0.94), 24), std('#000000', 0, 0.5, sk.glow)); scr.material.emissiveIntensity = 0.12; scr.position.z = D * 0.26; U.add(scr);   // lit screen
  const ret = new THREE.Mesh(new THREE.RingGeometry(H * 0.12, H * 0.15, 24), mGlow); ret.position.z = D * 0.27; U.add(ret);   // reticle glow on the screen
  const lens = new THREE.Mesh(new THREE.CylinderGeometry(H * 0.22, H * 0.25, F * 1.5, 24), mTrim); lens.rotation.x = Math.PI / 2; lens.position.set(0, 0, -F * 0.6); U.add(lens);   // front objective
  const lg = new THREE.Mesh(new THREE.CircleGeometry(H * 0.19, 24), mGlass); lg.position.z = -F * 1.36; lg.rotation.y = Math.PI; U.add(lg);
  const led = new THREE.Mesh(new THREE.SphereGeometry(F * 0.28, 12, 8), mLed); led.position.set(-W * 0.06, H / 2 + F * 0.9, D * 0.8); U.add(led);
  for (const [sx, sy] of [[-0.3, 0.5], [0.3, 0.5], [-0.3, -0.5], [0.3, -0.5]]) { const sc = new THREE.Mesh(new THREE.CylinderGeometry(F * 0.22, F * 0.22, F * 0.3, 10), mTrim); sc.rotation.x = Math.PI / 2; sc.position.set(sx * W, sy * (H + F * 1.1), D + F * 0.15); U.add(sc); }
  const bx = (w, h, d, m, x, y, z) => { const b = new THREE.Mesh(new THREE.BoxGeometry(w, h, d), m); b.position.set(x, y, z); U.add(b); return b; };
  const cyl = (r, l, m, x, y, z, ax = 'z', seg = 16) => { const cc = new THREE.Mesh(new THREE.CylinderGeometry(r, r, l, seg), m); if (ax === 'z') cc.rotation.x = Math.PI / 2; else if (ax === 'x') cc.rotation.z = Math.PI / 2; cc.position.set(x, y, z); U.add(cc); return cc; };
  // rangefinder pod variants
  const top = H / 2 + F * 1.6;
  if (sk.pod === 'top') { cyl(F * 0.9, D * 1.4, mTrim, W * 0.18, top, D * 0.3); cyl(F * 0.6, F * 0.4, mGlow, W * 0.18, top, D * 0.3 - D * 0.72); }
  else if (sk.pod === 'side') { cyl(F * 1.1, D * 1.2, mTrim, -W / 2 - F * 2.2, 0, D * 0.4); cyl(F * 0.75, F * 0.4, mGlow, -W / 2 - F * 2.2, 0, D * 0.4 - D * 0.62); }
  else if (sk.pod === 'twin') for (const sx of [-0.22, 0.22]) { cyl(F * 0.65, D * 1.3, mTrim, sx * W, top, D * 0.35); cyl(F * 0.45, F * 0.3, mGlow, sx * W, top, D * 0.35 - D * 0.66); }
  else if (sk.pod === 'long') { bx(W * 0.7, F * 1.4, D * 1.8, mTrim, 0, top, D * 0.2); cyl(F * 0.55, F * 0.3, mGlow, W * 0.25, top, D * 0.2 - D * 0.91); cyl(F * 0.55, F * 0.3, mLed, -W * 0.25, top, D * 0.2 - D * 0.91); }
  else if (sk.pod === 'toy') { const b = new THREE.Mesh(new THREE.SphereGeometry(F * 1.5, 16, 12), std(sk.trim, 0.1, 0.45)); b.position.set(W * 0.2, top, D * 0.4); U.add(b); cyl(F * 0.8, F * 0.5, mGlow, W * 0.2, top + F * 1.2, D * 0.4, 'y'); }
  else if (sk.pod === 'drill') { const dr = new THREE.Mesh(new THREE.ConeGeometry(F * 0.9, F * 3.2, 8), std(sk.glow, 0.2, 0.2, sk.glow)); dr.rotation.x = -Math.PI / 2; dr.position.set(0, top + F * 0.9, D + F * 1.6); U.add(dr);
    for (let k = 0; k < 3; k++) { const rg = new THREE.Mesh(new THREE.TorusGeometry(F * (0.8 - k * 0.2), F * 0.12, 6, 14), mTrim); rg.position.set(0, top + F * 0.9, D + F * (0.6 + k * 0.8)); U.add(rg); } bx(W * 0.3, F * 0.6, D, mTrim, 0, top + F * 0.1, D * 0.5); }
  else if (sk.pod === 'crystal') { const cr = new THREE.Mesh(new THREE.OctahedronGeometry(F * 1.6), std(sk.glow, 0.2, 0.1, sk.glow)); cr.scale.set(0.6, 1.4, 0.6); cr.position.set(0, top + F * 0.6, D * 0.4); U.add(cr); bx(W * 0.4, F * 0.4, D * 0.6, mTrim, 0, top - F * 0.9, D * 0.4); }
  else if (sk.pod === 'turbine') { const tb = cyl(F * 1.5, D * 0.9, mTrim, W * 0.15, top + F * 0.4, D * 0.4, 'z', 20); for (let k = 0; k < 8; k++) { const bl = bx(F * 0.25, F * 2.6, D * 0.1, mFrame, W * 0.15, top + F * 0.4, D * 0.4 - D * 0.46); bl.rotation.z = k * Math.PI / 8; } tb.userData.spin = 1; }
  // character extras
  if (sk.extra === 'antenna') { cyl(F * 0.12, H * 0.9, mDark, W / 2 - F, H / 2 + H * 0.45, D * 0.7, 'y', 6); const tip = new THREE.Mesh(new THREE.SphereGeometry(F * 0.25, 8, 6), mLed); tip.position.set(W / 2 - F, H / 2 + H * 0.9, D * 0.7); U.add(tip); }
  else if (sk.extra === 'dial') { cyl(F * 1.1, F * 0.8, mTrim, W / 2 + F * 1.6, H * 0.15, D * 0.5, 'x', 20); for (let k = 0; k < 12; k++) { const t = bx(F * 0.82, F * 0.18, F * 0.18, mFrame, W / 2 + F * 1.6, H * 0.15 + Math.cos(k / 12 * 6.283) * F * 1.12, D * 0.5 + Math.sin(k / 12 * 6.283) * F * 1.12); t.rotation.x = k / 12 * 6.283; } }
  else if (sk.extra === 'battery') { bx(F * 1.6, H * 0.6, D * 0.9, mDark, W / 2 + F * 1.8, -H * 0.1, D * 0.45); bx(F * 1.7, F * 0.4, D * 0.95, mFrame, W / 2 + F * 1.8, H * 0.18, D * 0.45); }
  else if (sk.extra === 'canister') { cyl(F * 1.0, H * 0.7, std('#c8b030', 0.3, 0.4), W / 2 + F * 1.8, 0, D * 0.5, 'y', 14); cyl(F * 0.7, H * 0.4, std('#000000', 0, 0.3, '#a0ff30'), W / 2 + F * 1.8, 0, D * 0.5, 'y', 14).scale.set(1.45, 1, 1.45); }
  else if (sk.extra === 'wire') { const cv = new THREE.CatmullRomCurve3([V(-W / 2, -H / 2, D * 0.5), V(-W * 0.7, -H, D * 0.2), V(-W * 0.3, -H * 1.5, -D * 0.2), V(W * 0.2, -H * 1.6, -D * 0.6)]); U.add(new THREE.Mesh(new THREE.TubeGeometry(cv, 24, F * 0.18, 6), std('#c04020', 0.2, 0.6))); }
  else if (sk.extra === 'knob') { cyl(F * 1.0, F * 1.0, std(sk.trim, 0.2, 0.4), W / 2 + F * 1.3, H * 0.2, D * 0.6, 'x', 12); cyl(F * 0.6, F * 0.6, mGlow, -W / 2 - F * 1.3, H * 0.2, D * 0.6, 'x', 12); }
  else if (sk.extra === 'tassel') { const cv = new THREE.CatmullRomCurve3([V(W * 0.45, -H / 2 - F, D * 0.6), V(W * 0.5, -H * 0.9, D * 0.6), V(W * 0.48, -H * 1.3, D * 0.62)]); U.add(new THREE.Mesh(new THREE.TubeGeometry(cv, 12, F * 0.15, 6), std('#c02020', 0, 0.8))); }
  else if (sk.extra === 'fins') for (const sx of [-1, 1]) { const fs = new THREE.Shape(); fs.moveTo(0, 0); fs.lineTo(F * 3, F * 0.8); fs.lineTo(F * 3, F * 1.6); fs.lineTo(0, F * 1.2); fs.closePath(); const fm = ext(fs, F * 0.25, 0, mTrim); fm.position.set(sx * (W / 2 + F), H * 0.1, D * 0.3); fm.rotation.y = sx > 0 ? 0 : Math.PI; U.add(fm); }
  else if (sk.extra === 'teeth') for (let k = 0; k < 6; k++) { const t = new THREE.Mesh(new THREE.ConeGeometry(F * 0.35, F * 1.1, 4), std('#e8e0c0', 0.1, 0.5)); t.position.set(-W * 0.35 + k * W * 0.14, -H / 2 - F * 1.4, D + F * 0.4); t.rotation.z = Math.PI; U.add(t); }
  // mount arm: from the housing's right side across to the tube, with a rail clamp and two bolts
  const tubeX = W / 2 + F * 3;
  bx(tubeX - W / 2, F * 1.4, D * 0.6, mTrim, W / 2 + (tubeX - W / 2) / 2, -H * 0.15, D * 0.45);
  bx(F * 1.6, H * 0.6, D * 1.1, mFrame, tubeX, -H * 0.15, D * 0.45);
  for (const zz of [0.15, 0.75]) cyl(F * 0.3, F * 1.8, mDark, tubeX, -H * 0.15, D * zz, 'x', 8);
  U.traverse((o) => { if (o.isMesh) { o.castShadow = false; o.frustumCulled = false; } });
  // place on the gun: left of the tube (gun +X), ~40% back from the muzzle, at the tube's upper third; local x(right)->gun -X, y->gun +Z, z(rear)->gun +Y
  const R = new THREE.Group(); R.name = 'RlsMount_' + g;
  R.matrixAutoUpdate = true; U.quaternion.setFromRotationMatrix(new THREE.Matrix4().makeBasis(V(-1, 0, 0), V(0, 0, 1), V(0, 1, 0)));
  const halfW = (box.max.x - box.min.x) / 2;
  U.position.set(c.x + halfW * 0.7 + tubeX, box.max.y - Math.min(L * 0.9, Math.max(L * 0.6, 0.5)), c.z + (box.max.z - c.z) * 0.3);
  // box-projected UVs (metres x 40) so every part gets the wear at the same scale whatever its primitive
  U.traverse((o) => { if (!o.isMesh || !o.material || !o.material.map) return; const gm = o.geometry, P = gm.attributes.position, Nn = gm.attributes.normal; if (!P || !Nn) return;
    const uv = new Float32Array(P.count * 2); for (let i = 0; i < P.count; i++) { const nx = Math.abs(Nn.getX(i)), ny = Math.abs(Nn.getY(i)), nz = Math.abs(Nn.getZ(i)), x = P.getX(i) * 40, y = P.getY(i) * 40, z = P.getZ(i) * 40;
      if (nx >= ny && nx >= nz) { uv[i * 2] = y; uv[i * 2 + 1] = z; } else if (ny >= nz) { uv[i * 2] = x; uv[i * 2 + 1] = z; } else { uv[i * 2] = x; uv[i * 2 + 1] = y; } }
    gm.setAttribute('uv', new THREE.BufferAttribute(uv, 2)); });
  R.add(U); return R;
}
