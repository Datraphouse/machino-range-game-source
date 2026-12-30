// Mixamo moves for the hands, legs and whole body: jab, flying kick, grenade throw, drinking, opening a lid, kneeling work, CPR, falling, crawling, getting up.
// Data: mxdata.js (mkacts.py). TL turns game time into clip time, so the hit, the release and the sip land when the game needs them.
import * as THREE from 'three';
import { BN, HD, B64 } from './mxdata.js';
const D = (() => { const s = atob(B64), u = new Uint8Array(s.length); for (let i = 0; i < s.length; i++) u[i] = s.charCodeAt(i); return new Int16Array(u.buffer); })(), Q0 = 3, F0 = 3 + BN.length * 4;
// [game time (or share of the whole when rel), clip time]; a third value 'cut' blends straight from one pose to the next instead of playing what lies between
export const TL = {
  punch: { c: 'punch', k: [[0, 0.22], [0.05, 0.36], [0.17, 0.56], [0.24, 0.62], [0.58, 0.96]] },
  kick: { c: 'kick', k: [[0, 0.12], [0.2, 0.48], [0.32, 0.6], [0.72, 1.05]], full: 1, air: 1 },
  nade: { c: 'throw', k: [[0, 0.52], [0.34, 0.92], [0.36, 0.93]] },
  throw: { c: 'throw', k: [[0, 0.93], [0.07, 1.72, 'cut'], [0.145, 1.87], [0.5, 2.3]] },
  cell: { c: 'drink', rel: 1, k: [[0, 2.05], [0.3, 3.9], [0.78, 4.7], [1, 5.55]] }, med: { c: 'drink', rel: 1, k: [[0, 2.05], [0.27, 3.9], [0.82, 4.75], [1, 5.55]] },
  kit: { c: 'kneel', loop: 1, full: 1, gun: 1 }, revive: { c: 'cpr', loop: 1, full: 1, gun: 1 }, box: { c: 'lid', rel: 1, k: [[0, 4.5], [0.55, 5.6], [1, 6.9]] } };
