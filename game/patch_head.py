s = open('src/anim.js', encoding='utf8').read()
s = s.replace("  mixer = new THREE.AnimationMixer(man);\n", """  mixer = new THREE.AnimationMixer(man);
  man.updateMatrixWorld(true);
  for (const n of ['mixamorigNeck', 'mixamorigHead']) HEADREST[n] = bones[n].getWorldQuaternion(new THREE.Quaternion());   // bind pose = looking straight ahead
""", 1)
s = s.replace("let man, mixer, clips = {}, bones = {};", """let man, mixer, clips = {}, bones = {};
// ---- head looks where the player looks (not down the gun): override neck/head world rotation after the mixer
const HEADREST = {}, _q = new THREE.Quaternion(), _qp = new THREE.Quaternion(), _qm = new THREE.Quaternion(), _ax = new THREE.Vector3();
function lookForward(pitch, amt = 1) {
  man.updateMatrixWorld(true); man.getWorldQuaternion(_qm);
  _ax.set(Math.cos(man.rotation.y), 0, -Math.sin(man.rotation.y));          // fw x up: pitch axis
  for (const [n, w] of [['mixamorigNeck', 0.45], ['mixamorigHead', 1]]) {
    const b = bones[n]; if (!b) continue;
    _qp.setFromAxisAngle(_ax, pitch * w); _q.copy(_qp).multiply(_qm).multiply(HEADREST[n]);   // desired world rotation
    const cur = b.getWorldQuaternion(new THREE.Quaternion()).slerp(_q, amt * w);
    b.quaternion.copy(b.parent.getWorldQuaternion(new THREE.Quaternion()).invert().multiply(cur)); b.updateMatrixWorld(true);
  }
}""", 1)
s = s.replace("  mixer.update(dt);\n  // fx", "  mixer.update(dt);\n  lookForward(S.pitch);\n  // fx", 1)
s = s.replace("  if (INS.playing) mixer.update(dt * INS.speed);", "  if (INS.playing) mixer.update(dt * INS.speed);\n  if (!/death|jump|hit|boxing/.test(INS.clipName)) lookForward(0);", 1)
for k in ('HEADREST[n] = bones', 'lookForward(S.pitch)', 'lookForward(0)'): assert k in s, k
open('src/anim.js', 'w', encoding='utf8').write(s); print('ok')
