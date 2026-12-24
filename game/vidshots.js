(() => { const S = __S, P = Math.PI, L = (a, b, t) => a + (b - a) * t, sm = (t) => t * t * (3 - 2 * t), D = __dbg, K = VK;
  const A = [0, 0.02, 14], H = [A, 0, 0], H2 = [[0, 0.02, 34], P, 0], H3 = [[-31, 0.02, 4], 1.5 * P, 0], PZ = [[9, 0.02, -14], 0, 0], fly = (a, b, ta, tb, T, f = 55) => (t) => { const u = Math.min(1, t / T), g = a.map((v, i) => L(v, b[i], u)), h = ta.map((v, i) => L(v, tb[i], u)); window.__cam = [...g, ...h, f]; };
  const orb = (r, h, a0, w, ly = 1.15) => (t) => { const a = a0 + w * t; window.__cam = [Math.sin(a) * r, h, Math.cos(a) * r, 0, __man.position.y + ly, 0]; };
  const go = [0, () => { K('KeyW', 1); K('ShiftLeft', 1); }], tap = (t, c, d = 0.1) => [[t, () => K(c, 1)], [t + d, () => K(c, 0)]], F = (...ts) => ts.map((t) => [t, vfire]), hold = (a, b) => [[a, () => { S.trigger = true; vfire(); }], [b, () => { S.trigger = false; }]];
  const show = (gun, ev, x = {}) => [3, { gun, home: H, ev, ...x }], insp = [0.05, () => __fp.inspect()], pan = (y0, y1, T, p = 0) => (t) => { S.yaw = L(y0, y1, sm(Math.min(1, t / T))); S.pitch = p; };
  const dbg = (on) => { if (on) { D.toggle(true); for (const e of document.querySelectorAll('div,button')) if (/DEVELOPER TOOLS/.test(e.textContent) && e.parentElement === document.body) e.style.display = 'none'; } else D.off(); };
  window.VB = {
    a: [
      ['aer1', 6, { fp: false, gun: 'pistol', per: fly([-74, 34, -64], [-34, 20, -58], [10, 4, 30], [16, 6, 30], 6) }],
      ['aer2', 5, { fp: false, gun: 'pistol', per: fly([0, 3, -30], [0, 9, 0], [0, 6, 60], [0, 8, 70], 5, 60) }],
      ['hero', 6, { fp: false, gun: 'ana', home: [[4, 0.02, 24], 0, 0], per: orb(2.7, 0.9, -0.9, 0.3) }],
      ['tprun', 5, { fp: false, gun: 'ana', home: [[4, 0.02, 14], 0, 0], ev: [go, ...tap(2.4, 'KeyC', 0.6), ...hold(3.6, 4.6)] }],
      ['o1', 2.4, { gun: 'lsw', home: H, ev: hold(0.3, 2) }], ['o2', 2.4, { gun: 'hlj', home: H, ev: F(0.4, 1.4) }], ['o3', 2.4, { gun: 'revolver', home: H, ev: F(0.3, 0.9, 1.5) }],
      ['tc', ...show('ae9', [insp])], ['tu', ...show('dio', [insp])], ['tr', ...show('cob', [insp])], ['tl', ...show('bls', [insp])], ['tm', ...show('sdr', [insp])],
      ['g1', 2, { gun: 'cgs', home: H, ev: F(0.3, 0.8, 1.3) }], ['g2', 2, { gun: 'pain', home: H, ev: F(0.3, 1.2) }], ['g3', 2.4, { gun: 'srk', home: H, ev: F(0.4) }],
    ],
    b: [
      ['r1', 4, { gun: 'bdl', home: H, ev: [[0, vfire], [0.7, () => { S.ammo.bdl = 0; __reload(); }]] }], ['r2', 3.6, { gun: 'revolver', home: H, ev: [[0.1, () => { S.ammo.revolver = 0; __reload(); }]] }], ['r3', 3.4, { gun: 'response', home: H, ev: F(0.3, 1.4) }], ['r4', 3, { gun: 'ana', home: H, ev: [[0.1, () => { S.ammo.ana = 0; __reload(); }]] }],
      ['s1', 3.4, { gun: 'rifle', home: H, ads: true, ev: hold(0.8, 2.6) }], ['s2', 3.6, { gun: 'bdl', home: [A, 0, 0.12], ev: F(0.3, 1.3, 2.2) }], ['s3', 3.6, { fp: false, gun: 'srk', home: [[4, 0.02, 20], 0, 0.03], ev: F(0.6), per: orb(3.4, 1.3, -2.2, 0.12) }], ['s4', 3, { gun: 'sniper', home: H, ads: true, ev: F(1.2) }],
      ['m1', 4.4, { fp: false, gun: 'cob', home: [[4, 0.02, -8], 0, 0], ev: [go, ...tap(1.5, 'KeyC', 0.8), ...tap(2.5, 'Space')] }], ['m1f', 4, { gun: 'cob', home: [[4, 0.02, -8], 0, 0], ev: [go, ...tap(1.3, 'KeyC', 0.8), ...tap(2.2, 'Space')] }],
      ['m2', 2.6, { fp: false, gun: 'pistol', home: [[-28, 0.02, -8], 1.5 * P, 0], ev: [go, ...tap(0.45, 'Space')], per: () => { window.__cam = [2.6, 1.4, 3.6, -0.4, __man.position.y + 1, 0]; } }], ['m3', 2.6, { fp: false, gun: 'pistol', home: [[-28, 0.02, -26], 1.5 * P, 0], ev: [go, ...tap(0.45, 'Space'), ...tap(0.92, 'Space')], per: () => { window.__cam = [2.4, 1.6, 3.8, -0.4, __man.position.y + 1, 0]; } }],
      ['m4', 3, { fp: false, gun: 'pistol', home: [[-28, 0.02, -8], 1.5 * P, 0], ev: [go, ...tap(0.45, 'Space'), ...tap(1.05, 'Space')] }],
      ['fl1', 5.5, { fp: false, gun: 'ana', home: [[4, 0.02, -10], 0, 0], ev: [go, ...tap(0.8, 'Space'), [1.1, () => K('Space', 1)], [4.6, () => K('Space', 0)]] }], ['fl2', 5.5, { gun: 'ana', home: [[4, 0.02, -10], 0, -0.1], ev: [go, ...tap(0.6, 'Space'), [0.9, () => K('Space', 1)], [4.2, () => K('Space', 0)]], per: (t) => { S.pitch = -0.1 - 0.12 * sm(Math.min(1, t / 3)); } }],
    ],
    c: [
      ['c1', 3.4, { gun: 'ana', home: H2, ads: true, ev: hold(1, 2.6) }], ['c2', 3.4, { gun: 'cob', home: H3, ads: true, ev: hold(1, 2.4) }], ['c3', 4, { fp: false, gun: 'mgd', home: PZ, per: orb(2.4, 1.2, 0.9, -0.3) }],
      ['dv', 6.6, { fp: false, gun: 'bls', home: PZ, init: () => dbg(1), ev: ['wire', 'clay', 'normal', 'rough', 'bake', 'uv'].map((v, i) => [i * 1.1, () => D.setView(v)]), per: orb(3, 1, -0.9, 0.28) }],
      ['df', 5, { fp: false, gun: 'ana', home: PZ, init: () => { D.off(); }, per: fly([12, 1.6, -9], [34, 17, 26], [9, 1.2, -14], [0, 2, -14], 5, 55) }],
      ['dslow', 4, { gun: 'revolver', home: H, slow: 0.1, ev: F(0.3) }],
      ['w1', 4.5, { gun: 'harrow', home: H3, ev: [insp] }], ['w2', 3.5, { fp: false, gun: 'pistol', per: fly([2, 1.8, 14], [2, 1.8, 24], [0, 7, 70], [0, 6, 80], 3.5, 60) }], ['w3', 3.5, { fp: false, gun: 'pistol', per: fly([-31, 1.8, 4], [-37, 1.8, 4], [-56, 3, 4], [-60, 3, 4], 3.5, 60) }],
      ['t1', 3, { gun: 'fwk', home: H2, ev: F(0.3, 1.2, 2.1) }], ['t2', 3, { gun: 'mgd', home: H3, ev: hold(0.3, 2.6) }], ['t3', 3, { gun: 'thc', home: [A, 0, 0.1], ev: F(0.3, 1.2, 2.1) }], ['t4', 3, { fp: false, gun: 'smx', home: [[4, 0.02, 14], 0, 0], ev: [go, ...hold(1, 2.8)] }],
      ['endc', 6, { fp: false, gun: 'pistol', per: fly([8, 5, -40], [8, 22, -62], [0, 8, 40], [0, 6, 40], 6, 55) }],
    ], d: [
      ['m2', 2.8, { fp: false, gun: 'ana', home: [[-1.5, 0.02, 6], 1.5 * P, 0], ev: [go, ...tap(0.5, 'Space')], per: () => { const p = __man.position; window.__cam = [0.5 - p.x, 2.2 - p.y, 11.5 - p.z, -4.6 - p.x, 1.9, 5.8 - p.z]; } }],
      ['m3', 2.8, { fp: false, gun: 'ana', home: [[6, 0.02, -0.5], 0, 0], ev: [go, ...tap(0.45, 'Space')], per: () => { const p = __man.position; if (S.mantle && !S.sgReq) { K('Space', 0); K('Space', 1); } window.__cam = [12 - p.x, 2.3 - p.y, 1 - p.z, 6 - p.x, 1.6, Math.max(3.4, p.z) - p.z]; } }],
      ['m4', 2.8, { fp: false, gun: 'ana', home: [[0, 0.02, -15], 0, 0], ev: [go, ...tap(0.55, 'Space')], per: (t) => { const p = __man.position; if (S.climbing && (window.vcl = (window.vcl || 0) + 1) === 14) { K('KeyW', 0); K('Space', 0); K('Space', 1); } if (t === 0) window.vcl = 0; window.__cam = [7 - p.x, 2.4 - p.y, -14.5 - p.z, 0 - p.x, 2, -11.5 - p.z]; } }],
      ['s4', 3, { gun: 'sniper', home: H2, ev: F(0.5, 1.9) }],
      ['s3', 3.6, { fp: false, gun: 'xrr', home: PZ, ev: F(0.9), per: orb(3.1, 1.2, 0.95, -0.12) }], ['s1', 3.4, { gun: 'ol2', home: H2, ads: true, ev: hold(0.8, 2.6) }], ['r3', 3.4, { gun: 'twl', home: H3, ev: F(0.3, 1.4) }],
      ['hero', 6, { fp: false, gun: 'ana', home: PZ, per: orb(2.7, 0.9, -0.9, 0.3) }], ['tc', 3, { gun: 'omn', home: H2, ev: [insp] }], ['tm', 3, { gun: 'twl', home: H3, ev: [insp] }], ['tr', 3, { gun: 'cob', home: H2, ev: [insp] }],
      ['o1', 2.4, { gun: 'lsw', home: H3, ev: hold(0.3, 2) }], ['o3', 2.4, { gun: 'revolver', home: H2, ev: F(0.3, 0.9, 1.5) }], ['g1', 2, { gun: 'cgs', home: H2, ev: F(0.3, 0.8, 1.3) }], ['g3', 2.4, { gun: 'xrr', home: H3, ev: F(0.4) }],
      ['c2', 3.4, { gun: 'cga', home: H3, ads: true, ev: hold(1, 2.4) }], ['c1', 3.4, { gun: 'omn', home: H2, ads: true, ev: hold(1, 2.6) }],
      ['do1', 3.4, { fp: false, gun: 'ana', home: [[4, 0.02, -8], 0, 0], init: () => { dbg(1); D.setView('clay'); __renderer.setPixelRatio(0.55); D.ov.add('col'); D.ov.add('skel'); D.ov.add('path'); }, ev: [go, ...tap(1.6, 'Space')] }], ['do2', 3, { fp: false, gun: 'ana', home: [[1, 0.02, 7], 0, 0.02], init: () => { dbg(1); D.setView('clay'); __renderer.setPixelRatio(0.55); D.ov.clear(); D.ov.add('shots'); D.ov.add('hit'); D.ov.add('skel'); }, ev: hold(0.1, 2.8), per: () => { window.__cam = [-1.9, 2.6, -3.4, 0.6, 1.2, 6]; } }],
    ] };
  window.VR = async (b, only) => { const l = VB[b].filter((s) => !only || only.includes(s[0])); window.verr = []; window.vdone = []; window.vbusy = 1; await vaudio(l.reduce((a, s) => a + s[1] + (s[2].quiet ?? 1.2) + 0.2, 4)); await vrun(l); window.vbusy = 1; window.vpk = await vaudioEnd('au_' + b + (only ? '_' + only[0].toLowerCase() : '')); window.vbusy = 0; };
})();