const lerp = (a, b, u) => a + (b - a) * u, sm = (x) => (x = Math.min(1, Math.max(0, x)), x * x * (3 - 2 * x));
// where in the clip: [frame a, frame b, share]
function at(c, ct) { const h = HD[c], f = Math.min(h[1] - 1, Math.max(0, (ct - h[0]) * 30)), i = Math.min(h[1] - 2, Math.floor(f)); return [h[3] + i * h[2], h[3] + (i + 1) * h[2], f - i]; }
function when(L, t, T) { const h = HD[L.c]; if (L.loop) { const D_ = (h[1] - 1) / 30, p = t % (2 * D_); return at(L.c, h[0] + (p > D_ ? 2 * D_ - p : p)); } const K = L.k, x = L.rel ? t / T : t; let i = 1; while (i < K.length - 1 && x > K[i][0]) i++; const a = K[i - 1], b = K[i], u = Math.min(1, Math.max(0, (x - a[0]) / (b[0] - a[0]))); if (b[2]) { const p = at(L.c, a[1]), q = at(L.c, b[1]); return [p[0], q[0], sm(u)]; } return at(L.c, lerp(a[1], b[1], u)); }
const v3 = (o, w, n, k) => o.set(lerp(D[w[0] + n], D[w[1] + n], w[2]) / k, lerp(D[w[0] + n + 1], D[w[1] + n + 1], w[2]) / k, lerp(D[w[0] + n + 2], D[w[1] + n + 2], w[2]) / k), qa = new THREE.Quaternion(), qb = new THREE.Quaternion();
const rot = (o, w, i) => { const n = Q0 + i * 4; qa.set(D[w[0] + n], D[w[0] + n + 1], D[w[0] + n + 2], D[w[0] + n + 3]).normalize(); qb.set(D[w[1] + n], D[w[1] + n + 1], D[w[1] + n + 2], D[w[1] + n + 3]).normalize(); return o.copy(qa).slerp(qb, w[2]); };
// ---- first person: left hand in camera axes, measured from the head joint; off moves the whole path to where the camera can see it
const _h = { p: new THREE.Vector3(), d: new THREE.Vector3(), n: new THREE.Vector3() };
export const hand = (k, t, T, crawl) => handAt(crawl !== undefined ? loopAt('crawl', crawl) : when(TL[k], t, T)), handClip = (c, ct) => handAt(at(c, ct));
function handAt(w) { v3(_h.p, w, F0, 8192); v3(_h.d, w, F0 + 3, 32767).normalize(); v3(_h.n, w, F0 + 6, 32767).normalize(); return _h; }
export function leg(t, o) { const w = when(TL.kick, t, 1); for (let i = 0; i < 4; i++) v3(o[i], w, F0 + 9 + i * 3, 8192); return o; }
const loopAt = (c, t) => { const h = HD[c], L = (h[1] - 1) / 30; return at(c, h[0] + ((t % L) + L) % L); };
// ---- third person: lay the move over whatever the body is doing
const ARM_R = /^Right(Shoulder|Arm|ForeArm|Hand)/, LEGS = /UpLeg|Leg$|Foot|Toe/, SET = {}, q = new THREE.Quaternion(), hp = new THREE.Vector3(), hq = new THREE.Quaternion(), SPN = BN.indexOf('Spine'), HIP = BN.indexOf('Hips');
const aw = new THREE.Quaternion(); const pick = (m) => SET[m] ||= BN.map((n, i) => [i, 'mixamorig' + n, n]).filter(([, , n]) => n !== 'Hips' && (m === 'all' || (m === 'gun' ? !ARM_R.test(n) : !ARM_R.test(n) && !LEGS.test(n))));
function lay(B, w, k, full, mode, y) { const H = B.mixamorigHips; rot(hq, w, HIP); if (full > 0) { if (y) { v3(hp, w, 0, 8192); H.position.lerp(hp, k * full); } H.quaternion.slerp(hq, k * full); }
  for (const [i, n, s] of pick(mode)) { const b = B[n]; if (!b) continue; rot(q, w, i); const lg = LEGS.test(s); if (lg && full <= 0) continue; if (i === SPN) q.premultiply(hq).premultiply(qb.copy(H.quaternion).invert()); b.quaternion.slerp(q, lg ? k * full : k); } H.updateMatrixWorld(true); }
export function actBody(B, A, still) { const L = TL[A.k]; if (!L) return null; const o = Math.min(0.12, A.T * 0.2), k = sm(A.t / (L.gun ? 0.3 : 0.08)) * (1 - sm((A.t - A.T + o) / o)), f = L.air ? 1 : L.full ? still : 0, all = L.gun && f > 0.5, ra = B.mixamorigRightArm; ra.updateWorldMatrix(true, false); ra.getWorldQuaternion(aw); lay(B, when(L, A.t, A.T), k, f, all ? 'all' : f > 0 ? 'gun' : 'up', !L.air);
  if (!all) { ra.parent.getWorldQuaternion(q).invert().multiply(aw); ra.quaternion.slerp(q, 0.85); ra.updateMatrixWorld(true); }      // the gun arm keeps pointing where it did, however far the chest turns
  return { k, gun: !(all && k > 0.4) }; }
export const FALL = 0.75, RISE = 0.95;
export function downBody(B, t, cr) { const a = sm(t / 0.12), c = sm((t - FALL + 0.25) / 0.3); if (c < 1) lay(B, at('fall', 1.85 + Math.min(1, t / FALL) * 0.75), a, 1, 'all', true); if (c > 0) lay(B, loopAt('crawl', cr), c, 1, 'all', true); }
export function riseBody(B, t, cr) { const k = 1 - sm((t - RISE + 0.25) / 0.25), c = 1 - sm(t / 0.22); lay(B, at('getup', 1.02 + Math.min(1, t / RISE) * 0.95), k, 1, 'all', true); if (c > 0) lay(B, loopAt('crawl', cr), c, 1, 'all', true); return k; }
export const CRAWL = 0.88 / 1.8;      // metres a second the crawl clip covers
