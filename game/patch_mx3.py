s = open('src/anim.js', encoding='utf8').read()
def R(a, b):
    global s
    assert a in s, a[:60]; s = s.replace(a, b, 1)
# kind of gun -> Mixamo set
R("const baseName = () => (S.sprint && !['pistol', 'revolver'].includes(S.gun) ? 'mx_rifle_run' : S.gun) + (S.sprint && !['pistol', 'revolver'].includes(S.gun) ? '' : S.sprint ? '_sprint' : (S.ads || performance.now() / 1000 - S.lastShot < 1.6 ? '_aim' : '_idle'));",
"""const K = (g) => (g === 'pistol' || g === 'revolver' ? 'pistol' : 'rifle');        // every gun plays the Mixamo rifle or pistol set
const aiming = () => S.ads || performance.now() / 1000 - S.lastShot < 1.6;
const baseName = () => { const k = K(S.gun);
  if (S.crouch && k === 'rifle') return S.lowerName.startsWith('mx_crouch') ? S.lowerName : 'mx_crouch_idle';   // whole body crouches
  if (S.sprint) return 'mx_' + k + '_run';
  return 'mx_' + k + (aiming() ? '_aim' : '_idle'); };""")
R("  if (S.ads) { const a = playUpper(S.gun + '_ads_in', fade, true, true); a.time = a.getClip().duration; return; }\n  playUpper(baseName(), fade);",
  "  const n = baseName(), a = playUpper(n, fade);\n  if (n === S.lowerName && S.lowerAct) a.time = S.lowerAct.time;            // crouch: upper and legs in step")
# equip / unequip
R("const u = playUpper(S.gun + '_unequip', 0.1, true, true);",
  "const u = K(S.gun) === 'rifle' ? playUpper('mx_rifle_unequip', 0.1, true, true) : playUpper('mx_pistol_equip', 0.1, true, true); if (K(S.gun) === 'pistol') { u.time = u.getClip().duration; u.timeScale = -1.6; } else u.timeScale = 1.6;")
R("const e = playUpper(name + '_equip', S.upperAct ? 0.05 : 0, true, true);", "const e = playUpper('mx_' + K(name) + '_equip', S.upperAct ? 0.05 : 0, true, true); e.timeScale = 1.4;")
# reload: one Mixamo reload per set
i0 = s.index("  if (cfg.reload === 'shells') {"); i1 = s.index("  S.busy = false; toBase(0.1); hud();\n}", i0)
s = s[:i0] + """  const empty = S.ammo[g] === 0, a = playUpper('mx_' + K(g) + '_reload', 0.12, true, true); a.timeScale = 1.15;
  setTimeout(() => sfx(empty ? 'drop' : 'click'), 700); setTimeout(() => sfx('click'), 1500); setTimeout(() => sfx('rack'), 2200);
  await finished(a); S.ammo[g] = cfg.mag + (empty || cfg.reload === 'shells' || cfg.reload === 'revolver_reload' ? 0 : 1);
""" + s[i1:]
# fire
R("const c = upper('rifle_fire').clone(); c.name = 'rifle_fire_add'; THREE.AnimationUtils.makeClipAdditive(c, 0, upper('rifle_aim'), FPS);",
  "const c = upper('mx_rifle_fire').clone(); c.name = 'rifle_fire_add'; THREE.AnimationUtils.makeClipAdditive(c, 0, upper('mx_rifle_fire'), FPS);")
