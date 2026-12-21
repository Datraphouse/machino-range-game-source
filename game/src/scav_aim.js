// Crimson Scavenger upper-body rig at runtime:
//  - the minigun rides the chest (Spine2) instead of the right hand, so the spine can aim it;
//  - aim offset: yaw/pitch spread over Spine/Spine1/Spine2 so the gun axis points at the aim point (limits + weight);
//  - two-hand grip: fingers curled round a bar of the gun's radius (circumcentre of the curled finger = bar centre, measured),
//    hand rotated so that bar lies on the gun handle, 2-bone analytic IK (pole = animated elbow).
// Gun-local handles measured from ortho renders of GUN_root (muzzle +Z, up +Y): rear hex handgrip under the console,
// hoop crossbar over the barrels.
import * as THREE from 'three';

const _q = new THREE.Quaternion(), _q2 = new THREE.Quaternion(), _v = new THREE.Vector3(), _w = new THREE.Vector3(), _m = new THREE.Matrix4();
const UP = new THREE.Vector3(0, 1, 0);
export const HANDLES = {
  // angled rear grip of the console hook (the grip hold.py solved for, measured on the ortho side view)
  right: { c: new THREE.Vector3(0, -0.425, -1.075), a: new THREE.Vector3(0, -0.51, -0.86).normalize(), r: 0.03, hl: 0.05 },
  // hoop side post at barrel height (+X side)
  left: { c: new THREE.Vector3(0.2, 0.0, 0.03), a: new THREE.Vector3(0, 1, 0), r: 0.02, hl: 0.18 },   // post runs y -0.2..0.4; the hand may slide along it
};

function setWorldQuat(bone, qw) {   // bone.quaternion so that its world rotation becomes qw
  bone.parent.getWorldQuaternion(_q2); bone.quaternion.copy(_q2.invert().multiply(qw)); bone.updateMatrixWorld(true);
}
function rotateWorld(bone, qDelta) {   // pre-multiply a world-space rotation
  bone.getWorldQuaternion(_q); setWorldQuat(bone, _q.premultiply(qDelta));
}

