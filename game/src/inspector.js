// ---------------------------------------------------------------- Animation Inspector (press I, or open with ?inspect)
// Plays any clip on the full body: frame-accurate scrubbing, slow motion, fixed camera views + drag orbit, bone overlay, x-ray.
const INS = { on: false, act: null, playing: true, speed: 1, yaw: 0.6, pit: 0.15, dist: 3.0, focus: 1.1, skel: null, clipName: null };
const VIEWS = { front: [0, 0.05, 3.0, 1.1], back: [Math.PI, 0.05, 3.0, 1.1], left: [Math.PI / 2, 0.05, 3.0, 1.1], right: [-Math.PI / 2, 0.05, 3.0, 1.1],
  '3/4': [0.6, 0.15, 3.0, 1.1], top: [0.3, 1.25, 3.2, 1.0], hands: [0.45, 0.2, 1.15, 1.38], gun: [-0.9, 0.1, 1.2, 1.38], feet: [0.5, 0.2, 1.6, 0.3] };
const insEl = document.createElement('div'); insEl.id = 'ins'; document.body.appendChild(insEl);
function insBuild() {
  const names = Object.keys(clips).sort();
  insEl.innerHTML = `<b>ANIMATION INSPECTOR</b> <span class=k>(I to exit)</span>
  <div><select id=iclip>${names.map((n) => `<option>${n}</option>`).join('')}</select></div>
  <div><button id=iplay>❚❚</button><button id=iprev>◀ frame</button><button id=inext>frame ▶</button>
  <select id=ispeed><option value=1>1×</option><option value=0.5>0.5×</option><option value=0.25>0.25×</option><option value=0.1>0.1×</option></select></div>
  <input id=iscrub type=range min=0 max=1000 value=0><div id=itime class=k></div>
  <div>${Object.keys(VIEWS).map((v) => `<button data-v="${v}">${v}</button>`).join('')}</div>
  <label><input type=checkbox id=iskel> bones</label> <label><input type=checkbox id=ixray> x-ray</label> <span class=k>drag = orbit · wheel = zoom · ←/→ = frame · space = play</span>`;
  const $ = (id) => insEl.querySelector('#' + id);
  $('iclip').value = INS.clipName || (S.gun ? S.gun + '_aim' : names[0]);
  $('iclip').onchange = (e) => insClip(e.target.value);
  $('iplay').onclick = () => { INS.playing = !INS.playing; $('iplay').textContent = INS.playing ? '❚❚' : '▶'; };
  $('iprev').onclick = () => insStep(-1); $('inext').onclick = () => insStep(1);
  $('ispeed').onchange = (e) => { INS.speed = +e.target.value; };
  $('iscrub').oninput = (e) => { INS.playing = false; $('iplay').textContent = '▶'; INS.act.time = e.target.value / 1000 * INS.act.getClip().duration; mixer.update(0); };
  insEl.querySelectorAll('[data-v]').forEach((b) => (b.onclick = () => insView(b.dataset.v)));
  $('iskel').onchange = (e) => { INS.skel.visible = e.target.checked; };
  $('ixray').onchange = (e) => man.traverse((o) => { if (o.isMesh && o.material) { o.material.transparent = e.target.checked; o.material.opacity = e.target.checked ? 0.35 : 1; o.material.depthWrite = !e.target.checked; } });
  insClip($('iclip').value);
}
function insView(v) { [INS.yaw, INS.pit, INS.dist, INS.focus] = VIEWS[v]; }
function insClip(name) {
  INS.clipName = name; mixer.stopAllAction();
  const g = ORDER.find((x) => name.startsWith(x)) || (name === 'mixamo_boxing' ? null : 'rifle');
  for (const n of ORDER) setGunVisible(n, n === g);
  INS.act = mixer.clipAction(clips[name]); INS.act.reset().setLoop(THREE.LoopRepeat, Infinity).setEffectiveWeight(1).play();
  S.upperAct = S.lowerAct = null; S.lowerName = '';
}
function insStep(d) { INS.playing = false; insEl.querySelector('#iplay').textContent = '▶'; const c = INS.act.getClip(); INS.act.time = THREE.MathUtils.clamp(INS.act.time + d / FPS, 0, c.duration); mixer.update(0); }
function insToggle(on) {
  INS.on = on; insEl.style.display = on ? 'block' : 'none'; hudEl.style.display = on ? 'none' : 'block';
  if (!INS.skel) { INS.skel = new THREE.SkeletonHelper(man); INS.skel.visible = false; INS.skel.material.depthTest = false; scene.add(INS.skel); }
  if (on) { if (document.pointerLockElement) document.exitPointerLock(); man.position.set(0, 0, 0); man.rotation.y = 0; insBuild(); insView('3/4'); }
  else { mixer.stopAllAction(); aimOff.forEach((a) => a.play()); const g = S.gun; S.gun = null; S.busy = false; for (const n of ORDER) setGunVisible(n, false); setLower('idle_legs', 0); equip(g || 'rifle'); }
}
let drag = null;
canvas.addEventListener('pointerdown', (e) => { if (INS.on) { drag = [e.clientX, e.clientY]; canvas.setPointerCapture(e.pointerId); } });
canvas.addEventListener('pointermove', (e) => { if (INS.on && drag) { INS.yaw -= (e.clientX - drag[0]) * 0.008; INS.pit = THREE.MathUtils.clamp(INS.pit + (e.clientY - drag[1]) * 0.006, -0.3, 1.4); drag = [e.clientX, e.clientY]; } });
canvas.addEventListener('pointerup', () => { drag = null; });
canvas.addEventListener('wheel', (e) => { if (INS.on) INS.dist = THREE.MathUtils.clamp(INS.dist * (e.deltaY > 0 ? 1.1 : 0.9), 0.4, 8); });
addEventListener('keydown', (e) => {
  if (e.code === 'KeyI') insToggle(!INS.on);
  if (!INS.on) return;
  if (e.code === 'ArrowRight') insStep(1); if (e.code === 'ArrowLeft') insStep(-1);
  if (e.code === 'Space') { e.preventDefault(); insEl.querySelector('#iplay').click(); }
});
function inspectorFrame(dt) {
  if (INS.playing) mixer.update(dt * INS.speed);
  const c = INS.act.getClip(), f = Math.round(INS.act.time * FPS), n = Math.round(c.duration * FPS);
  if (INS.playing) insEl.querySelector('#iscrub').value = INS.act.time / c.duration * 1000;
  insEl.querySelector('#itime').textContent = `frame ${f} / ${n}   ${INS.act.time.toFixed(2)} s / ${c.duration.toFixed(2)} s`;
  const t = new THREE.Vector3(0, INS.focus, 0);
  camera.position.set(Math.sin(INS.yaw) * Math.cos(INS.pit), Math.sin(INS.pit), Math.cos(INS.yaw) * Math.cos(INS.pit)).multiplyScalar(INS.dist).add(t);
  camera.lookAt(t); camera.fov = 40; camera.near = 0.01; camera.updateProjectionMatrix();
}
