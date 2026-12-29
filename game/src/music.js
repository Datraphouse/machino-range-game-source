// Ambient score for Machino Range: slow space-western, generated live (no files), so it never loops exactly.
// Layers stay on one clock and only their gains move (vertical layering): pads + bass + wind always, guitar and whistle by section,
// drums + muted pulse only while the player keeps shooting. Gunshots duck the music for a moment so they stay on top.
const BPM = 66, ST = 60 / BPM / 2, SECT = 64;                     // ST = one eighth note; a section is 4 chords x 2 bars = 64 eighths
const hz = (m) => 440 * Math.pow(2, (m - 69) / 12);
const PROG = {
  A: [[38, [53, 57, 60, 64]], [34, [53, 57, 62]], [41, [55, 57, 60, 65]], [36, [55, 62, 64]]],        // Dm9  Bbmaj7  Fadd9  Cadd9
  B: [[31, [53, 58, 62]], [41, [57, 62, 64]], [34, [53, 57, 62]], [33, [52, 57, 62], [52, 57, 61]]],   // Gm7  Dm9/F  Bbmaj7  Asus4-A
  C: [[38, [57, 62, 64]], [38, [59, 62, 67]], [38, [58, 62, 65]], [38, [57, 60, 64]]],                 // D drone: Dm(add9)  G/D  Bb/D  Dm9
};
const GTR = {                                                     // [eighth, midi, velocity] per chord
  A: [[[0, 50, 1], [2, 57, .6], [3, 60, .55], [4, 62, .8], [8, 64, .7], [10, 62, .55], [12, 57, .6]],
      [[0, 46, 1], [2, 53, .6], [3, 57, .55], [4, 62, .75], [8, 60, .6], [12, 57, .6]],
      [[0, 41, 1], [2, 48, .6], [3, 53, .55], [4, 57, .75], [8, 60, .7], [11, 57, .5], [12, 55, .6]],
      [[0, 48, 1], [2, 55, .6], [4, 64, .75], [6, 62, .6], [8, 60, .65], [12, 55, .55]]],
  B: [[[0, 43, 1], [3, 50, .6], [4, 58, .7], [8, 57, .65], [10, 55, .5], [12, 50, .55]],
      [[0, 41, 1], [3, 50, .6], [4, 57, .75], [8, 62, .7], [12, 60, .5], [14, 57, .5]],
      [[0, 46, 1], [3, 53, .6], [4, 57, .7], [8, 62, .7], [12, 65, .55]],
      [[0, 45, 1], [3, 52, .6], [4, 57, .7], [8, 61, .7], [12, 57, .55]]],
  C: [[[0, 38, .9], [8, 57, .45]], [[4, 62, .45], [12, 59, .4]], [[0, 38, .8], [8, 58, .45]], [[6, 60, .4], [8, 57, .45]]],
};
const WHI = {                                                     // [eighth, midi, length]
  A: [[[0, 69, 6], [6, 72, 2], [8, 74, 7]], [[0, 74, 4], [4, 72, 4], [8, 69, 7]], [[0, 69, 6], [6, 67, 2], [8, 65, 7]], [[0, 67, 8], [8, 64, 6]]],
  B: [[[2, 70, 6], [8, 69, 7]], [[0, 69, 5], [5, 67, 3], [8, 64, 7]], [[2, 65, 6], [8, 69, 7]], [[0, 69, 8], [8, 64, 7]]],
};
const FORM = [['C', 0, 0], ['A', 1, 0], ['A', 1, 1], ['C', .5, 0], ['B', 1, 0], ['B', .5, 1], ['C', 0, 0], ['A', .5, 1], ['B', 1, 0]];   // [chords, guitar, whistle]