export class UpperRig {
  constructor(model, { gunRoot, refPose }) {
    this.model = model; const B = (n) => model.getObjectByName('mixamorig' + n);
    this.hips = B('Hips'); this.spine = [B('Spine'), B('Spine1'), B('Spine2')]; this.chest = this.spine[2];
    this.gun = gunRoot; this.aimW = 0; this.enabled = true; this.gripOn = true;
    this.limits = { yaw: THREE.MathUtils.degToRad(92), up: THREE.MathUtils.degToRad(45), down: THREE.MathUtils.degToRad(40) };
    // 1) gun onto the chest, keeping its world pose in the reference (brace) pose
    refPose(); model.updateMatrixWorld(true);
    const off = this.chest.matrixWorld.clone().invert().multiply(this.gun.matrixWorld);
    this.gunHolder = new THREE.Object3D(); this.gunHolder.name = 'GUN_holder'; this.chest.add(this.gunHolder);
    this.gunHolder.add(this.gun); off.decompose(this.gun.position, this.gun.quaternion, this.gun.scale);
    this.gunRest = { p: this.gun.position.clone(), q: this.gun.quaternion.clone() };
    // 2) hands
    this.hands = {};
    for (const side of ['Right', 'Left']) {
      const k = side.toLowerCase(), h = { side, arm: B(side + 'Arm'), fore: B(side + 'ForeArm'), hand: B(side + 'Hand'), fingers: {}, H: HANDLES[k] };
      for (const f of ['Index', 'Middle', 'Ring', 'Pinky', 'Thumb']) h.fingers[f] = [1, 2, 3, 4].map((i) => B(`${side}Hand${f}${i}`)).filter(Boolean);
      h.lenA = h.arm.getWorldPosition(_v).distanceTo(h.fore.getWorldPosition(_w)); h.lenB = h.fore.getWorldPosition(_v).distanceTo(h.hand.getWorldPosition(_w));
      this.hands[k] = h; this.calibrate(h);
    }
  }
  // best reachable wrist for a hand on its handle (min over the twist round the bar), as a fraction of arm length
  reachOf(h) {
    const g = this.gun; g.updateMatrixWorld(true);
    const C = h.H.c.clone().applyMatrix4(g.matrixWorld), A = h.H.a.clone().transformDirection(g.matrixWorld);
    const hq = h.hand.getWorldQuaternion(new THREE.Quaternion()), barW = h.barA.clone().applyQuaternion(hq); if (barW.dot(A) < 0) A.negate();
    const q0 = new THREE.Quaternion().setFromUnitVectors(barW, A).multiply(hq), sh = h.arm.getWorldPosition(new THREE.Vector3());
    let best = 9; const hl = h.H.hl || 0, An = A.clone().normalize();
    for (const u of [-1, -0.5, 0, 0.5, 1]) { const Cu = C.clone().addScaledVector(An, u * hl);
      for (let k = 0; k < 24; k++) { const qt = new THREE.Quaternion().setFromAxisAngle(A, (k / 24) * Math.PI * 2).multiply(q0);
        best = Math.min(best, Cu.clone().sub(h.barC.clone().applyQuaternion(qt)).distanceTo(sh) / (h.lenA + h.lenB)); } }
    return best;
  }
  // move the gun (in chest space) the least distance that puts both grips within reach (armour moves, the body does not)
  // torso occupancy in chest space (ref pose): per-5cm-slice AABBs of body vertices bound to the spine/hips/neck
  buildTorso(bodyMeshes) {
    const inv = this.chest.matrixWorld.clone().invert(), P = new THREE.Vector3(), sl = new Map();
    const re = /mixamorig(Hips|Spine|Spine1|Spine2|Neck)$/;
    for (const m of bodyMeshes) {
      const si = m.geometry.attributes.skinIndex, sw = m.geometry.attributes.skinWeight;
      for (let i = 0; i < si.count; i += 3) {
        let bi = 0; for (let k = 1; k < 4; k++) if (sw.getComponent(i, k) > sw.getComponent(i, bi)) bi = k;
        if (!re.test(m.skeleton.bones[si.getComponent(i, bi)].name)) continue;
        m.getVertexPosition(i, P); P.applyMatrix4(m.matrixWorld).applyMatrix4(inv);
        const k = Math.round(P.y / 0.05); let b = sl.get(k); if (!b) sl.set(k, (b = new THREE.Box3()));
        b.expandByPoint(P);
      }
    }
    this.torso = sl;
    // gun samples (gun local)
    this.gunPts = []; const gi = this.gun.matrixWorld.clone().invert();
    this.gun.traverse((o) => { if (!o.isMesh) return; const pos = o.geometry.attributes.position, M = o.matrixWorld.clone().premultiply(gi);
      for (let i = 0; i < pos.count; i += Math.max(1, Math.floor(pos.count / 150))) this.gunPts.push(new THREE.Vector3().fromBufferAttribute(pos, i).applyMatrix4(M)); });
  }
  torsoHits() {   // gun samples inside the torso slices (chest space)
    if (!this.torso) return 0; const M = this.gun.matrix, Q = new THREE.Vector3(); let n = 0;   // gun.matrix = chest-holder space (holder is identity)
    this.gun.updateMatrix();
    for (const p of this.gunPts) { Q.copy(p).applyMatrix4(M); const b = this.torso.get(Math.round(Q.y / 0.05)); if (b && b.containsPoint(Q)) n++; }
    return n;
  }
  fitGun(maxR = 0.95, drop = 0.35) {
    const p0 = this.gunRest.p.clone(), h0 = this.torsoHits();
    // user: carry it low, at the hip -> goal = 'drop' metres world-down, expressed in chest space
    const goal = new THREE.Vector3(0, -drop, 0).applyQuaternion(this.chest.getWorldQuaternion(new THREE.Quaternion()).invert());
    const evalAt = (d) => { this.gun.position.copy(p0).add(d); this.gun.updateMatrixWorld(true);
      const r = Math.max(this.reachOf(this.hands.right), this.reachOf(this.hands.left)), hits = this.torsoHits();
      return { cost: d.distanceTo(goal) + Math.max(0, r - maxR) * 10 + Math.max(0, hits - h0) * 0.05, d: d.clone(), r, hits, h0 }; };
    let best = null;
    for (let x = -0.3; x <= 0.301; x += 0.1) for (let y = -0.3; y <= 0.301; y += 0.1) for (let z = -0.3; z <= 0.301; z += 0.1) {
      const e = evalAt(goal.clone().add(new THREE.Vector3(x, y, z))); if (!best || e.cost < best.cost) best = e; }
    const c = best.d.clone();
    for (let x = -0.05; x <= 0.051; x += 0.025) for (let y = -0.05; y <= 0.051; y += 0.025) for (let z = -0.05; z <= 0.051; z += 0.025) {
      const e = evalAt(c.clone().add(new THREE.Vector3(x, y, z))); if (e.cost < best.cost) best = e; }
    best.goal = goal;
    this.gun.position.copy(p0).add(best.d); this.gunRest.p.copy(this.gun.position); this.gun.updateMatrixWorld(true); this.fit = best; return best;
  }
  // finger curl about the knuckle-line axis, angle from the loop radius; bar centre = circumcentre of the middle finger joints
  calibrate(h) {
    const hand = h.hand, P = (b) => b.getWorldPosition(new THREE.Vector3()).applyMatrix4(_m.copy(hand.matrixWorld).invert());
    const F = h.fingers;
    // reset finger local rotations captured from the reference pose, then curl
    h.fRest = {}; for (const [f, bs] of Object.entries(F)) h.fRest[f] = bs.map((b) => b.quaternion.clone());
    for (const [f, bs] of Object.entries(F)) if (f !== 'Thumb') bs.forEach((b, i) => { if (i < 3) b.quaternion.identity(); });
    hand.updateMatrixWorld(true);
    const axisL = P(F.Index[0]).sub(P(F.Pinky[0])).normalize();   // knuckle line in hand space
    const palm = P(F.Middle[0]).multiplyScalar(0.5);                 // palm centre (hand space)
    const L = (P(F.Middle[1]).distanceTo(P(F.Middle[0])) + P(F.Middle[2]).distanceTo(P(F.Middle[1]))) / 2;
    const R = h.H.r + 0.034;                                         // bar radius + half a gauntlet finger
    const th = 2 * Math.atan(L / (2 * R));
    // sign: the curl that brings the middle fingertip closer to the palm
    const tipAfter = (s) => { this.curl(h, axisL, s * th); hand.updateMatrixWorld(true); const d = P(F.Middle[3] || F.Middle[2]).distanceTo(palm); this.curl(h, axisL, 0); return d; };
    h.sign = tipAfter(1) < tipAfter(-1) ? 1 : -1; h.th = th; h.axisL = axisL;
    this.curl(h, axisL, h.sign * th); hand.updateMatrixWorld(true);
    const a = P(F.Middle[0]), b = P(F.Middle[1]), c = P(F.Middle[2]);
    h.barC = circumcentre(a, b, c); h.barA = axisL.clone();
    h.fCurl = {}; for (const [f, bs] of Object.entries(F)) h.fCurl[f] = bs.map((bb) => bb.quaternion.clone());
  }
  curl(h, axisL, ang) {
    for (const [f, bs] of Object.entries(h.fingers)) {
      if (f === 'Thumb') {   // thumb closes over the bar from the other side
        bs.forEach((b, i) => { if (i === 0 || i > 2) return; const ax = _v.copy(axisL).transformDirection(_m.copy(h.hand.matrixWorld)).transformDirection(_m.copy(b.parent.matrixWorld).invert());
          b.quaternion.copy(h.fRest ? h.fRest.Thumb[i] : b.quaternion).multiply(_q.setFromAxisAngle(ax.normalize(), ang * 0.45)); });
        continue;
      }
      for (let i = 0; i < Math.min(3, bs.length); i++) {
        const b = bs[i]; b.parent.updateMatrixWorld(true);
        const ax = _v.copy(axisL).transformDirection(h.hand.matrixWorld).transformDirection(_m.copy(b.parent.matrixWorld).invert()).normalize();
        b.quaternion.setFromAxisAngle(ax, ang * (i === 0 ? 0.9 : 1)); b.updateMatrixWorld(true);
      }
    }
  }
  // world aim point -> spine yaw/pitch (relative to the hips' facing), limited, weighted
  aim(target, w) {
    if (w <= 0.001) return;
    const g = this.gun;
    for (let it = 0; it < 3; it++) {
      this.model.updateMatrixWorld(true);
      const o = g.getWorldPosition(new THREE.Vector3()), fwd = new THREE.Vector3(0, 0, 1).transformDirection(g.matrixWorld);
      const want = target.clone().sub(o).normalize();
      // yaw about world up, pitch about the gun's horizontal right axis
      const yawNow = Math.atan2(fwd.x, fwd.z), yawWant = Math.atan2(want.x, want.z);
      let dy = wrap(yawWant - yawNow);
      const pitchNow = Math.asin(THREE.MathUtils.clamp(fwd.y, -1, 1)), pitchWant = Math.asin(THREE.MathUtils.clamp(want.y, -1, 1));
      // limits relative to the hips facing
      const hipF = new THREE.Vector3(0, 0, 1).applyQuaternion(this.model.getWorldQuaternion(_q)), hipYaw = Math.atan2(hipF.x, hipF.z);
      const yawRel = THREE.MathUtils.clamp(wrap(yawWant - hipYaw), -this.limits.yaw, this.limits.yaw);
      if (it === 0) this._yawBase = wrap(yawNow - hipYaw);   // the clip's own gun yaw
      dy = wrap(hipYaw + yawRel + 0 - yawNow);
      const dp = THREE.MathUtils.clamp(pitchWant, -this.limits.down, this.limits.up) - pitchNow;
      const right = new THREE.Vector3().crossVectors(UP, fwd).normalize();
      const qy = new THREE.Quaternion().setFromAxisAngle(UP, (dy * w) / 3), qp = new THREE.Quaternion().setFromAxisAngle(right, (-dp * w) / 3);
      const qd = qy.multiply(qp);
      for (const b of this.spine) rotateWorld(b, qd);
    }
  }
  // place the hand so its curled bar matches the handle, 2-bone IK from the shoulder
  grip(h, w = 1) {
    const g = this.gun; g.updateMatrixWorld(true);
    const C = h.H.c.clone().applyMatrix4(g.matrixWorld), A = h.H.a.clone().transformDirection(g.matrixWorld);
    const hq = h.hand.getWorldQuaternion(new THREE.Quaternion());
    let barW = h.barA.clone().applyQuaternion(hq); if (barW.dot(A) < 0) A.negate();
    const q0 = new THREE.Quaternion().setFromUnitVectors(barW, A).multiply(hq);   // minimal turn of the animated hand
    // twist round the bar: keep the wrist nearest the animated wrist and away from the gun body
    const wristNow = h.hand.getWorldPosition(new THREE.Vector3()), gunC = g.getWorldPosition(new THREE.Vector3());
    let best = null;
    const hl = h.H.hl || 0, An = A.clone().normalize();
    for (const u of [-1, -0.5, 0, 0.5, 1]) for (let k = 0; k < 24; k++) {
      const qt = new THREE.Quaternion().setFromAxisAngle(A, (k / 24) * Math.PI * 2).multiply(q0);
      const wrist = C.clone().addScaledVector(An, u * hl).sub(h.barC.clone().applyQuaternion(qt));
      const sh = h.arm.getWorldPosition(new THREE.Vector3()), reach = wrist.distanceTo(sh) / (h.lenA + h.lenB);
      const cost = wrist.distanceTo(wristNow) + (reach > 0.97 ? (reach - 0.97) * 20 : 0) + Math.abs(u) * 0.02;
      if (!best || cost < best.cost) best = { cost, qt, wrist, reach };
    }
    h.last = best;
    const qHand = hq.clone().slerp(best.qt, w), wrist = wristNow.clone().lerp(best.wrist, w);
    ik2(h.arm, h.fore, h.hand, wrist, h.fore.getWorldPosition(new THREE.Vector3()));
    setWorldQuat(h.hand, qHand);
    // fingers: curled pose
    for (const [f, bs] of Object.entries(h.fingers)) bs.forEach((b, i) => b.quaternion.slerp(h.fCurl[f][i], w));
    h.hand.updateMatrixWorld(true);
  }
  update(aimTarget, aimW, gripW = 1) {
    this.model.updateMatrixWorld(true);
    if (this.enabled) this.aim(aimTarget, aimW);
    if (this.gripOn && gripW > 0) { this.grip(this.hands.right, gripW); this.grip(this.hands.left, gripW); }
    this.model.updateMatrixWorld(true);
  }
  // QA: distance from each curled bar centre to its handle axis (cm)
  gripError() {
    const out = {};
    for (const [k, h] of Object.entries(this.hands)) {
      const C = h.H.c.clone().applyMatrix4(this.gun.matrixWorld), A = h.H.a.clone().transformDirection(this.gun.matrixWorld).normalize();
      const bc = h.barC.clone().applyMatrix4(h.hand.matrixWorld), d = bc.sub(C); d.addScaledVector(A, -d.dot(A));
      out[k] = +(d.length() * 100).toFixed(2);
    }
    return out;
  }
}
function wrap(a) { while (a > Math.PI) a -= 2 * Math.PI; while (a < -Math.PI) a += 2 * Math.PI; return a; }
function circumcentre(a, b, c) {
  const ac = c.clone().sub(a), ab = b.clone().sub(a), abXac = new THREE.Vector3().crossVectors(ab, ac);
  const t1 = new THREE.Vector3().crossVectors(abXac, ab).multiplyScalar(ac.lengthSq()), t2 = new THREE.Vector3().crossVectors(ac, abXac).multiplyScalar(ab.lengthSq());
  return a.clone().add(t1.add(t2).divideScalar(2 * abXac.lengthSq()));
}
// analytic 2-bone IK in world space: shoulder (a) -> elbow (b) -> wrist (c) reaches target t, bending toward pole
function ik2(a, b, c, t, pole) {
  a.updateMatrixWorld(true);
  const pa = a.getWorldPosition(new THREE.Vector3()), pb = b.getWorldPosition(new THREE.Vector3()), pc = c.getWorldPosition(new THREE.Vector3());
  const la = pa.distanceTo(pb), lb = pb.distanceTo(pc), dist = THREE.MathUtils.clamp(pa.distanceTo(t), Math.abs(la - lb) + 1e-4, la + lb - 1e-4);
  const dir = t.clone().sub(pa).normalize();
  const pl = pole.clone().sub(pa); pl.addScaledVector(dir, -pl.dot(dir)); if (pl.lengthSq() < 1e-8) pl.set(0, -1, 0); pl.normalize();
  const cosA = (la * la + dist * dist - lb * lb) / (2 * la * dist), sinA = Math.sqrt(Math.max(0, 1 - cosA * cosA));
  const elbow = pa.clone().addScaledVector(dir, la * cosA).addScaledVector(pl, la * sinA);
  // upper arm: rotate so (pb - pa) -> (elbow - pa)
  rotateWorld(a, new THREE.Quaternion().setFromUnitVectors(pb.clone().sub(pa).normalize(), elbow.clone().sub(pa).normalize()));
  const pb2 = b.getWorldPosition(new THREE.Vector3()), pc2 = c.getWorldPosition(new THREE.Vector3());
  rotateWorld(b, new THREE.Quaternion().setFromUnitVectors(pc2.sub(pb2).normalize(), t.clone().sub(pb2).normalize()));
}
