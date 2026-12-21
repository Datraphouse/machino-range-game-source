s = open('src/anim.js', encoding='utf8').read()
def R(a, b):
    global s
    assert a in s, a[:70]; s = s.replace(a, b, 1)
R("// ---- head looks where the player looks", r"""// ---- hand grips: each gun's correct two-hand grip, read from the original hand-made aim pose (hands placed on grip + handguard)
const GRIP = {};           // gun -> { root, L: Matrix4 (left hand in gun-root space), R: Matrix4 (right hand), fingers: {bone: quat} }
const FING = /^mixamorig(Left|Right)Hand(Thumb|Index|Middle|Ring|Pinky)[123]$/;
const _m1 = new THREE.Matrix4(), _m2 = new THREE.Matrix4(), _va = new THREE.Vector3(), _vb = new THREE.Vector3(), _vc = new THREE.Vector3(), _vt = new THREE.Vector3(), _qa = new THREE.Quaternion(), _qb = new THREE.Quaternion();
function captureGrips() {
  for (const g of ORDER) {
    const src = clips[g + '_aim']; if (!src) continue;
    mixer.stopAllAction(); const a = mixer.clipAction(src); a.reset().play(); mixer.update(0); man.updateMatrixWorld(true);
    const root = man.getObjectByName(g + '_root'), inv = root.matrixWorld.clone().invert(), fingers = {};
    for (const n in bones) if (FING.test(n)) fingers[n] = bones[n].quaternion.clone();
    GRIP[g] = { root, L: inv.clone().multiply(bones.mixamorigLeftHand.matrixWorld), R: inv.clone().multiply(bones.mixamorigRightHand.matrixWorld), fingers };
    GRIP[g].rootLocal = bones.mixamorigRightHand.matrixWorld.clone().invert().multiply(root.matrixWorld);   // gun pose relative to the right hand in that grip
    a.stop(); mixer.uncacheAction(src);
  }
  mixer.stopAllAction();
}
// world-space rotate a bone by quaternion dq (about its own head)
function rotWorld(b, dq) { b.getWorldQuaternion(_qa); _qa.premultiply(dq); b.parent.getWorldQuaternion(_qb).invert(); b.quaternion.copy(_qb.multiply(_qa)); b.updateMatrixWorld(true); }
// analytic two-bone IK: put the hand (c) on target t, keeping the animated elbow bend plane
function twoBoneIK(up, lo, hand, t, w) {
  up.getWorldPosition(_va); lo.getWorldPosition(_vb); hand.getWorldPosition(_vc);
  const lab = _vb.distanceTo(_va), lbc = _vc.distanceTo(_vb), lat = THREE.MathUtils.clamp(_vt.copy(t).sub(_va).length(), 0.01, (lab + lbc) * 0.999);
  const axis = new THREE.Vector3().subVectors(_vb, _va).cross(new THREE.Vector3().subVectors(_vc, _vb));
  if (axis.lengthSq() < 1e-8) axis.set(0, 0, 1); axis.normalize();
  const cur = new THREE.Vector3().subVectors(_vc, _va).angleTo(new THREE.Vector3().subVectors(_vb, _va)) || 0;
  const curB = new THREE.Vector3().subVectors(_va, _vb).angleTo(new THREE.Vector3().subVectors(_vc, _vb));
  const wantA = Math.acos(THREE.MathUtils.clamp((lab * lab + lat * lat - lbc * lbc) / (2 * lab * lat), -1, 1));
  const wantB = Math.acos(THREE.MathUtils.clamp((lab * lab + lbc * lbc - lat * lat) / (2 * lab * lbc), -1, 1));
  rotWorld(lo, new THREE.Quaternion().setFromAxisAngle(axis, (curB - wantB) * w));
  rotWorld(up, new THREE.Quaternion().setFromAxisAngle(axis, (cur - wantA) * -w * 0 ));
  hand.getWorldPosition(_vc);
  const d = new THREE.Quaternion().setFromUnitVectors(_vc.sub(_va).normalize(), _vt.copy(t).sub(_va).normalize());
  rotWorld(up, new THREE.Quaternion().slerp(d, w));
}
let gripW = 0;
const NOGRIP = /reload|equip|death|hit_react|boxing|pistol_fire/;
function applyGrips(dt, clipName) {
  const G = GRIP[S.gun]; if (!G) return;
  const want = clipName && !NOGRIP.test(clipName) && !(S.crouch && K(S.gun) === 'pistol' && false) ? 1 : 0;
  gripW = dt == null ? want : THREE.MathUtils.damp(gripW, want, 12, dt);
  if (gripW < 0.01) return;
  // right hand: seat the gun exactly as the original grip had it
  const rh = bones.mixamorigRightHand; rh.updateMatrixWorld(true);
  _m1.copy(rh.matrixWorld).multiply(G.rootLocal);
  const r = G.root; _m2.copy(r.parent.matrixWorld).invert().multiply(_m1);
  const p = new THREE.Vector3(), q = new THREE.Quaternion(), sc = new THREE.Vector3(); _m2.decompose(p, q, sc);
  r.position.lerp(p, gripW); r.quaternion.slerp(q, gripW); r.updateMatrixWorld(true);
  // left hand: IK onto the handguard / support grip, hand rotation from the grip
  _m1.copy(r.matrixWorld).multiply(G.L); _m1.decompose(p, q, sc);
  twoBoneIK(bones.mixamorigLeftArm, bones.mixamorigLeftForeArm, bones.mixamorigLeftHand, p, gripW);
  const lh = bones.mixamorigLeftHand; lh.getWorldQuaternion(_qa).slerp(q, gripW); lh.parent.getWorldQuaternion(_qb).invert(); lh.quaternion.copy(_qb.multiply(_qa)); lh.updateMatrixWorld(true);
  for (const n in G.fingers) bones[n].quaternion.slerp(G.fingers[n], gripW);
  man.updateMatrixWorld(true);
}
// ---- head looks where the player looks""")
R("  buildLayers();\n}", "  captureGrips();\n  buildLayers();\n}")
R("  mixer.update(dt);\n  lookForward(S.pitch);", "  mixer.update(dt);\n  applyGrips(dt, S.upperAct && S.upperAct.getClip().name);\n  lookForward(S.pitch);")
R("  if (!/death|jump|hit|boxing/.test(INS.clipName)) lookForward(0);", "  if (!/death|jump|hit|boxing/.test(INS.clipName)) { applyGrips(null, INS.clipName); lookForward(0); }")
open('src/anim.js', 'w', encoding='utf8').write(s); print('ok')