export class Score {
  constructor(ac, out, level = 1) {
    this.ac = ac; this.step = 0; this.t = ac.currentTime + 0.3; this.sec = 0; this.heat = 0; this.lastHeat = 0; this.lastShot = -9; this.plk = {};
    const G = (v, to) => { const g = ac.createGain(); g.gain.value = v; if (to) g.connect(to); return g; };
    this.duck = G(1, out); this.vol = G(0, this.duck); this.level = level;
    const lim = ac.createDynamicsCompressor(); lim.threshold.value = -12; lim.ratio.value = 3; lim.attack.value = .02; lim.release.value = .3; lim.connect(this.vol);
    const hp = ac.createBiquadFilter(); hp.type = 'highpass'; hp.frequency.value = 38; hp.connect(lim); this.mix = hp;
    const rv = ac.createConvolver(), n = Math.floor(ac.sampleRate * 4.2), ir = ac.createBuffer(2, n, ac.sampleRate);      // long dark canyon reverb
    for (let c = 0; c < 2; c++) { const d = ir.getChannelData(c); let l = 0; for (let i = 0; i < n; i++) { const x = i / n, k = .55 - .5 * x; l += k * ((Math.random() * 2 - 1) - l); d[i] = l * Math.pow(1 - x, 2.6) * Math.min(1, i / 1400); } }
    rv.buffer = ir; rv.connect(G(.9, this.mix)); this.rv = rv;
    const bus = (dry, wet) => { const b = G(1); b.connect(G(dry, this.mix)); b.connect(G(wet, rv)); return b; };
    this.pad = bus(.7, .5); this.bass = bus(1, .08); this.whi = bus(.45, .8); this.war = G(0); this.war.connect(G(1, this.mix)); this.war.connect(G(.3, rv));
    this.gtr = G(1.9); const trem = G(.8), amp = ac.createBiquadFilter(); amp.type = 'peaking'; amp.frequency.value = 1500; amp.gain.value = 4; amp.Q.value = .7;      // amp: presence bump + slow tremolo
    const lfo = ac.createOscillator(), ld = G(.2, trem.gain); lfo.frequency.value = 4.4; lfo.connect(ld); lfo.start();
    const dl = ac.createDelay(2), fb = G(.32, dl), dw = G(.3); dl.delayTime.value = ST * 3; dl.connect(fb); dl.connect(dw);       // dotted-quarter echo
    this.gtr.connect(amp).connect(trem); trem.connect(G(.8, this.mix)); trem.connect(G(.5, rv)); trem.connect(dl); dw.connect(this.mix); dw.connect(G(.5, rv));
    const nb = ac.createBuffer(1, ac.sampleRate * 4, ac.sampleRate), nd = nb.getChannelData(0); for (let i = 0; i < nd.length; i++) nd[i] = Math.random() * 2 - 1; this.nb = nb;
    const w = ac.createBufferSource(), wf = ac.createBiquadFilter(), wg = G(.02, this.mix), wl = ac.createOscillator(), wd = G(160, wf.frequency), wa = G(.01, wg.gain); w.buffer = nb; w.loop = true; wf.type = 'bandpass'; wf.frequency.value = 420; wf.Q.value = 1.6; wl.frequency.value = .07; wl.connect(wd); wl.connect(wa); wl.start(); w.connect(wf).connect(wg); w.start();
    this.vol.gain.setTargetAtTime(level, ac.currentTime, 1.5);
  }
  // plucked string (Karplus-Strong), one small mono buffer per pitch, made the first time it is needed
  pluck(m) {
    if (this.plk[m]) return this.plk[m];
    const sr = 32000, f = hz(m), N = sr / f, L = Math.floor(N - .5), fr = N - .5 - L, n = Math.floor(sr * 3.6), b = this.ac.createBuffer(1, n, sr), d = b.getChannelData(0), r = new Float32Array(L + 1); let lp = 0, av = 0;
    for (let i = 0; i <= L; i++) { lp += .5 * ((Math.random() * 2 - 1) - lp); r[i] = lp; av += lp / (L + 1); }
    const pk = Math.floor(L * .16), ex = r.map((v, i) => (v - av) - .7 * (r[(i + L + 1 - pk) % (L + 1)] - av)), loss = Math.pow(.001, 1 / (f * (m < 50 ? 5.5 : 4)));   // picked near the bridge = twang
    let p = 0, last = 0, ap = 0, api = 0; const c = (1 - fr) / (1 + fr), y = new Float32Array(L + 1); y.set(ex);
    for (let i = 0; i < n; i++) { const x = y[p], s = loss * .5 * (x + last); last = x; const a = c * s + api - c * ap; api = s; ap = a; y[p] = a; p = (p + 1) % L; d[i] = x; }
    let mx = 0; for (let i = 0; i < n; i++) mx = Math.max(mx, Math.abs(d[i])); for (let i = 0; i < n; i++) d[i] *= .5 / mx * Math.min(1, (n - i) / 6000) * Math.min(1, i / 24);
    return (this.plk[m] = b);
  }
  play(buf, t, v, to, { rate = 1, lp = 0, dur = 0, pan = 0 } = {}) {
    const ac = this.ac, s = ac.createBufferSource(), g = ac.createGain(); s.buffer = buf; s.playbackRate.value = rate; g.gain.setValueAtTime(v, t); if (dur) g.gain.setTargetAtTime(0, t + dur * .3, dur * .3);
    let o = s; if (lp) { const f = ac.createBiquadFilter(); f.frequency.value = lp; o = o.connect(f); } o = o.connect(g); if (pan) { const q = ac.createStereoPanner(); q.pan.value = pan; o = o.connect(q); } o.connect(to); s.start(t); if (dur) s.stop(t + dur * 2.2);
  }
  osc(type, f, t, to, end, det = 0) { const o = this.ac.createOscillator(); o.type = type; o.frequency.value = f; o.detune.value = det; o.connect(to); o.start(t); o.stop(end); return o; }
  padNote(m, t, len, v) {
    const ac = this.ac, f = ac.createBiquadFilter(), g = ac.createGain(), end = t + len + 3.2; f.Q.value = .6; f.frequency.setValueAtTime(320, t); f.frequency.linearRampToValueAtTime(1150 + Math.random() * 350, t + len * .6); f.frequency.linearRampToValueAtTime(380, end);
    g.gain.setValueAtTime(0, t); g.gain.linearRampToValueAtTime(v, t + 2.2); g.gain.setValueAtTime(v, t + len - .6); g.gain.linearRampToValueAtTime(0, end); f.connect(g).connect(this.pad);
    for (const [d, p] of [[-8, -.6], [7, .6]]) { const q = ac.createStereoPanner(); q.pan.value = p; q.connect(f); this.osc('sawtooth', hz(m), t, q, end, d + Math.random() * 3); } this.osc('triangle', hz(m), t, f, end);
  }
  bassNote(m, t, len) {
    const ac = this.ac, g = ac.createGain(), h = ac.createGain(); if (m < 34) m += 12; g.gain.setValueAtTime(0, t); g.gain.linearRampToValueAtTime(.1, t + .4); g.gain.setTargetAtTime(.055, t + .4, 1.2); g.gain.setTargetAtTime(0, t + len - .3, .35);
    g.connect(this.bass); h.gain.value = .6; h.connect(g); this.osc('sine', hz(m), t, g, t + len + 2); this.osc('triangle', hz(m + 12), t, h, t + len + 2);
  }
  whistle(m, t, len, from) {                                      // breathy sine, slides in from the last note, vibrato arrives late
    const ac = this.ac, g = ac.createGain(), o = ac.createOscillator(), vb = ac.createOscillator(), vd = ac.createGain(), end = t + len + .5; m += 12; o.frequency.setValueAtTime(hz(from ? from + 12 : m - .6), t); o.frequency.exponentialRampToValueAtTime(hz(m), t + .13);
    vb.frequency.value = 5; vd.gain.setValueAtTime(0, t); vd.gain.linearRampToValueAtTime(hz(m) * .008, t + Math.min(len, 1.4)); vb.connect(vd).connect(o.frequency); g.gain.setValueAtTime(0, t); g.gain.linearRampToValueAtTime(.085, t + .16); g.gain.setTargetAtTime(.062, t + .3, .5); g.gain.setTargetAtTime(0, t + len - .1, .14);
    o.connect(g).connect(this.whi); const b = ac.createBufferSource(), bf = ac.createBiquadFilter(), bg = ac.createGain(); b.buffer = this.nb; b.loop = true; bf.type = 'bandpass'; bf.frequency.value = hz(m); bf.Q.value = 9; bg.gain.value = .25; b.connect(bf).connect(bg).connect(g);
    o.start(t); vb.start(t); b.start(t, Math.random() * 2); o.stop(end); vb.stop(end); b.stop(end);
  }
  drum(t, f, v, dur = .5) { const ac = this.ac, o = ac.createOscillator(), g = ac.createGain(); o.frequency.setValueAtTime(f * 1.9, t); o.frequency.exponentialRampToValueAtTime(f, t + .07); g.gain.setValueAtTime(v, t); g.gain.setTargetAtTime(0, t + .03, dur * .3); o.connect(g).connect(this.war); o.start(t); o.stop(t + dur * 2); this.play(this.nb, t, v * .25, this.war, { lp: 900, dur: .05 }); }
  one(t) {                                                        // schedule one eighth note
    const s = this.step % SECT; if (s === 0 && this.step) this.sec = (this.sec + 1) % FORM.length;
    const [p, gv, wv] = FORM[this.sec], ci = s >> 4, k = s & 15, ch = PROG[p][ci], hum = () => Math.random() * .014;
    if (k === 0) { for (const m of ch[1]) if (!(ch[2] && !ch[2].includes(m))) this.padNote(m, t, ST * 16, .05); this.bassNote(ch[0], t, ST * 16); if (ch[2]) { this.padNote(ch[1][2], t, ST * 8 - 1.2, .05); this.padNote(ch[2][2], t + ST * 8 - .6, ST * 8, .05); } }
    if (gv) for (const [q, m, v] of GTR[p][ci]) if (q === k && (q === 0 || Math.random() < .6 + .34 * gv)) this.play(this.pluck(m), t + hum(), v * (.5 + .25 * gv) * (.88 + Math.random() * .2), this.gtr);
    if (wv && WHI[p]) { const L = WHI[p][ci], i = L.findIndex((n) => n[0] === k); if (i >= 0) this.whistle(L[i][1], t + hum(), L[i][2] * ST * .96, i ? L[i - 1][1] : 0); }
    if (this.hot > .02) {                                         // combat layer
      const r = ch[0] < 36 ? ch[0] + 12 : ch[0]; this.play(this.pluck(k % 8 === 6 ? r + 7 : r), t, k % 2 ? .3 : .46, this.war, { lp: 750, dur: .22 }); this.play(this.pluck(r), t + ST / 2, .22, this.war, { lp: 600, dur: .16 });
      if ([0, 3, 8, 11].includes(k)) this.drum(t, 52, k % 8 ? .3 : .46); if (k === 14 || k === 15) this.drum(t, 88, .2, .3); if (k % 8 === 4) { this.drum(t, 120, .2, .25); this.play(this.nb, t, .05, this.war, { dur: .12 }); }
      this.play(this.nb, t + ST / 2, .014, this.war, { dur: .04, pan: .3 });
    }
    this.step++;
  }
  shot(t = this.ac.currentTime) { const gap = t - this.lastShot; this.lastShot = t; this.heat = Math.min(1.25, this.heat + .035 + Math.min(.16, gap * .12)); const g = this.duck.gain; g.cancelScheduledValues(t); g.setTargetAtTime(.68, t, .02); g.setTargetAtTime(1, t + .22, .35); }
  get hot() { return Math.max(0, Math.min(1, (this.heat - .35) / .5)); }
  tick(now = this.ac.currentTime, ahead = 1.4) {
    const dt = Math.max(0, now - this.lastHeat); this.lastHeat = now; if (now - this.lastShot > 4) this.heat = Math.max(0, this.heat - dt / 11);      // drums leave slowly after the last shot
    const h = this.hot; this.war.gain.setTargetAtTime(h * .8, now, h > (this.ph || 0) ? .7 : 2); this.ph = h;
    if (this.t < now) { const miss = Math.ceil((now - this.t) / ST / 16) * 16; this.step += miss; this.t += miss * ST; this.sec = Math.floor(this.step / SECT) % FORM.length; if (this.step % SECT === 0) this.sec = (this.sec + FORM.length - 1) % FORM.length; }   // tab was asleep: rejoin on a chord change
    while (this.t < now + ahead) { this.one(this.t); this.t += ST; }
  }
}
let SC = null, vol = .7, on = true; try { const v = localStorage.getItem('mr_mvol'); if (v !== null && isFinite(+v)) vol = Math.min(1, Math.max(0, +v)); on = localStorage.getItem('mr_mus') !== '0'; } catch (e) {}
const apply = () => { if (SC) SC.vol.gain.setTargetAtTime(on && !document.hidden ? vol * vol : 0, SC.ac.currentTime, on && !document.hidden ? .5 : .12); try { localStorage.setItem('mr_mvol', vol.toFixed(2)); localStorage.setItem('mr_mus', on ? '1' : '0'); } catch (e) {} };
export const music = {
  start(ac) { if (SC || !ac) return; SC = new Score(ac, ac.destination, on ? vol * vol : 0); SC.tick(); setInterval(() => { if (on && !document.hidden && ac.state === 'running') SC.tick(); }, 150); document.addEventListener('visibilitychange', apply); },
  shot() { if (SC) SC.shot(); },
  duck(k, at = 0) { if (!SC || !on || document.hidden) return; const g = SC.vol.gain, t = SC.ac.currentTime + at, v = vol * vol; g.cancelScheduledValues(t); g.setTargetAtTime(v * (1 - 0.6 * k), t, 0.015); g.setTargetAtTime(v, t + 0.45, 0.35); },   // explosions push the music down for a moment
  get(){ return on ? vol : 0; }, set(v) { vol = Math.min(1, Math.max(0, v)); on = v > 0; apply(); },
  toggle() { on = !on; apply(); return this.text(); },
  nudge(d) { vol = Math.min(1, Math.max(0, Math.round((vol + d) * 10) / 10)); if (d > 0) on = true; apply(); return this.text(); },
  text() { return on ? `Music ${Math.round(vol * 100)}%` : 'Music off'; },
  score: () => SC,
  async render(sec, shots = [], lv = .49) {                        // QA: the same score through an offline context
    const ac = new OfflineAudioContext(2, sec * 44100, 44100), s = new Score(ac, ac.destination, lv), q = [...shots]; s.vol.gain.cancelScheduledValues(0); s.vol.gain.value = lv;
    for (let t = 0; t < sec; t += .15) { while (q.length && q[0] <= t) s.shot(q.shift()); s.tick(t); } return ac.startRendering();
  },
};
