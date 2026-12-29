// Ambient sound of the map, the way battle royale games do it: no score. Field recordings (Sonniss GDC, mixed into seamless
// loops by mkamb.py) cross-fade with where you stand; now and then a very quiet drone drifts in and out again. Gunfire and explosions push it down.
const BED = { field: 1, forest: 0.95, coast: 1.05, harbor: 1, snow: 1.1, desert: 1.05, city: 0.95, plant: 0.9, room: 0.8 }, KEEP = 25;
const POI = { 'MACHINO CITY': ['city', 170], HAMMERFALL: ['plant', 130], 'THE FALLEN COURT': ['desert', 170], HALCYON: ['forest', 170], 'DEADLIFT AIRFIELD': ['plant', 100], 'HARBOR NINE': ['harbor', 150], GLASSHOUSE: ['forest', 140], 'MAPLE ROW': ['forest', 150], 'RUST QUARRY': ['desert', 150], FROSTWATCH: ['snow', 190],
  'ROCKET BASIN': ['plant', 130], SALTWIND: ['coast', 150], 'INFINITY STEPS': ['desert', 140], 'MIRROR DAM': ['plant', 90], 'RELAY 7': ['plant', 90], 'THE LAST TITAN': ['plant', 110] };
const ss = (a, b, x) => { const t = Math.min(1, Math.max(0, (x - a) / (b - a))); return t * t * (3 - 2 * t); };
// which beds sound at a spot. w: { menu, island, x, y, z, sea, fall, inside, poi }
export function bedsAt(w) {
  if (w.menu) return { field: 0.3, coast: 0.22 }; const o = {}, put = (k, v) => { if (v > 0.02) o[k] = Math.max(o[k] || 0, v); };
  if (!w.island) put('city', 1);
  else if (w.fall) { put('coast', 0.25); return o; }                       // the ship and the rushing air have their own sounds
  else {
    let left = 1; for (const k in w.poi) { const p = w.poi[k], q = POI[k]; if (!p || !q) continue; const c = p.c || p, v = 1 - ss(q[1] * 0.55, q[1] * 1.3, Math.hypot(w.x - c[0], w.z - c[1])); put(q[0], v); left *= 1 - v; }
    let n = 0; for (let i = 0; i < 12; i++) for (const r of [55, 120]) if (w.H(w.x + Math.cos(i * 0.5236) * r, w.z + Math.sin(i * 0.5236) * r) < w.sea) n += r < 60 ? 1.6 : 1;      // how much water lies around you
    const sea = ss(0.5, 11, n) * (1 - 0.6 * ss(15, 60, w.y - w.sea)); put('coast', sea * 0.95); put('field', left * (1 - 0.6 * sea));
  }
  if (w.inside) { for (const k in o) o[k] *= 0.38; put('room', 0.75); } return o;
}
export class Ambience {
  constructor(ac, out, level) {
    this.ac = ac; this.B = {}; this.buf = {}; this.pad = null; this.nextPad = 0; this.cur = {}; const G = (v, to) => { const g = ac.createGain(); g.gain.value = v; g.connect(to); return g; };
    this.duck = G(1, out); this.vol = G(0, this.duck); this.lp = ac.createBiquadFilter(); this.lp.type = 'lowpass'; this.lp.frequency.value = 18000; this.lp.Q.value = 0.3; this.lp.connect(this.vol); this.pads = G(1, this.vol); this.vol.gain.setTargetAtTime(level, ac.currentTime, 1.5);
  }
  load(k) { const q = this.buf[k] ||= { b: null, p: null }; q.used = this.ac.currentTime; if (!q.b && !q.p) q.p = fetch('sfx/amb/' + k + '.ogg').then((r) => { if (!r.ok) throw new Error(r.status); return r.arrayBuffer(); }).then((a) => this.ac.decodeAudioData(a)).then((b) => { q.b = b; q.p = null; }).catch((e) => { console.warn('ambience', k, e.message); q.retry = setTimeout(() => { q.p = null; }, 8000); }); return q.b; }
  voice(k, to) { const b = this.load(k); if (!b) return null; const ac = this.ac, s = ac.createBufferSource(), g = ac.createGain(); s.buffer = b; s.loop = true; g.gain.value = 0; s.connect(g).connect(to); s.start(0, Math.random() * b.duration); return { s, g, k, v: 0 }; }
  kill(v) { try { v.s.stop(); } catch (_) {} v.s.disconnect(); v.g.disconnect(); }
  tick(w) {
    const t = this.ac.currentTime, want = this.cur = bedsAt(w);
    this.lp.frequency.setTargetAtTime(w.inside ? 2600 : 18000, t, 0.5);
    for (const k in want) { const q = this.B[k] ||= this.voice(k, this.lp); if (!q) { delete this.B[k]; continue; } this.buf[k].used = t; }
    for (const k in this.B) { const q = this.B[k], v = (want[k] || 0) * BED[k]; if (Math.abs(v - q.v) > 0.005) { q.g.gain.setTargetAtTime(v, t, w.menu ? 1.5 : 1.3); q.v = v; } if (v > 0) q.off = 0; else if (!q.off) q.off = t; else if (t - q.off > 8) { this.kill(q); delete this.B[k]; } }
    // quiet drone: always there in the menu; in a match one short visit, then a long break. The last ring brings the dark one
    const mode = w.menu ? 'menu' : w.danger ? 'danger' : 'calm', P = this.pad;
    if (P && (P.mode !== mode || (P.end && t > P.end)) && !P.out) { P.out = t; P.g.gain.cancelScheduledValues(t); P.g.gain.setTargetAtTime(0, t, P.mode !== mode ? 1.2 : 4); this.nextPad = t + (P.mode !== mode ? 4 : 50 + Math.random() * 60); }
    if (mode !== this.mode) { this.mode = mode; this.nextPad = Math.min(this.nextPad, t + (mode === 'calm' ? 15 : 3)); }
    if (P && P.out && t - P.out > 20) { this.kill(P); this.pad = null; }
    if ((!this.pad || (this.pad.out && this.pad.mode !== mode)) && t > this.nextPad) { const k = w.menu ? 'pad_menu' : w.danger ? 'pad_danger' : this.cur.snow > 0.4 ? 'pad_cold' : this.cur.plant > 0.4 || this.cur.city > 0.4 ? 'pad_steel' : 'pad_calm', q = this.voice(k, this.pads); if (q) { if (this.pad) this.kill(this.pad); q.mode = mode; q.end = mode === 'calm' ? t + 30 + Math.random() * 14 : 0; q.g.gain.setTargetAtTime(w.menu ? 0.55 : w.danger ? 0.4 : 0.26, t, w.menu ? 2 : 5); this.pad = q; } }
    if (this.pad) this.buf[this.pad.k].used = t;
    for (const k in this.buf) if (this.buf[k].b && t - this.buf[k].used > KEEP) delete this.buf[k];          // a decoded loop is 15 MB: only the ones in use stay in memory
  }
  shot(t = this.ac.currentTime) { const g = this.duck.gain; g.cancelScheduledValues(t); g.setTargetAtTime(0.5, t, 0.02); g.setTargetAtTime(1, t + 0.35, 0.7); }
}
let SC = null, vol = 0.7, on = true, where = () => ({ menu: true }); try { const v = localStorage.getItem('mr_mvol'); if (v !== null && isFinite(+v)) vol = Math.min(1, Math.max(0, +v)); on = localStorage.getItem('mr_mus') !== '0'; } catch (e) {}
const LV = () => vol * vol * 2.2;
const apply = () => { if (SC) SC.vol.gain.setTargetAtTime(on && !document.hidden ? LV() : 0, SC.ac.currentTime, on && !document.hidden ? 0.5 : 0.12); try { localStorage.setItem('mr_mvol', vol.toFixed(2)); localStorage.setItem('mr_mus', on ? '1' : '0'); } catch (e) {} };
export const music = {
  start(ac) { if (SC || !ac) return; SC = new Ambience(ac, ac.destination, on ? LV() : 0); const go = () => { if (on && !document.hidden && ac.state === 'running') SC.tick(where()); }; go(); setInterval(go, 400); document.addEventListener('visibilitychange', apply); },
  where(f) { where = f; },
  shot() { if (SC) SC.shot(); },
  duck(k, at = 0) { if (!SC || !on || document.hidden) return; const g = SC.vol.gain, t = SC.ac.currentTime + at, v = LV(); g.cancelScheduledValues(t); g.setTargetAtTime(v * (1 - 0.75 * k), t, 0.015); g.setTargetAtTime(v, t + 0.6, 0.6); },   // explosions push it down for a moment
  get() { return on ? vol : 0; }, set(v) { vol = Math.min(1, Math.max(0, v)); on = v > 0; apply(); },
  toggle() { on = !on; apply(); return this.text(); },
  nudge(d) { vol = Math.min(1, Math.max(0, Math.round((vol + d) * 10) / 10)); if (d > 0) on = true; apply(); return this.text(); },
  text() { return on ? `Ambience ${Math.round(vol * 100)}%` : 'Ambience off'; },
  score: () => SC, now: () => where(),
};
