// Two-hand handgun hold, solved per gun on its real mesh by qa_keep/pgrip.js: both thumbs forward on the left, support fingers wrapped over the shooting fingers.
// H = right hand, LM = left hand (in <gun>_root space); R / Ion / Ioff / L = finger joints. Used by first and third person.
import * as THREE from 'three';
import DATA from './pistolgrip.json';
const C = {};
export function pgOf(g) {
  const D = window.__PGD && window.__PGD[g] || DATA[g]; if (!D) return null; if (C[g] && C[g].D === D) return C[g];
  const M = (a) => new THREE.Matrix4().compose(new THREE.Vector3(a[0], a[1], a[2]), new THREE.Quaternion(a[3], a[4], a[5], a[6]), new THREE.Vector3(1, 1, 1)), F = (s, o) => { const r = {}; for (const f in o) o[f].forEach((q, i) => { r['mixamorig' + s + 'Hand' + f + (i + 1)] = new THREE.Quaternion(...q); }); return r; };
  const H = M(D.H); return (C[g] = { D, pump: !!D.pump, H, HI: H.clone().invert(), LM: M(D.L), R: F('Right', D.R), Ion: F('Right', { Index: D.On }), Ioff: F('Right', { Index: D.Off }), L: F('Left', D.F) });
}