R("if (!S.ads && !/_aim$/.test(S.upperAct.getClip().name.replace('_up', ''))) playUpper('rifle_aim', 0.08);", "S.lastShot = now; if (!S.crouch && S.upperAct.getClip().name !== baseName() + '_up') toBase(0.08);")
R("const a = playUpper(g + '_fire', 0.02, true, true);", "const a = playUpper(K(g) === 'rifle' ? 'mx_rifle_fire' : 'mx_pistol_shot', 0.05, true, true); if (g === 'sniper' || g === 'charge' || g === 'shotgun') a.timeScale = 0.6;")
# ADS: just the Mixamo aim pose (camera zoom does the rest)
R("  playUpper(S.gun + (on ? '_ads_in' : '_ads_out'), 0.06, true, true);\n  if (!on) { const a = S.upperAct; await finished(a); if (!S.busy && !S.ads && S.upperAct === a) toBase(0.1); }", "  toBase(0.12);")
# legs
R("setLower(lo || 'idle_legs', fade)", "setLower(lo || 'mx_rifle_idle', fade)")
R("  let leg = 'idle_legs', speed = 0;", "  const k = K(S.gun); let leg = 'mx_' + k + (aiming() ? '_aim' : '_idle'), speed = 0;")
R("""  if (S.crouch) { leg = 'mx_crouch_walk'; speed = f || r ? 0.75 : 0; }
  else if (sprint) { leg = 'mx_rifle_run'; speed = 3.4; } else if (f > 0) { leg = PIST ? 'mx_pistol_walk' : 'walk_fwd'; speed = PIST ? 1.2 : 1.13; } else if (f < 0) { leg = 'walk_back'; speed = 0.9; }
  else if (r > 0) { leg = 'walk_right'; speed = 0.8; } else if (r < 0) { leg = 'walk_left'; speed = 0.8; }""",
"""  if (S.crouch) { const c = f > 0 ? 'fwd' : f < 0 ? 'back' : r > 0 ? 'right' : r < 0 ? 'left' : 'idle'; leg = 'mx_crouch_' + c; speed = c === 'idle' ? 0 : 0.8; }
  else if (sprint) { leg = 'mx_' + k + '_run'; speed = 3.4; }
  else if (f > 0) { leg = PIST ? 'mx_pistol_walk' : 'mx_walk_fwd'; speed = 1.2; } else if (f < 0) { leg = PIST ? 'mx_pistol_back' : 'mx_walk_back'; speed = 1.0; }
  else if (r > 0) { leg = PIST ? 'mx_pistol_right' : 'mx_walk_right'; speed = 1.0; } else if (r < 0) { leg = PIST ? 'mx_pistol_left' : 'mx_walk_left'; speed = 1.0; }""")
R("  if (S.lowerAct) S.lowerAct.timeScale = S.crouch && !speed ? 0 : 1;          // crouched + still: hold the crouch pose\n", "")
R("  if (S.gun && !S.busy && !S.ads && S.upperAct && S.upperAct.getClip().name === S.gun + '_aim_up' && performance.now() / 1000 - S.lastShot > 1.6) toBase(0.3);",
  "  if (S.gun && !S.busy && !fireAdd?.isRunning() && S.upperAct && S.upperAct.getClip().name !== baseName() + '_up') toBase(0.2);   // idle <-> aim <-> run <-> crouch")
# one-shot pistol fire cut from the Mixamo 'Shooting Gun' clip
R("  for (const c of g.animations) clips[c.name] = c;", "  for (const c of g.animations) clips[c.name] = c;\n  clips.mx_pistol_shot = THREE.AnimationUtils.subclip(clips.mx_pistol_fire, 'mx_pistol_shot', PSHOT[0], PSHOT[1], FPS);")
R("let man, mixer, clips = {}, bones = {};", "let man, mixer, clips = {}, bones = {};\nconst PSHOT = [60, 100];      // frames of one shot inside Mixamo 'Shooting Gun'")
# inspector: Mixamo clips only, right gun in hand
R("const names = Object.keys(clips).sort();", "const names = Object.keys(clips).filter((n) => /^mx_|^mixamo/.test(n)).sort();")
R("S.gun ? S.gun + '_aim' : names[0]", "S.gun ? 'mx_' + K(S.gun) + '_aim' : names[0]")
R("const g = ORDER.find((x) => name.startsWith(x)) || (name === 'mixamo_boxing' ? null : 'rifle');", "const g = name === 'mixamo_boxing' ? null : /pistol/.test(name) ? 'pistol' : 'rifle';")
R("setLower('idle_legs', 0); equip(", "setLower('mx_rifle_idle', 0); equip(")
open('src/anim.js', 'w', encoding='utf8').write(s); print('ok')
