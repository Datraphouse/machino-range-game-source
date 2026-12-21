// Dynamic tentacles for skinned bone chains (R.D.U Drone). Verlet chain per tentacle, pinned at the root bone,
// pulled back toward the rest shape (stiffness falls off to the tip), with gravity, drag and a slow travelling wave so
// the cables never look frozen. Each frame the bones are re-aimed at the simulated points (rest twist kept).
import * as THREE from 'three';

const _v = new THREE.Vector3(), _a = new THREE.Vector3(), _b = new THREE.Vector3(), _q = new THREE.Quaternion(), _qi = new THREE.Quaternion();
const Y = new THREE.Vector3(0, 1, 0);

export function createTentacles(root, opt = {}) {
  const o = Object.assign({ gravity: 1.6, drag: 2.2, stiffRoot: 26, stiffTip: 2.5, wave: 0.55, waveSpeed: 1.7, iters: 6 }, opt);
  const chains = [];
  const byChain = {};
  root.traverse((b) => { if (b.isBone) { const m = /^(T[A-Z]{2})_(\d+)$/.exec(b.name); if (m) (byChain[m[1]] = byChain[m[1]] || [])[+m[2]] = b; } });
  root.updateMatrixWorld(true);
  for (const [name, bones] of Object.entries(byChain)) {
    const n = bones.length, rest = bones.map((b) => b.quaternion.clone());
    const len = []; const pts = [], prev = [], restLocal = [];
    const base = bones[0].parent; base.updateMatrixWorld(true);
    const inv = base.matrixWorld.clone().invert();
    for (let i = 0; i <= n; i++) {
      const p = i < n ? bones[i].getWorldPosition(new THREE.Vector3()) : bones[n - 1].localToWorld(new THREE.Vector3(0, bones[n - 1].userData.len || chainLen(bones[n - 1]), 0));
      pts.push(p.clone()); prev.push(p.clone()); restLocal.push(p.clone().applyMatrix4(inv));
    }
    for (let i = 0; i < n; i++) len.push(pts[i].distanceTo(pts[i + 1]));
    chains.push({ name, bones, rest, len, pts, prev, restLocal, base, phase: Math.random() * 6.28, n });
  }
  function chainLen(b) { const c = b.children.find((x) => x.isBone); return c ? c.position.length() : (b.position.length() || 0.04); }

  let t = 0;
  function update(dt) {
    dt = Math.min(dt, 1 / 30); t += dt;
    for (const c of chains) {
      c.base.updateMatrixWorld(true);
      const M = c.base.matrixWorld, sc = new THREE.Vector3().setFromMatrixScale(M).x;
      const target = c.restLocal.map((p) => p.clone().applyMatrix4(M));
      c.pts[0].copy(target[0]); c.prev[0].copy(target[0]);
      // wave: sideways push travelling to the tip, perpendicular to the rest direction
      const dir = _a.subVectors(target[c.n], target[0]).normalize(), side = _b.crossVectors(dir, Y).normalize();
      if (side.lengthSq() < 0.1) side.set(1, 0, 0);
      for (let i = 1; i <= c.n; i++) {
        const k = i / c.n, p = c.pts[i], q = c.prev[i];
        const vel = _v.subVectors(p, q).multiplyScalar(Math.max(0, 1 - o.drag * dt));
        q.copy(p); p.add(vel);
        p.y -= o.gravity * k * dt * dt;
        const stiff = o.stiffRoot + (o.stiffTip - o.stiffRoot) * Math.pow(k, 0.6);
        const tg = target[i].clone().addScaledVector(side, o.wave * 0.09 * k * Math.sin(t * o.waveSpeed - i * 0.55 + c.phase))
          .addScaledVector(Y, o.wave * 0.04 * k * Math.cos(t * o.waveSpeed * 0.7 - i * 0.4 + c.phase));
        p.lerp(tg, Math.min(1, stiff * dt * dt * 8));
      }
      for (let it = 0; it < o.iters; it++) for (let i = 0; i < c.n; i++) {        // length constraints, root pinned
        const a = c.pts[i], b = c.pts[i + 1], d = _v.subVectors(b, a), L = d.length() || 1e-6, e = (L - c.len[i]) / L;
        if (i === 0) b.addScaledVector(d, -e); else { a.addScaledVector(d, 0.5 * e); b.addScaledVector(d, -0.5 * e); }
      }
      // aim bones down the chain
      for (let i = 0; i < c.n; i++) {
        const b = c.bones[i]; b.quaternion.copy(c.rest[i]); b.updateMatrixWorld(true);
        const pq = b.parent.getWorldQuaternion(_qi).invert();
        const want = _v.subVectors(c.pts[i + 1], c.pts[i]).normalize().applyQuaternion(pq);
        const have = _a.copy(Y).applyQuaternion(c.rest[i]);
        b.quaternion.premultiply(_q.setFromUnitVectors(have, want)); b.updateMatrixWorld(true);
      }
    }
  }
  return { update, chains, opt: o };
}
