s = open('src/anim.js', encoding='utf8').read()
# 1. full-body one-shots (Mixamo jump / hit / death) + crouch state
s = s.replace("let fireAdd = null;", r"""// ---- Mixamo full-body moves: fade the upper+lower layers out, play the whole clip, fade back
S.crouch = false; S.dead = false;
async function playFull(name, { fade = 0.15, hold = false } = {}) {
  if (S.busy || !clips[name]) return; S.busy = true; S.ads = false;
  const a = mixer.clipAction(clips[name]); a.reset(); a.setLoop(THREE.LoopOnce, 1); a.clampWhenFinished = true; a.setEffectiveWeight(1); a.fadeIn(fade); a.play();
  if (S.upperAct) S.upperAct.fadeOut(fade); if (S.lowerAct) S.lowerAct.fadeOut(fade);
  aimOff.forEach((x) => x.setEffectiveWeight(0));
  await finished(a);
  if (hold) { S.fullAct = a; return; }            // death: stay down until the player gets up
  endFull(a, 0.2);
}
function endFull(a, fade) {
  a.fadeOut(fade); S.fullAct = null; S.busy = false;
  const lo = S.lowerName; S.lowerName = ''; setLower(lo || 'idle_legs', fade); if (S.lowerAct) S.lowerAct.fadeIn(fade);
  S.upperAct = null; toBase(fade);
}
function die() { if (S.dead) { S.dead = false; S.busy = false; if (S.fullAct) endFull(S.fullAct, 0.4); return; } S.dead = true; sfx('drop'); playFull('mx_rifle_death', { fade: 0.1, hold: true }); }
let fireAdd = null;""")
# 2. controls
s = s.replace("  if (e.code === 'KeyR') reload();", """  if (e.code === 'KeyR') { if (S.dead) die(); else reload(); }
  if (e.code === 'KeyC' && !S.dead) S.crouch = !S.crouch;
  if (e.code === 'Space' && !INS.on && !S.dead) { e.preventDefault(); sfx('cloth'); playFull('mx_rifle_jump', { fade: 0.1 }); }
  if (e.code === 'KeyH' && !S.dead) { sfx('drop'); playFull('mx_hit_react', { fade: 0.06 }); }
  if (e.code === 'KeyK') die();""")
# 3. locomotion: Mixamo run for sprint, crouch walk, pistol walk
s = s.replace("""  const sprint = keys.ShiftLeft && f > 0 && !S.ads;""", """  if (S.dead || S.fullAct) { mixer.update(dt); renderer.render(scene, camera); return; }
  const sprint = keys.ShiftLeft && f > 0 && !S.ads && !S.crouch;""")
s = s.replace("""  if (sprint) { leg = 'sprint'; speed = 3.4; } else if (f > 0) { leg = 'walk_fwd'; speed = 1.13; } else if (f < 0) { leg = 'walk_back'; speed = 0.9; }
  else if (r > 0) { leg = 'walk_right'; speed = 0.8; } else if (r < 0) { leg = 'walk_left'; speed = 0.8; }""", """  const PIST = S.gun === 'pistol' || S.gun === 'revolver';
  if (S.crouch) { leg = 'mx_crouch_walk'; speed = f || r ? 0.75 : 0; }
  else if (sprint) { leg = 'mx_rifle_run'; speed = 3.4; } else if (f > 0) { leg = PIST ? 'mx_pistol_walk' : 'walk_fwd'; speed = PIST ? 1.2 : 1.13; } else if (f < 0) { leg = 'walk_back'; speed = 0.9; }
  else if (r > 0) { leg = 'walk_right'; speed = 0.8; } else if (r < 0) { leg = 'walk_left'; speed = 0.8; }""")
s = s.replace("""  setLower(leg, leg === 'sprint' || S.lowerName === 'sprint' ? 0.12 : 0.15);""", """  setLower(leg, leg === 'mx_rifle_run' || S.lowerName === 'mx_rifle_run' ? 0.12 : 0.15);
  if (S.lowerAct) S.lowerAct.timeScale = S.crouch && !speed ? 0 : 1;          // crouched + still: hold the crouch pose""")
# long guns sprint with the Mixamo rifle-run arms (gun rides the right hand); pistols keep their own sprint
s = s.replace("const baseName = () => S.gun + (S.sprint ? '_sprint'", "const baseName = () => (S.sprint && !['pistol', 'revolver'].includes(S.gun) ? 'mx_rifle_run' : S.gun) + (S.sprint && !['pistol', 'revolver'].includes(S.gun) ? '' : S.sprint ? '_sprint'")
s = s.replace("· Shift sprint ·", "· Shift sprint · C crouch · Space jump · H hit · K die/get up ·")
for k in ('async function playFull', "KeyK') die()", "mx_crouch_walk'", "'mx_rifle_run' : S.gun", 'C crouch'):
    assert k in s, k
open('src/anim.js', 'w', encoding='utf8').write(s)
print('ok')
