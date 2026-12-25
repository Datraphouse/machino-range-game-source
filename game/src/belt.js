// Visible ammo belts. The gun file holds ONE linked round; this lays copies of it along a path from the magazine mouth to the feed tray
// and pulls the whole belt one round per shot. The belt is parented to the magazine, so it leaves with the drum on a reload.
// Path points are [y (towards the belt side), z (up), forward slide] in gun mm, first point = feed end; `at` = [y, z] of the baked round.
import * as THREE from 'three';
const ease = (x, a, b) => { const t = Math.min(1, Math.max(0, (x - a) / (b - a))); return t * t * (3 - 2 * t); };
const DEFS = {}, ST = {}, _m = new THREE.Matrix4(), _q = new THREE.Quaternion(), _p = new THREE.Vector3(), _s = new THREE.Vector3(1, 1, 1), _z = new THREE.Vector3(0, 0, 0), XA = new THREE.Vector3(1, 0, 0);
function table(d) {                                         // arc-length table of the path
  const c = new THREE.CatmullRomCurve3(d.path.map((p) => new THREE.Vector3(...p)), false, 'centripetal'), P = c.getPoints(160), T = [0];
  for (let i = 1; i < P.length; i++) T.push(T[i - 1] + Math.hypot(P[i].x - P[i - 1].x, P[i].y - P[i - 1].y));
  return { P, T, L: T[T.length - 1] }; }
function at(t, s, out) { const { P, T } = t; let i = 1; while (i < T.length - 1 && T[i] < s) i++; return out.lerpVectors(P[i - 1], P[i], Math.min(1, Math.max(0, (s - T[i - 1]) / (T[i] - T[i - 1])))); }
// swap the single baked round for an instanced belt riding on the magazine
export function beltInit(g, d, root, magSocket) {
  const o = root.getObjectByName('Belt'); if (!o || !o.isMesh || !magSocket) { console.warn('belt: no round mesh', g); return; }
  const t = table(d), n = Math.ceil(t.L / d.pitch) + 1, im = new THREE.InstancedMesh(o.geometry, o.material, n);
  im.name = 'Belt'; im.castShadow = true; im.frustumCulled = false; im.position.copy(o.position); im.quaternion.copy(o.quaternion); im.scale.copy(o.scale); o.parent.add(im); o.removeFromParent();
  im.boundingBox = new THREE.Box3().setFromCenterAndSize(new THREE.Vector3(...d.magc.map((v) => v / 1000)), new THREE.Vector3(0.01, 0.01, 0.01));   // measured size = the drum's middle, so hands still grab the drum and not the belt
  im.boundingSphere = new THREE.Sphere(new THREE.Vector3(), 0.4);
  root.updateWorldMatrix(true, true); magSocket.updateWorldMatrix(true, false); magSocket.attach(im);
  DEFS[g] = { d, t, n }; ST[g] = { ammo: null, pull: 9, amp: 0, ph: 0, seen: new Map() }; lay(g, im, 1e9, 0, 0, 0); }
function lay(g, im, ammo, off, lead, amp, ph = 0) {
  const { d, t, n } = DEFS[g], a = new THREE.Vector3(), b = new THREE.Vector3(), c = new THREE.Vector3();
  for (let k = 0; k < n; k++) { const s = k * d.pitch + off + lead;
    if (k >= ammo || s > t.L || s < -0.2 * d.pitch) { im.setMatrixAt(k, _m.compose(_z, _q.identity(), _z)); continue; }
    at(t, s, a); at(t, Math.max(0, s - 6), b); at(t, Math.min(t.L, s + 6), c);
    const w = Math.sin(Math.PI * Math.min(1, s / t.L)) ** 2, wv = amp * w * Math.sin(s * 0.05 - ph), th = Math.atan2(c.y - b.y, c.x - b.x) + wv * 0.03;
    _p.set((a.z + amp * 0.35 * w * Math.sin(s * 0.031 + ph * 0.7)) / 1000, (a.y + wv - d.at[1]) / 1000, -(a.x - d.at[0]) / 1000);
    im.setMatrixAt(k, _m.compose(_p, _q.setFromAxisAngle(XA, th), _s)); }
  im.instanceMatrix.needsUpdate = true; }
// every frame for the gun in hand. R = seconds into this gun's reload (or -1), sp = its reload timing, boxes = magazine bones holding a belt
export function beltTick(g, dt, ammo, mag, R, sp, speed, bones) {
  const D = DEFS[g]; if (!D) return null; const st = ST[g], d = D.d;
  if (st.ammo !== null && ammo === st.ammo - 1 && R < 0) { st.pull = 0; st.amp = Math.min(4.2, st.amp + 1.7); } st.ammo = ammo;
  st.pull += dt; st.ph += dt * 46; st.amp = Math.max(Math.min(1.1, speed * 0.16), st.amp * Math.exp(-5.5 * dt));
  const T = d.pullT || 0.055, u = Math.min(1, st.pull / T); let off = d.pitch * (1 - u * u * (3 - 2 * u)); if (st.pull > T) off = -d.pitch * 0.07 * Math.exp(-(st.pull - T) * 45) * Math.sin((st.pull - T) * 70);   // yanked one round in, tiny bounce against the pawl
  let lead = 0, show = ammo;
  if (R >= 0 && sp) { const S0 = d.stub, o = sp.open ?? 0.3, gr = sp.grab ?? 0.5, seat = sp.seat ?? 1.5, bl = sp.belt ?? seat + 0.2;
    lead = S0 * (ease(R, o, gr - 0.04) - ease(R, bl, bl + 0.34)); if (R > (sp.pouch ?? 1)) show = mag; st.amp = Math.max(st.amp, 2.2 * (ease(R, gr, gr + 0.1) - ease(R, bl + 0.3, bl + 0.6))); }
  for (const b of bones) { if (!b) continue; let im = st.seen.get(b); if (!im) { im = b.getObjectByName('Belt'); if (!im) continue; if (im.instanceMatrix.count !== D.n) im.count = D.n; st.seen.set(b, im); } lay(g, im, show, off, lead, st.amp, st.ph); }
  return (window.__belt = { g, off, lead, show, amp: st.amp }); }
