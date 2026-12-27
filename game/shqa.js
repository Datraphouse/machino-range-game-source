// shoulder guard: collarbones must never droop (> -15 deg in the chest frame) in any class / state. window.__shqa(guns)
window.__shqa = async (guns, pics) => { const S = __S, K = (c, d) => dispatchEvent(new KeyboardEvent(d ? 'keydown' : 'keyup', { code: c, bubbles: true })), y = () => new Promise((r) => setTimeout(r, 0));
  window.__pause = true; S.fp = false; const src = document.getElementById('c'), bad = [], all = []; let sh = document.getElementById('sh'); if (sh) sh.remove(); const st = ['idle', 'ads', 'run', 'strafe', 'crouch', 'reload'], w = 330, h = Math.round(w * src.height / src.width);
  if (pics) { sh = document.createElement('canvas'); sh.id = 'sh'; sh.width = w * 6; sh.height = h * guns.length; sh.style.cssText = 'position:fixed;left:0;top:0;z-index:99;width:100vw'; document.body.appendChild(sh); }
  const go = async (n, f) => { for (let i = 0; i < n; i++) { __step(1 / 60); if (f) f(); if (i % 10 === 0) await y(); } };
  for (const [gi, g] of guns.entries()) { const p = __lazy.ensureGun(g); if (p) await p; __equip(g); for (let i = 0; i < 40 && (S.gun !== g || S.busy); i++) await go(15);
    for (const [si, s] of st.entries()) { let lo = 99; S.ads = s === 'ads'; S.crouch = s === 'crouch'; if (s === 'run') { K('KeyW', 1); K('ShiftLeft', 1); } if (s === 'strafe') K('KeyD', 1); if (s === 'reload') { S.ammo[g] = 1; __reload(); }
      await go(20); await go(s === 'reload' ? 45 : 25, () => { const q = __shoulders(); lo = Math.min(lo, q.L, q.R); }); all.push(lo); if (lo < -15) bad.push([g, s, lo]);
      if (pics) sh.getContext('2d').drawImage(src, src.width * .1, src.height * .3, src.width * .5, src.height * .5, si * w, gi * h, w, h);
      K('KeyW', 0); K('ShiftLeft', 0); K('KeyD', 0); S.ads = false; S.crouch = false; for (let i = 0; i < 30 && S.busy; i++) await go(15); __man.position.set(0, 0, 0); } }
  return { bad, min: Math.min(...all), n: all.length }; };
