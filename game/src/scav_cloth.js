// Runtime tabard cloth for the Crimson Scavenger: verlet particles on the exported bone chains (tabF_c*_r*, tabB_c*_r*),
// pinned top row rides the Hips, goal springs keep the canvas shape, distance constraints (vertical + lateral, front split below the slit),
// collisions against leg capsules measured in Blender (rmax = every leg-armour vertex is inside), pushed to the flap's own side
// (front flap forward, back flap backward) so a flap can never be dragged through a leg. Bones are rotated to follow the particles.
import * as THREE from 'three';
const _v = new THREE.Vector3(), _a = new THREE.Vector3(), _b = new THREE.Vector3(), _q = new THREE.Quaternion(), _q2 = new THREE.Quaternion();
const _m = new THREE.Matrix4();
export const san = (n) => n.replace(/[\[\]\.:\/]/g, '');
export class TabardCloth {
  constructor(root, meta, opts = {}) {
    this.root = root; this.meta = meta; this.enabled = true; this.margin = opts.margin ?? 0.022;
    this.hips = root.getObjectByName('mixamorigHips');
    this.hips.updateWorldMatrix(true, true);
    const hipsInv = this.hips.matrixWorld.clone().invert();
    const hipsQ = this.hips.getWorldQuaternion(new THREE.Quaternion()), hipsQinv = hipsQ.clone().invert();
    // leg colliders: convex hulls (6 slices per leg bone) of the armour bound to that bone, measured in Blender (n.x <= d inside).
    // Blender (x,y,z) -> glTF (x,z,-y); planes stored in the bone's local frame (rest) so they ride the animated bone.
    this.bones = []; this.caps = meta.hulls.map((h) => {
      const bone = root.getObjectByName(san(h.bone)); if (!this.bones.includes(bone)) this.bones.push(bone);
      const inv = bone.matrixWorld.clone().invert(), R = new THREE.Matrix3().setFromMatrix4(bone.matrixWorld).transpose();
      const t = new THREE.Vector3().setFromMatrixPosition(bone.matrixWorld);
      const planes = h.planes.map(([x, y, z, d]) => { const n = new THREE.Vector3(x, z, -y); const nl = n.clone().applyMatrix3(R).normalize(); return [nl.x, nl.y, nl.z, d - n.dot(t)]; });
      const w = new THREE.Vector3(h.c[0], h.c[2], -h.c[1]);
      return { bone, planes, local: w.clone().applyMatrix4(inv), r: h.r, w, inv: null };
    });
    this.inv = new Map(this.bones.map((b) => [b, new THREE.Matrix4()]));
    this.sets = [];
    for (const key of ['tabF', 'tabB']) {
      const cfg = meta.chains[key]; const cols = [];
      for (let c = 0; c < cfg.cols; c++) {
        const bones = []; for (let i = 0; i < cfg.rows; i++) bones.push(root.getObjectByName(`${key}_c${c}_r${i}`));
        const rest = bones.map((b) => b.getWorldPosition(new THREE.Vector3()).applyMatrix4(hipsInv));
        rest.push(rest[rest.length - 1].clone().multiplyScalar(2).sub(rest[rest.length - 2]));   // tail joint
        const restQ = bones.map((b) => hipsQinv.clone().multiply(b.getWorldQuaternion(new THREE.Quaternion())));   // bone world rot relative to hips
        const n = rest.length;
        cols.push({ bones, rest, restQ, p: rest.map(() => new THREE.Vector3()), o: rest.map(() => new THREE.Vector3()), t: rest.map(() => new THREE.Vector3()),
          len: rest.slice(1).map((r, i) => r.distanceTo(rest[i])), p0: bones[0].position.clone() });
      }
      const lat = []; // lateral rest lengths per row between neighbouring columns
      for (let c = 0; c + 1 < cols.length; c++) lat.push(cols[c].rest.map((r, i) => r.distanceTo(cols[c + 1].rest[i])));
      const splitBelow = key === 'tabF' ? cfg.slit_z : null, split = cfg.split_cols || null;
      // forward (front) or backward (back) side in hips space
      const side = key === 'tabF' ? 1 : -1;
      const splitRow = cols[0].rest.map((r, i) => splitBelow != null && cols[0].bones[0].parent && (r.clone().applyMatrix4(this.hips.matrixWorld).y < splitBelow));
      this.sets.push({ key, cols, lat, split, splitRow, side });
    }
    this.fwdLocal = new THREE.Vector3(0, 0, 1);   // character faces +Z in glTF space; hips-local equivalent computed per frame
    this.reset(); this.acc = 0; this.lastHips = new THREE.Vector3(); this.hips.getWorldPosition(this.lastHips);
  }
  targets() {
    const M = this.hips.matrixWorld;
    const o = new THREE.Vector3();
    for (const s of this.sets) for (const c of s.cols) { this.colOffset(s, c, o); c.rest.forEach((r, i) => c.t[i].copy(r).add(o).applyMatrix4(M)); }
  }
  reset() {
    this.root.updateMatrixWorld(true); this.targets();
    for (const s of this.sets) for (const c of s.cols) c.t.forEach((t, i) => { c.p[i].copy(t); c.o[i].copy(t); });
  }
  updateCaps() {
    for (const b of this.bones) this.inv.get(b).copy(b.matrixWorld).invert();
    for (const c of this.caps) { c.w.copy(c.local).applyMatrix4(c.bone.matrixWorld); c.inv = this.inv.get(c.bone); }
  }
  // returns how far inside (>0) the most-penetrated hull the point is, after pushing it out to `margin` outside on the flap's own side
  collide(p, sideDir, margin = this.margin) {
    for (const c of this.caps) {
      if (c.w.distanceToSquared(p) > (c.r + margin) * (c.r + margin)) continue;
      _v.copy(p).applyMatrix4(c.inv);
      let worst = -1e9; for (const q of c.planes) { const e = q[0] * _v.x + q[1] * _v.y + q[2] * _v.z - q[3]; if (e > worst) worst = e; }
      if (worst >= margin) continue;   // outside by more than margin
      _a.copy(sideDir).transformDirection(c.inv);   // side direction in bone space
      let best = null, need = 1e9;
      for (const q of c.planes) {
        const e = q[0] * _v.x + q[1] * _v.y + q[2] * _v.z - q[3], push = margin - e, facing = q[0] * _a.x + q[1] * _a.y + q[2] * _a.z;
        const cost = push + (facing < -0.15 ? 10 : 0);   // never shove the flap to the wrong side of the leg
        if (cost < need) { need = cost; best = q; }
      }
      const push = margin - (best[0] * _v.x + best[1] * _v.y + best[2] * _v.z - best[3]);
      _v.x += best[0] * push; _v.y += best[1] * push; _v.z += best[2] * push;
      p.copy(_v).applyMatrix4(c.bone.matrixWorld);
    }
  }
  inside(p) {   // exact test against the hulls (QA)
    for (const c of this.caps) {
      if (c.w.distanceToSquared(p) > c.r * c.r) continue;
      _v.copy(p).applyMatrix4(c.inv); let ins = true;
      for (const q of c.planes) if (q[0] * _v.x + q[1] * _v.y + q[2] * _v.z - q[3] > 0) { ins = false; break; }
      if (ins) return true;
    }
    return false;
  }
  step(dt) {
    const g = -9.81 * dt * dt, damp = 0.965;
    this.targets(); this.updateCaps();
    const fwd = new THREE.Vector3(0, 0, 1).applyQuaternion(this.root.getWorldQuaternion(_q));
    for (const s of this.sets) {
      const sideDir = fwd.clone().multiplyScalar(s.side);
      for (const c of s.cols) {
        const n = c.p.length;
        c.p[0].copy(c.t[0]); c.o[0].copy(c.t[0]);
        for (let i = 1; i < n; i++) {
          const p = c.p[i], o = c.o[i]; _v.subVectors(p, o).multiplyScalar(damp); o.copy(p); p.add(_v); p.y += g;
          const k = 0.11 * Math.pow(0.78, i - 1); p.lerp(c.t[i], k);   // canvas stiffness: stronger near the belt
        }
      }
      for (let it = 0; it < 9; it++) {   // 6 solve iterations, then 3 collision-only passes
        if (it < 6) {
        for (const c of s.cols) for (let i = 1; i < c.p.length; i++) {   // vertical
          _v.subVectors(c.p[i], c.p[i - 1]); const d = _v.length() || 1e-6, L = c.len[i - 1];
          if (i === 1) c.p[i].copy(c.p[0]).addScaledVector(_v, L / d);
          else { _v.multiplyScalar((d - L) / d * 0.5); c.p[i - 1].add(_v); c.p[i].sub(_v); }
        }
        for (let ci = 0; ci + 1 < s.cols.length; ci++) {   // lateral
          const A = s.cols[ci], B = s.cols[ci + 1];
          for (let i = 1; i < A.p.length; i++) {
            if (s.split && s.split[0] === ci && s.splitRow[i]) continue;   // the slit: centre flaps swing apart
            _v.subVectors(B.p[i], A.p[i]); const d = _v.length() || 1e-6, L = s.lat[ci][i];
            _v.multiplyScalar((d - L) / d * 0.5 * 0.8); A.p[i].add(_v); B.p[i].sub(_v);
          }
        }
        }
        for (const c of s.cols) for (let i = 1; i < c.p.length; i++) this.collide(c.p[i], sideDir);
        // segment midpoints too (the canvas between joints)
        for (const c of s.cols) for (let i = 1; i < c.p.length; i++) {
          for (const u of [0.25, 0.5, 0.75]) {
            _b.copy(c.p[i - 1]).lerp(c.p[i], u); const bx = _b.x, by = _b.y, bz = _b.z; this.collide(_b, sideDir, this.margin * 1.3);
            _v.set(_b.x - bx, _b.y - by, _b.z - bz); if (_v.lengthSq() === 0) continue;
            c.p[i].addScaledVector(_v, i > 1 ? u * 1.6 : 1); if (i > 1) c.p[i - 1].addScaledVector(_v, (1 - u) * 1.6);
          }
        }
        // the canvas between neighbouring columns (bilinear skin): sample a 4x4 patch per cell, push the 4 corners
        for (let ci = 0; ci + 1 < s.cols.length; ci++) {
          const A = s.cols[ci], B = s.cols[ci + 1];
          for (let i = 1; i < A.p.length; i++) {
            if (s.split && s.split[0] === ci && s.splitRow[i]) continue;
            for (const u of [0.25, 0.5, 0.75]) for (const w of [0, 0.33, 0.67]) {
              _b.copy(A.p[i - 1]).lerp(B.p[i - 1], u).multiplyScalar(w).addScaledVector(_a.copy(A.p[i]).lerp(B.p[i], u), 1 - w);
              const bx = _b.x, by = _b.y, bz = _b.z; this.collide(_b, sideDir, this.margin * 1.6);
              _v.set(_b.x - bx, _b.y - by, _b.z - bz); if (_v.lengthSq() === 0) continue;
              const wa = (1 - u) * 1.6, wb = u * 1.6;
              A.p[i].addScaledVector(_v, wa * (1 - w)); B.p[i].addScaledVector(_v, wb * (1 - w));
              if (i > 1) { A.p[i - 1].addScaledVector(_v, wa * w); B.p[i - 1].addScaledVector(_v, wb * w); }
            }
          }
        }
      }
    }
  }
  // the bones only rotate, so the mesh follows rest-length segments: make the particles inextensible (top-down) and
  // re-collide, alternating, so what is skinned is exactly what was collided
  ftl() {
    const fwd = new THREE.Vector3(0, 0, 1).applyQuaternion(this.root.getWorldQuaternion(_q));
    for (const s of this.sets) {
      const sideDir = fwd.clone().multiplyScalar(s.side);
      for (let r = 0; r < 4; r++) for (const c of s.cols) for (let i = 1; i < c.p.length; i++) {
        _v.subVectors(c.p[i], c.p[i - 1]); const d = _v.length() || 1e-6; c.p[i].copy(c.p[i - 1]).addScaledVector(_v, c.len[i - 1] / d);
        if (r < 3) { this.collide(c.p[i], sideDir, this.margin);
          for (const u of [0.33, 0.67]) { _b.copy(c.p[i - 1]).lerp(c.p[i], u); const bx = _b.x, by = _b.y, bz = _b.z; this.collide(_b, sideDir, this.margin * 1.3);
            c.p[i].x += (_b.x - bx) / u; c.p[i].y += (_b.y - by) / u; c.p[i].z += (_b.z - bz) / u; } }
      }
    }
  }
  // closed-loop guarantee: check a subsample of the real skinned tabard vertices; any inside a hull pushes the end
  // particle of its main cloth bone out along the same vector (bones point at particles), then re-pose. 3 passes max.
  setupGuard(meshes, every = 2) {
    const byName = new Map();
    for (const s of this.sets) s.cols.forEach((c) => c.bones.forEach((b, i) => byName.set(b.name, { c, i })));
    this.guardV = [];
    for (const m of meshes) {
      const si = m.geometry.attributes.skinIndex, sw = m.geometry.attributes.skinWeight;
      for (let v = 0; v < si.count; v += every) {
        let bi = 0; for (let k = 1; k < 4; k++) if (sw.getComponent(v, k) > sw.getComponent(v, bi)) bi = k;
        const hit = byName.get(m.skeleton.bones[si.getComponent(v, bi)].name);
        if (hit) this.guardV.push({ m, v, ...hit });
      }
    }
  }
  guard() {
    if (!this.guardV) return 0;
    const fwd = new THREE.Vector3(0, 0, 1).applyQuaternion(this.root.getWorldQuaternion(_q)); let n = 0;
    const P = new THREE.Vector3(), P0 = new THREE.Vector3(), push = new Map();
    for (let pass = 0; pass < 3; pass++) {
      this.hips.updateMatrixWorld(true); this.updateCaps(); push.clear(); n = 0;
      for (const g of this.guardV) {
        g.m.getVertexPosition(g.v, P); P.applyMatrix4(g.m.matrixWorld);
        if (!this.inside(P)) continue; n++;
        const side = this.sets[0].cols.includes(g.c) ? 1 : -1;
        P0.copy(P); this.collide(P, _v.copy(fwd).multiplyScalar(side), this.margin * 0.7);
        const key = g.c.p[g.i + 1], d = P.sub(P0), cur = push.get(key);
        if (!cur || d.lengthSq() > cur.lengthSq()) push.set(key, d.clone());
      }
      if (!n) break;
      for (const [p, d] of push) p.addScaledVector(d, 1.5);
      this.pose();
    }
    return n;
  }
  pose() {
    const hipsQ = this.hips.getWorldQuaternion(new THREE.Quaternion());
    const o = new THREE.Vector3();
    for (const s of this.sets) for (const c of s.cols) {
      c.bones[0].position.copy(c.p0).add(this.colOffset(s, c, o));
      let parentQ = hipsQ.clone();
      for (let i = 0; i < c.bones.length; i++) {
        const b = c.bones[i];
        const restW = hipsQ.clone().multiply(c.restQ[i]);
        _a.subVectors(c.t[i + 1], c.t[i]).normalize(); _b.subVectors(c.p[i + 1], c.p[i]).normalize();
        const qW = _q2.setFromUnitVectors(_a, _b).multiply(restW);
        b.quaternion.copy(parentQ.clone().invert().multiply(qW));
        parentQ = qW.clone();
      }
    }
  }
  // Rigid belt strip (Hips-weighted tabard verts above the pin row): the thighs rise into its corners when running.
  // Re-skin it to 2 runtime bones per flap (left/right, children of Hips) that slide along the flap's side when a hull pushes in;
  // the pin rows of the cloth columns ride the same offset so the canvas stays continuous.
  setupBand(meshes) {
    const H = this.hips, hb = (sk) => sk.bones.indexOf(H);
    const pinY = this.sets[0].cols[0].rest[0].y;
    const zMid = (this.sets[0].cols[0].rest[0].z + this.sets[1].cols[0].rest[0].z) / 2;
    const fz = Math.sign(this.sets[0].cols[0].rest[0].z - zMid);
    this.band = this.sets.map((s) => ({ s, off: [new THREE.Vector3(), new THREE.Vector3()], bones: [0, 1].map((k) => { const b = new THREE.Bone(); b.name = `band_${s.key}_${k}`; H.add(b); return b; }), samples: [] }));
    let xmax = 0; for (const s of this.sets) for (const c of s.cols) xmax = Math.max(xmax, Math.abs(c.rest[0].x));
    this.bandX = xmax || 1;
    for (const m of meshes) {
      const sk = m.skeleton, hi = hb(sk); if (hi < 0) continue;
      const hInv = sk.boneInverses[hi];
      const bones = sk.bones.slice(), invs = sk.boneInverses.map((x) => x.clone()), idx = {};
      for (const B of this.band) B.bones.forEach((b, k) => { idx[b.name] = bones.length; bones.push(b); invs.push(hInv.clone()); });
      const pos = m.geometry.attributes.position, si = m.geometry.attributes.skinIndex, sw = m.geometry.attributes.skinWeight;
      let yTop = -1e9; const loc = [];
      for (let i = 0; i < pos.count; i++) { const l = new THREE.Vector3().fromBufferAttribute(pos, i).applyMatrix4(m.bindMatrix).applyMatrix4(hInv); loc.push(l); if (si.getX(i) === hi && sw.getX(i) > 0.99) yTop = Math.max(yTop, l.y); }
      for (let i = 0; i < pos.count; i++) {
        if (si.getX(i) !== hi) continue;   // Hips share (rigid strip + the blend zone under the pin row) moves to the band
        const wh = sw.getX(i);
        const l = loc[i], B = this.band[Math.sign(l.z - zMid) === fz ? 0 : 1];
        const h = 1;   // the strip slides as one piece (its top edge tucks under the belt plate)
        const sx = THREE.MathUtils.clamp(0.5 + l.x / (2 * this.bandX), 0, 1);
        const w0 = wh * sx, w1 = wh * (1 - sx);
        si.setXYZW(i, idx[B.bones[0].name], idx[B.bones[1].name], si.getY(i), si.getZ(i)); sw.setXYZW(i, w0, w1, sw.getY(i), sw.getZ(i));
        if (wh > 0.4 && i % 2 === 0) B.samples.push({ l, sx, h });
      }
      si.needsUpdate = sw.needsUpdate = true;
      m.bind(new THREE.Skeleton(bones, invs), m.bindMatrix);
    }
  }
  updateBand(dt) {
    if (!this.band) return;
    const M = this.hips.matrixWorld, Mi = _m.copy(M).invert();
    const fwd = new THREE.Vector3(0, 0, 1).applyQuaternion(this.root.getWorldQuaternion(_q));
    for (const B of this.band) {
      const side = fwd.clone().multiplyScalar(B.s.side), need = [new THREE.Vector3(), new THREE.Vector3()];
      for (const smp of B.samples) {
        const P = this._bp || (this._bp = new THREE.Vector3()), P0 = this._bp0 || (this._bp0 = new THREE.Vector3());
        P.copy(smp.l).addScaledVector(B.off[0], smp.h * smp.sx).addScaledVector(B.off[1], smp.h * (1 - smp.sx)).applyMatrix4(M);
        P0.copy(P); this.collide(P, side, this.margin);   // collide() uses the _a/_b scratch vectors itself
        if (P0.distanceToSquared(P) === 0) continue;
        _b.copy(P).applyMatrix4(Mi).sub(P0.applyMatrix4(Mi));   // hips-local push vector at this sample
        const k = smp.sx > 0.5 ? 0 : 1, wgt = smp.h * (k === 0 ? smp.sx : 1 - smp.sx);
        _b.divideScalar(Math.max(wgt, 0.5));
        if (_b.lengthSq() > need[k].lengthSq()) need[k].copy(_b);
      }
      for (let k = 0; k < 2; k++) {
        if (need[k].lengthSq() > 0) B.off[k].add(need[k]); else B.off[k].multiplyScalar(Math.exp(-dt * 3));   // push out at once, ease back when clear
        if (B.off[k].length() > 0.12) B.off[k].setLength(0.12);
        B.bones[k].position.copy(B.off[k]);
      }
    }
  }
  colOffset(s, c, out) {   // the pin offset for a column = its share of the band offsets
    out.set(0, 0, 0); if (!this.band) return out;
    const B = this.band[this.sets.indexOf(s)], sx = THREE.MathUtils.clamp(0.5 + c.rest[0].x / (2 * this.bandX), 0, 1);
    return out.addScaledVector(B.off[0], sx).addScaledVector(B.off[1], 1 - sx);
  }
  update(dt) {
    const hp = this.hips.getWorldPosition(new THREE.Vector3());
    if (hp.distanceTo(this.lastHips) > 0.6) this.reset();
    this.lastHips.copy(hp);
    if (!this.enabled) { if (this.band) for (const B of this.band) B.bones.forEach((b, k) => { B.off[k].set(0, 0, 0); b.position.set(0, 0, 0); }); for (const s of this.sets) for (const c of s.cols) for (const b of c.bones) b.quaternion.identity(); this.reset(); return; }
    this.updateCaps(); this.updateBand(dt);
    this.acc = Math.min(this.acc + dt, 0.1); const h = 1 / 120;
    while (this.acc >= h) { this.step(h); this.acc -= h; }
    this.ftl(); this.pose(); this.guard();
  }
}
