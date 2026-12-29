// Procedural weapon audio (WebAudio). Every shot is built from layers that line up on one instant (pro weapon-sound practice:
// Splice / Violet Recording / Krotos Weaponiser): TRANSIENT (2-8 ms bright crack), BODY (40-200 Hz pitch-dropping punch + band noise),
// MECHANICS (the gun's own moving parts - what makes each gun recognisable), TAIL (long filtered noise into a reverb send).
// Energy guns use FM (metallic zaps), ring-mod crackle, resonant filter sweeps and capacitor whines instead of powder.
// Each call is randomised (pitch +-4%, filter +-8%) so repeats never sound identical.
let AC = null, OUT = null, VERB = null, GUN = null, BLAST = null;
export function audioStart() {
  if (AC) return AC;
  AC = new AudioContext();
  const comp = AC.createDynamicsCompressor(); comp.threshold.value = -14; comp.ratio.value = 4; comp.attack.value = 0.002; comp.release.value = 0.18;
  OUT = AC.createGain(); OUT.gain.value = 0.8;
  const sub = AC.createBiquadFilter(); sub.type = 'lowshelf'; sub.frequency.value = 90; sub.gain.value = 3.5;          // D2 voicing (measured from the reference
  const mud = AC.createBiquadFilter(); mud.type = 'peaking'; mud.frequency.value = 320; mud.Q.value = 0.8; mud.gain.value = -4.5;   // video: scooped 150-500 Hz,
  const air = AC.createBiquadFilter(); air.type = 'highshelf'; air.frequency.value = 3800; air.gain.value = 4;          // most energy above 2 kHz, solid sub)
  OUT.connect(sub).connect(mud).connect(air).connect(comp);
  // AAA-style loudness (Sony ASWG / GANG: ~-24 LUFS integrated, peaks <= -1 dBTP; guns are the loudest element but sit inside that headroom).
  // Measured before: rifle peaks +1.5 dBFS (clipping), 400 ms RMS -9 dB. Master trim -2.5 dB + brickwall limiter so nothing passes ~-1.5 dBFS.
  const TRIM = AC.createGain(); TRIM.gain.value = 0.75; const LIM = AC.createDynamicsCompressor(); LIM.threshold.value = -4; LIM.knee.value = 0; LIM.ratio.value = 20; LIM.attack.value = 0.001; LIM.release.value = 0.12;
  const CEIL = AC.createGain(); CEIL.gain.value = 0.94; comp.connect(TRIM).connect(LIM).connect(CEIL).connect(AC.destination); { const m = AC.createAnalyser(); m.fftSize = 32768; CEIL.connect(m); window.__sfxMet = m; window.__sfxCeil = CEIL; }
  VERB = AC.createConvolver(); const len = AC.sampleRate * 2.4, ir = AC.createBuffer(2, len, AC.sampleRate);           // synthetic hall IR
  for (let c = 0; c < 2; c++) { const d = ir.getChannelData(c); for (let i = 0; i < len; i++) d[i] = (Math.random() * 2 - 1) * Math.pow(1 - i / len, 3.2) * (i < 900 ? i / 900 : 1); }
  VERB.buffer = ir; const vg = AC.createGain(); vg.gain.value = 0.7; VERB.connect(vg).connect(comp);
  { const ws = AC.createWaveShaper(), n = 2048, c = new Float32Array(n); for (let i = 0; i < n; i++) { const x = i / (n - 1) * 2 - 1; c[i] = Math.tanh(2.2 * x) / Math.tanh(2.2); } ws.curve = c; ws.oversample = '4x';
    const pre = AC.createGain(); pre.gain.value = 1.35; const gc = AC.createDynamicsCompressor(); gc.threshold.value = -20; gc.knee.value = 4; gc.ratio.value = 8; gc.attack.value = 0.003; gc.release.value = 0.09;
    const mk = AC.createGain(); mk.gain.value = 0.55; /* was 1.5: guns ~10 dB too hot */ pre.connect(ws).connect(gc).connect(mk).connect(OUT); GUN = pre; }
  // explosions: their own bus straight into the limiter (the gun bus squeezes the low end flat)
  BLAST = AC.createGain(); BLAST.gain.value = 0.95; { const hp = AC.createBiquadFilter(); hp.type = 'highpass'; hp.frequency.value = 24; const lo = AC.createBiquadFilter(); lo.type = 'lowshelf'; lo.frequency.value = 85; lo.gain.value = 0.5; const hi = AC.createBiquadFilter(); hi.type = 'highshelf'; hi.frequency.value = 1800; hi.gain.value = 5; BLAST.connect(hp).connect(lo).connect(hi).connect(LIM); }
  loadSamples(); mythLoad(); catLoad();
  return AC;
}
const rnd = (a = 0.04) => 1 + (Math.random() * 2 - 1) * a;
let NB = null;
function noiseBuf() { if (NB) return NB; NB = AC.createBuffer(1, AC.sampleRate * 2, AC.sampleRate); const d = NB.getChannelData(0); for (let i = 0; i < d.length; i++) d[i] = Math.random() * 2 - 1; return NB; }
function env(g, t, a, peak, dur, curve = 3) {          // fast attack, exponential-ish decay
  g.gain.setValueAtTime(0.0001, t); g.gain.linearRampToValueAtTime(peak, t + a);
  const n = 16; for (let i = 1; i <= n; i++) g.gain.linearRampToValueAtTime(Math.max(0.0001, peak * Math.pow(1 - i / n, curve)), t + a + dur * i / n);
}
function dest(send) { if (!send) return OUT; const s = AC.createGain(); s.gain.value = 1; s.connect(OUT); const v = AC.createGain(); v.gain.value = send; s.connect(v).connect(VERB); return s; }
// band-filtered noise burst
function noise(at, { dur = 0.1, f = 2000, f1 = null, type = 'lowpass', q = 0.8, gain = 0.5, a = 0.001, curve = 3, send = 0.15 } = {}) {
  const t = AC.currentTime + at, s = AC.createBufferSource(); s.buffer = noiseBuf(); s.playbackRate.value = rnd(0.1);
  const fl = AC.createBiquadFilter(); fl.type = type; fl.Q.value = q; fl.frequency.setValueAtTime(f * rnd(0.08), t); if (f1) fl.frequency.exponentialRampToValueAtTime(f1, t + dur);
  const g = AC.createGain(); env(g, t, a, gain, dur, curve); s.connect(fl).connect(g).connect(dest(send)); s.start(t, Math.random()); s.stop(t + dur + a + 0.05);
}
// pitched oscillator with a pitch sweep
function tone(at, { f0 = 200, f1 = 60, dur = 0.15, gain = 0.4, type = 'sine', a = 0.002, curve = 2.5, send = 0.1 } = {}) {
  const t = AC.currentTime + at, o = AC.createOscillator(); o.type = type; const r = rnd();
  o.frequency.setValueAtTime(f0 * r, t); o.frequency.exponentialRampToValueAtTime(Math.max(f1 * r, 1), t + dur);
  const g = AC.createGain(); env(g, t, a, gain, dur, curve); o.connect(g).connect(dest(send)); o.start(t); o.stop(t + dur + a + 0.05);
}
// FM pair: metallic / electric zaps (carrier sweep, modulation index sweep)
function fm(at, { c0 = 800, c1 = 200, ratio = 1.41, i0 = 600, i1 = 0, dur = 0.25, gain = 0.3, type = 'sine', send = 0.25 } = {}) {
  const t = AC.currentTime + at, car = AC.createOscillator(), mod = AC.createOscillator(), mg = AC.createGain(); car.type = type; const r = rnd();
  car.frequency.setValueAtTime(c0 * r, t); car.frequency.exponentialRampToValueAtTime(Math.max(1, c1 * r), t + dur);
  mod.frequency.setValueAtTime(c0 * ratio * r, t); mod.frequency.exponentialRampToValueAtTime(Math.max(1, c1 * ratio * r), t + dur);
  mg.gain.setValueAtTime(i0, t); mg.gain.linearRampToValueAtTime(i1, t + dur); mod.connect(mg).connect(car.frequency);
  const g = AC.createGain(); env(g, t, 0.002, gain, dur, 2); car.connect(g).connect(dest(send)); car.start(t); mod.start(t); car.stop(t + dur + 0.05); mod.stop(t + dur + 0.05);
}
// struck metal: inharmonic decaying partials (bolts, slides, pumps, frames ringing)
function metal(at, freqs, { dur = 0.08, gain = 0.25, send = 0.12 } = {}) {
  for (const f of freqs) tone(at, { f0: f, f1: f * 0.985, dur: dur * rnd(0.2), gain: gain / Math.sqrt(freqs.length), type: 'triangle', a: 0.0005, curve: 4, send });
  noise(at, { dur: 0.012, f: 6000, type: 'highpass', gain: gain * 0.6, send });
}
const crack = (at, f = 5000, gain = 0.6) => noise(at, { dur: 0.008, f, type: 'highpass', gain, a: 0.0003, curve: 1.5, send: 0.05 });
const tail = (at, { dur = 1, f = 900, gain = 0.25 } = {}) => noise(at, { dur, f, f1: f * 0.4, type: 'lowpass', gain, a: 0.01, curve: 2.2, send: 0.9 });
const crackle = (at, n, span, gain = 0.15) => { for (let i = 0; i < n; i++) noise(at + Math.random() * span, { dur: 0.004, f: 3000 + Math.random() * 6000, type: 'bandpass', q: 4, gain, send: 0.2 }); };

// ------------------------------------------------------------------ recipes
const R = {
  // --- first series (remade with full layering)
  pistol: () => { crack(0, 5500, 0.7); tone(0, { f0: 170, f1: 55, dur: 0.09, gain: 0.55 }); noise(0, { dur: 0.13, f: 2600, type: 'bandpass', q: 0.7, gain: 0.55 });
    metal(0.022, [2400, 3900, 5300], { gain: 0.16 }); metal(0.06, [2100, 3400], { gain: 0.12 }); tail(0.01, { dur: 0.55, f: 1400, gain: 0.18 }); },
  rifle: () => { crack(0, 4800, 0.8); tone(0, { f0: 130, f1: 42, dur: 0.12, gain: 0.6 }); noise(0, { dur: 0.18, f: 3000, gain: 0.6 });
    noise(0.004, { dur: 0.06, f: 1200, type: 'bandpass', q: 1.2, gain: 0.35 }); metal(0.035, [1800, 2900, 4400], { gain: 0.14 }); tail(0.01, { dur: 0.9, f: 1100, gain: 0.22 }); },
  shotgun: () => { crack(0, 3500, 0.6); tone(0, { f0: 85, f1: 28, dur: 0.3, gain: 0.8 }); noise(0, { dur: 0.42, f: 1300, f1: 500, gain: 0.95 });
    noise(0.003, { dur: 0.12, f: 2400, type: 'bandpass', q: 0.6, gain: 0.4 }); tail(0.02, { dur: 1.4, f: 800, gain: 0.32 }); },
  sniper: () => { crack(0, 8000, 0.9); noise(0, { dur: 0.03, f: 9000, type: 'highpass', gain: 0.5 }); tone(0, { f0: 70, f1: 22, dur: 0.45, gain: 0.85 });
    noise(0, { dur: 0.5, f: 1100, f1: 300, gain: 0.9 }); tail(0.02, { dur: 2.0, f: 700, gain: 0.35 }); tail(0.38, { dur: 1.2, f: 500, gain: 0.14 }); },
  charge: () => { fm(0, { c0: 260, c1: 50, ratio: 1.41, i0: 900, dur: 0.6, gain: 0.35, type: 'square' }); tone(0, { f0: 60, f1: 24, dur: 0.5, gain: 0.8 });
    noise(0, { dur: 0.5, f: 900, f1: 200, gain: 0.6 }); crackle(0.02, 14, 0.35); tail(0.03, { dur: 1.6, f: 600, gain: 0.3 }); },
  revolver: () => { crack(0, 4200, 0.8); tone(0, { f0: 120, f1: 36, dur: 0.28, gain: 0.75 }); noise(0, { dur: 0.45, f: 1800, f1: 600, gain: 0.85 });
    metal(0.005, [720, 1130, 1690], { dur: 0.35, gain: 0.12 }); tail(0.02, { dur: 1.3, f: 900, gain: 0.3 }); },
  // --- second series
  reissue: () => { crack(0, 5200, 0.85); tone(0, { f0: 140, f1: 45, dur: 0.14, gain: 0.65 }); noise(0, { dur: 0.22, f: 2600, gain: 0.7 });
    noise(0.045, { dur: 0.11, f: 520, f1: 900, type: 'bandpass', q: 2.5, gain: 0.32 });                       // hydraulic recoil piston chuff in the under-tube
    metal(0.05, [2600, 4100, 5600], { gain: 0.16 }); metal(0.1, [2300, 3600], { gain: 0.1 }); tail(0.01, { dur: 1.0, f: 1000, gain: 0.25 }); },
  defender: () => { crack(0, 3000, 0.55); tone(0, { f0: 72, f1: 26, dur: 0.36, gain: 0.95 }); noise(0, { dur: 0.5, f: 1100, f1: 380, gain: 1.0 });
    metal(0.004, [430, 690], { dur: 0.25, gain: 0.08 }); tail(0.03, { dur: 1.6, f: 700, gain: 0.36 }); },
  trusted: () => { tone(0, { f0: 190, f1: 85, dur: 0.16, gain: 0.7 }); noise(0, { dur: 0.14, f: 420, type: 'bandpass', q: 3, gain: 0.7 });          // hollow "thoomp"
    noise(0.01, { dur: 0.35, f: 1500, f1: 6000, type: 'highpass', gain: 0.18 });                                // round leaving the tube (air)
    tone(0, { f0: 120, f1: 110, dur: 0.09, gain: 0.12, type: 'square' }); crackle(0, 6, 0.06, 0.1);                // coil drum discharge buzz
    tail(0.02, { dur: 0.7, f: 600, gain: 0.18 }); },
  boom: () => { if (play('mossberg', { rate: 0.32, gain: 1, send: 0.7 })) { play('model12', { rate: 0.45, gain: 0.7, send: 0.6, at: 0.02 }); tone(0, { f0: 50, f1: 18, dur: 1.0, gain: 0.7 }); noise(0.05, { dur: 1.6, f: 600, f1: 120, gain: 0.5, send: 0.9 }); return; }
 tone(0, { f0: 55, f1: 18, dur: 0.9, gain: 1.0 }); noise(0, { dur: 1.1, f: 900, f1: 120, gain: 1.0 }); crack(0, 2500, 0.5); crackle(0.05, 20, 0.6, 0.12); tail(0.05, { dur: 2.2, f: 500, gain: 0.45 }); },
  peb: () => { fm(0, { c0: 1400, c1: 260, ratio: 2.76, i0: 1800, dur: 0.38, gain: 0.32 }); fm(0, { c0: 90, c1: 40, ratio: 0.5, i0: 120, dur: 0.4, gain: 0.5, type: 'sawtooth', send: 0.1 });
    noise(0, { dur: 0.25, f: 3200, f1: 800, type: 'bandpass', q: 1.5, gain: 0.35 }); crackle(0, 22, 0.3, 0.12); tone(0, { f0: 3200, f1: 900, dur: 0.12, gain: 0.12 });
    tail(0.02, { dur: 1.3, f: 1200, gain: 0.25 }); },
  hvr: () => { crack(0, 3800, 0.95); tone(0, { f0: 105, f1: 30, dur: 0.34, gain: 0.85 }); noise(0, { dur: 0.55, f: 1500, f1: 420, gain: 0.95 }); metal(0.004, [1300, 2100], { dur: 0.06, gain: 0.12 }); tail(0.02, { dur: 1.3, f: 700, gain: 0.4 }); },
  vpr: () => { crack(0, 6200, 0.7); tone(0, { f0: 160, f1: 60, dur: 0.07, gain: 0.5 }); noise(0, { dur: 0.1, f: 3400, type: 'bandpass', q: 0.9, gain: 0.5 }); metal(0.03, [2600, 3900], { dur: 0.025, gain: 0.08 }); tail(0.01, { dur: 0.5, f: 1400, gain: 0.2 }); },
  amr: () => { crack(0, 9000, 1.0); noise(0, { dur: 0.04, f: 7000, type: 'highpass', gain: 0.6 }); tone(0.004, { f0: 55, f1: 18, dur: 0.6, gain: 1.0 }); noise(0, { dur: 0.7, f: 900, f1: 200, gain: 1.0 }); tail(0.03, { dur: 2.0, f: 450, gain: 0.55 }); },
  cba: () => { crack(0, 5800, 0.6); tone(0, { f0: 185, f1: 60, dur: 0.08, gain: 0.5 }); noise(0, { dur: 0.11, f: 2800, type: 'bandpass', q: 0.8, gain: 0.5 }); metal(0.02, [3300, 5200], { dur: 0.02, gain: 0.08 }); tail(0.01, { dur: 0.5, f: 1500, gain: 0.2 }); },
  ae9: () => { fm(0, { c0: 1800, c1: 420, ratio: 2.2, i0: 1200, dur: 0.14, gain: 0.26 }); tone(0, { f0: 240, f1: 80, dur: 0.1, gain: 0.45 }); noise(0, { dur: 0.06, f: 6000, type: 'highpass', gain: 0.25 }); tail(0.01, { dur: 0.6, f: 2000, gain: 0.15 }); },
  utr: () => { crack(0, 3600, 0.9); tone(0, { f0: 95, f1: 28, dur: 0.38, gain: 0.9 }); noise(0, { dur: 0.6, f: 1300, f1: 380, gain: 0.95 }); metal(0.006, [1100, 1800], { dur: 0.07, gain: 0.12 }); tail(0.02, { dur: 1.4, f: 650, gain: 0.42 }); },
  hxr: () => { crack(0, 4600, 0.85); tone(0, { f0: 125, f1: 40, dur: 0.26, gain: 0.75 }); noise(0, { dur: 0.42, f: 2000, f1: 650, gain: 0.8 }); metal(0.004, [1700, 2600, 3900], { dur: 0.05, gain: 0.1 }); tail(0.02, { dur: 1.1, f: 800, gain: 0.35 }); },
  cmp: () => { crack(0, 3800, 0.6); tone(0, { f0: 90, f1: 32, dur: 0.26, gain: 0.8 }); noise(0, { dur: 0.36, f: 1500, f1: 560, gain: 0.9 }); tail(0.02, { dur: 1.0, f: 700, gain: 0.35 }); },
  bps: () => { crack(0, 3200, 0.6); tone(0, { f0: 78, f1: 25, dur: 0.34, gain: 0.95 }); noise(0, { dur: 0.48, f: 1150, f1: 400, gain: 1.0 }); fm(0.01, { c0: 300, c1: 120, ratio: 1.5, i0: 150, dur: 0.15, gain: 0.08 }); tail(0.02, { dur: 1.3, f: 550, gain: 0.42 }); },
  c6: () => { noise(0, { dur: 0.05, f: 1400, type: 'bandpass', q: 1.2, gain: 0.45 }); tone(0, { f0: 110, f1: 50, dur: 0.06, gain: 0.35 }); metal(0.012, [2400, 3600], { dur: 0.03, gain: 0.14 }); tail(0.005, { dur: 0.25, f: 900, gain: 0.08 }); },
  cga: () => { crack(0, 6400, 0.9); tone(0, { f0: 120, f1: 40, dur: 0.18, gain: 0.7 }); noise(0, { dur: 0.25, f: 2300, gain: 0.7 }); metal(0.03, [2100, 3300], { dur: 0.04, gain: 0.12 }); tail(0.02, { dur: 1.2, f: 900, gain: 0.35 }); },
  cgs: () => { crack(0, 8500, 1.0); noise(0, { dur: 0.03, f: 8500, type: 'highpass', gain: 0.5 }); tone(0, { f0: 62, f1: 20, dur: 0.5, gain: 0.9 }); noise(0, { dur: 0.55, f: 1100, f1: 260, gain: 0.9 }); tail(0.03, { dur: 1.8, f: 520, gain: 0.5 }); },
  odr: () => { crack(0, 5000, 0.8); tone(0, { f0: 135, f1: 44, dur: 0.11, gain: 0.6 }); noise(0, { dur: 0.17, f: 2900, gain: 0.6 }); metal(0.015, [2900, 4400], { dur: 0.02, gain: 0.07 }); tail(0.01, { dur: 0.7, f: 1100, gain: 0.25 }); },
  src: () => { crack(0, 5600, 0.75); tone(0, { f0: 150, f1: 52, dur: 0.1, gain: 0.55 }); noise(0, { dur: 0.15, f: 3200, gain: 0.55 }); metal(0.01, [1900, 2800, 4100], { dur: 0.03, gain: 0.1 }); tail(0.01, { dur: 0.6, f: 1200, gain: 0.22 }); },
  omn: () => { crack(0, 6600, 0.6); tone(0, { f0: 175, f1: 70, dur: 0.06, gain: 0.45 }); noise(0, { dur: 0.09, f: 3600, type: 'bandpass', q: 0.9, gain: 0.45 }); metal(0.008, [3100, 4700], { dur: 0.02, gain: 0.1 }); tail(0.01, { dur: 0.4, f: 1500, gain: 0.15 }); },
  cgu: () => { fm(0, { c0: 2400, c1: 900, ratio: 1.33, i0: 900, dur: 0.07, gain: 0.22, type: 'square' }); tone(0, { f0: 210, f1: 90, dur: 0.06, gain: 0.4 }); noise(0, { dur: 0.05, f: 5000, type: 'highpass', gain: 0.2 }); },
  cdb: () => { fm(0, { c0: 700, c1: 90, ratio: 0.71, i0: 1600, dur: 0.3, gain: 0.32, type: 'sawtooth' }); tone(0, { f0: 70, f1: 30, dur: 0.3, gain: 0.7 }); crackle(0.02, 10, 0.25, 0.1); tail(0.02, { dur: 0.9, f: 900, gain: 0.25 }); },
  fam: () => { fm(0, { c0: 600, c1: 2200, ratio: 3.1, i0: 600, dur: 0.08, gain: 0.15 }); fm(0.08, { c0: 1600, c1: 180, ratio: 1.9, i0: 2200, dur: 0.45, gain: 0.34 }); tone(0.08, { f0: 85, f1: 30, dur: 0.5, gain: 0.8 }); tail(0.1, { dur: 1.4, f: 700, gain: 0.35 }); },
  lch: () => { tone(0, { f0: 160, f1: 60, dur: 0.22, gain: 0.8 }); noise(0, { dur: 0.3, f: 500, type: 'bandpass', q: 2, gain: 0.8 }); noise(0.05, { dur: 0.9, f: 3000, f1: 900, gain: 0.35 }); tail(0.05, { dur: 1.6, f: 500, gain: 0.4 }); },
  harrow: () => { crack(0, 7200, 0.85); noise(0, { dur: 0.012, f: 7000, type: 'highpass', gain: 0.35 }); tone(0.003, { f0: 150, f1: 58, dur: 0.09, gain: 0.55 }); noise(0, { dur: 0.13, f: 2200, type: 'bandpass', q: 1.4, gain: 0.55 }); metal(0.022, [3700, 5300, 6900], { dur: 0.05, gain: 0.08 }); tail(0.01, { dur: 0.55, f: 1300, gain: 0.2 }); },
  response: () => { tone(0, { f0: 960, f1: 210, dur: 0.09, gain: 0.32, type: 'square' }); fm(0, { c0: 520, c1: 180, ratio: 3.5, i0: 700, dur: 0.22, gain: 0.25 });
    tone(0, { f0: 95, f1: 38, dur: 0.18, gain: 0.7 }); crack(0, 6000, 0.4); crackle(0.01, 8, 0.12, 0.1); tail(0.02, { dur: 0.9, f: 1500, gain: 0.22 });
    tone(0.16, { f0: 620, f1: 940, dur: 0.07, gain: 0.06, type: 'sawtooth', send: 0 }); },                       // cylinder servo indexes
  // --- charge-ups
  charge_up: () => { tone(0, { f0: 200, f1: 1400, dur: 0.5, gain: 0.18, type: 'sawtooth', curve: 0.4 }); fm(0, { c0: 300, c1: 1600, ratio: 1.5, i0: 200, i1: 900, dur: 0.5, gain: 0.12 }); },
  peb_up: () => { tone(0, { f0: 260, f1: 2600, dur: 0.42, gain: 0.16, type: 'sine', curve: 0.3 }); fm(0, { c0: 520, c1: 3100, ratio: 2.01, i0: 100, i1: 1200, dur: 0.42, gain: 0.1 });
    crackle(0.15, 10, 0.27, 0.06); },
  // --- mechanics
  dcharge: () => { tone(0, { f0: 180, f1: 900, dur: 0.6, gain: 0.12, type: 'sawtooth', send: 0.2 }); fm(0, { c0: 300, c1: 1200, ratio: 2.1, i0: 200, dur: 0.6, gain: 0.08 }); },
  dshot: () => { fm(0, { c0: 900, c1: 140, ratio: 1.7, i0: 1400, dur: 0.3, gain: 0.3, type: 'square' }); tone(0, { f0: 220, f1: 60, dur: 0.25, gain: 0.4 }); noise(0, { dur: 0.15, f: 2500, gain: 0.25 }); },
  phit: () => { tone(0, { f0: 120, f1: 50, dur: 0.18, gain: 0.6 }); noise(0, { dur: 0.12, f: 900, type: 'bandpass', q: 1, gain: 0.5 }); crack(0, 3000, 0.3); },
  click: () => metal(0, [3200, 4700], { dur: 0.03, gain: 0.18 }),
  rack: () => { noise(0, { dur: 0.05, f: 3200, type: 'bandpass', q: 1.5, gain: 0.3 }); metal(0.0, [1900, 3100], { dur: 0.05, gain: 0.16 }); metal(0.09, [2300, 3700, 5100], { dur: 0.06, gain: 0.2 }); },
  pump: () => { noise(0, { dur: 0.12, f: 1600, f1: 800, type: 'bandpass', q: 1.2, gain: 0.35 }); metal(0.1, [1500, 2300, 3100], { dur: 0.07, gain: 0.22 });
    noise(0.2, { dur: 0.09, f: 1400, f1: 2400, type: 'bandpass', q: 1.2, gain: 0.3 }); metal(0.28, [1700, 2600, 3500], { dur: 0.07, gain: 0.24 }); },
  shell: () => { noise(0, { dur: 0.05, f: 2000, type: 'bandpass', q: 2, gain: 0.2 }); metal(0.03, [2800, 4100], { dur: 0.04, gain: 0.12 }); },
  ratchet: () => { for (let i = 0; i < 3; i++) metal(i * 0.045, [2500 + i * 120, 3800], { dur: 0.025, gain: 0.14 }); tone(0, { f0: 140, f1: 130, dur: 0.14, gain: 0.05, type: 'square', send: 0 }); },
  servo: () => { tone(0, { f0: 500, f1: 1100, dur: 0.18, gain: 0.07, type: 'sawtooth', send: 0 }); tone(0.18, { f0: 1100, f1: 700, dur: 0.08, gain: 0.05, type: 'sawtooth', send: 0 }); metal(0.26, [3000], { dur: 0.02, gain: 0.1 }); },
  vent: () => { noise(0, { dur: 0.7, f: 2500, f1: 6000, type: 'highpass', gain: 0.22, curve: 1.8, send: 0.3 }); metal(0, [1800, 2700], { dur: 0.05, gain: 0.12 }); },
  cell: () => { tone(0, { f0: 1200, f1: 2400, dur: 0.12, gain: 0.08, send: 0.1 }); metal(0.05, [3600], { dur: 0.03, gain: 0.1 }); },
  magout: () => { metal(0, [1400, 2200], { dur: 0.05, gain: 0.15 }); noise(0.02, { dur: 0.08, f: 1200, type: 'bandpass', gain: 0.15 }); },
  magin: () => { noise(0, { dur: 0.05, f: 900, type: 'bandpass', gain: 0.2 }); metal(0.04, [1700, 2900, 4300], { dur: 0.05, gain: 0.22 }); },
  drop: () => { noise(0, { dur: 0.12, f: 700, gain: 0.35 }); metal(0.01, [900, 1600], { dur: 0.08, gain: 0.08 }); },
  dry: () => metal(0, [4200, 6100], { dur: 0.018, gain: 0.16 }),
  cloth: () => noise(0, { dur: 0.22, f: 1200, type: 'bandpass', q: 0.5, gain: 0.12, a: 0.03, curve: 1.5, send: 0 }),
  bipod: () => { metal(0, [1200, 1900], { dur: 0.06, gain: 0.16 }); metal(0.12, [1400, 2100], { dur: 0.06, gain: 0.16 }); },
};

// ------------------------------------------------------------------ class recipes (Uncommon / Rare / any gun without its own recipe)
// D2-style: bright crack + scooped body + sub thump + mechanical tick + long tail. Each gun gets its own seeded pitch / brightness / body
// so two guns of one class never sound the same; energy guns add an FM / ring layer in their glow colour's register.
const hash = (g) => { let h = 2166136261; for (const c of g) h = Math.imul(h ^ c.charCodeAt(0), 16777619); return (h >>> 0) / 4294967296; };
const CLS = {
  ar: (p, b) => { crack(0, 5200 * b, 0.85); tone(0, { f0: 140 * p, f1: 44 * p, dur: 0.12, gain: 0.62 }); noise(0, { dur: 0.16, f: 3600 * b, type: 'bandpass', q: 0.7, gain: 0.6 });
    metal(0.03, [2300 * p, 3700 * p, 5200 * p], { dur: 0.03, gain: 0.1 }); tail(0.01, { dur: 0.85, f: 1500 * b, gain: 0.26 }); },
  pulse: (p, b) => { crack(0, 6200 * b, 0.75); tone(0, { f0: 175 * p, f1: 60 * p, dur: 0.08, gain: 0.5 }); noise(0, { dur: 0.1, f: 4200 * b, type: 'bandpass', q: 1, gain: 0.5 });
    noise(0.012, { dur: 0.05, f: 1800 * p, type: 'bandpass', q: 3, gain: 0.2 }); tail(0.01, { dur: 0.7, f: 1800 * b, gain: 0.22 }); },
  carbine: (p, b) => { crack(0, 6000 * b, 0.75); tone(0, { f0: 160 * p, f1: 55 * p, dur: 0.09, gain: 0.52 }); noise(0, { dur: 0.12, f: 3900 * b, type: 'bandpass', q: 0.8, gain: 0.52 });
    metal(0.02, [2900 * p, 4400 * p], { dur: 0.02, gain: 0.08 }); tail(0.01, { dur: 0.6, f: 1700 * b, gain: 0.2 }); },
  battle: (p, b) => { crack(0, 4600 * b, 0.95); tone(0, { f0: 115 * p, f1: 36 * p, dur: 0.2, gain: 0.75 }); noise(0, { dur: 0.26, f: 2800 * b, type: 'bandpass', q: 0.6, gain: 0.75 });
    metal(0.04, [1900 * p, 3100 * p, 4500 * p], { dur: 0.04, gain: 0.12 }); tail(0.015, { dur: 1.1, f: 1100 * b, gain: 0.32 }); },
  smg: (p, b) => { crack(0, 7000 * b, 0.6); tone(0, { f0: 190 * p, f1: 75 * p, dur: 0.05, gain: 0.42 }); noise(0, { dur: 0.07, f: 4600 * b, type: 'bandpass', q: 0.9, gain: 0.45 });
    metal(0.012, [3300 * p, 5000 * p], { dur: 0.015, gain: 0.08 }); tail(0.005, { dur: 0.45, f: 2200 * b, gain: 0.16 }); },
  lmg: (p, b) => { crack(0, 4400 * b, 0.9); tone(0, { f0: 110 * p, f1: 34 * p, dur: 0.16, gain: 0.78 }); noise(0, { dur: 0.2, f: 2600 * b, type: 'bandpass', q: 0.6, gain: 0.7 });
    metal(0.025, [1500 * p, 2600 * p], { dur: 0.05, gain: 0.12 }); noise(0.05, { dur: 0.04, f: 900 * p, type: 'bandpass', q: 2, gain: 0.15 }); tail(0.01, { dur: 1.0, f: 1000 * b, gain: 0.3 }); },
  marksman: (p, b) => { crack(0, 7000 * b, 0.95); noise(0, { dur: 0.015, f: 8000, type: 'highpass', gain: 0.35 }); tone(0, { f0: 120 * p, f1: 38 * p, dur: 0.22, gain: 0.72 });
    noise(0, { dur: 0.28, f: 2400 * b, gain: 0.7 }); metal(0.035, [2200 * p, 3400 * p], { dur: 0.04, gain: 0.11 }); tail(0.02, { dur: 1.25, f: 1000 * b, gain: 0.36 }); },
  sniper: (p, b) => { crack(0, 8800 * b, 1.0); noise(0, { dur: 0.035, f: 8500, type: 'highpass', gain: 0.55 }); tone(0.003, { f0: 62 * p, f1: 20 * p, dur: 0.55, gain: 0.95 });
    noise(0, { dur: 0.6, f: 1100 * b, f1: 260, gain: 0.95 }); tail(0.03, { dur: 2.0, f: 600 * b, gain: 0.5 }); tail(0.4, { dur: 1.2, f: 450, gain: 0.15 }); },
  pump: (p, b) => { crack(0, 3600 * b, 0.65); tone(0, { f0: 80 * p, f1: 26 * p, dur: 0.34, gain: 0.95 }); noise(0, { dur: 0.46, f: 1500 * b, f1: 480, gain: 1.0 });
    noise(0.003, { dur: 0.12, f: 3000 * b, type: 'bandpass', q: 0.6, gain: 0.42 }); tail(0.02, { dur: 1.5, f: 800 * b, gain: 0.4 }); },
  hcannon: (p, b) => { crack(0, 4200 * b, 0.95); tone(0, { f0: 110 * p, f1: 32 * p, dur: 0.32, gain: 0.85 }); noise(0, { dur: 0.5, f: 1800 * b, f1: 520, gain: 0.9 });
    metal(0.005, [900 * p, 1450 * p, 2100 * p], { dur: 0.3, gain: 0.1 }); tail(0.02, { dur: 1.4, f: 850 * b, gain: 0.4 }); },
  sidearm: (p, b) => { crack(0, 6000 * b, 0.7); tone(0, { f0: 185 * p, f1: 62 * p, dur: 0.08, gain: 0.5 }); noise(0, { dur: 0.1, f: 3200 * b, type: 'bandpass', q: 0.8, gain: 0.5 });
    metal(0.02, [3000 * p, 4600 * p], { dur: 0.025, gain: 0.1 }); tail(0.01, { dur: 0.55, f: 1600 * b, gain: 0.2 }); },
  launcher: (p, b) => { tone(0, { f0: 150 * p, f1: 48 * p, dur: 0.3, gain: 0.9 }); noise(0, { dur: 0.22, f: 480 * p, type: 'bandpass', q: 2, gain: 0.8 });   // tube thoomp
    noise(0.03, { dur: 0.9, f: 1800 * b, f1: 6500, type: 'highpass', gain: 0.3, curve: 1.6 });                                                         // rocket motor hiss away
    crack(0, 2600 * b, 0.45); tail(0.04, { dur: 1.8, f: 520 * b, gain: 0.45 }); },
  fusion: (p, b) => { fm(0, { c0: 1300 * p, c1: 180 * p, ratio: 1.9, i0: 2000, dur: 0.42, gain: 0.32 }); tone(0, { f0: 80 * p, f1: 28 * p, dur: 0.45, gain: 0.85 });
    noise(0, { dur: 0.32, f: 3200 * b, f1: 700, type: 'bandpass', q: 1.2, gain: 0.45 }); crackle(0.01, 16, 0.3, 0.1); tail(0.03, { dur: 1.5, f: 800 * b, gain: 0.38 }); },
};
const energy = (p) => { fm(0, { c0: 1900 * p, c1: 500 * p, ratio: 2.3, i0: 1100, dur: 0.12, gain: 0.14 }); noise(0, { dur: 0.05, f: 7000, type: 'highpass', gain: 0.15 }); };
// ------------------------------------------------------------------ recorded gunshots (real firearms)
// CC0 Free Firearm Sound Library (Ben Jaszczak, Brian Nelson, Kevin Heras, Matthew Nanney): one near-distance shot per gun,
// cut by game/make_shot_samples.py into dist/anim/sfx/*.mp3. Every weapon class draws from its own pool of real guns; each gun
// in the range is pinned to one recording + its own pitch, so two guns never sound identical. The hall reverb adds the
// D2-style tail (the recordings are dry, outdoors). Energy guns: real shot body + an electric layer (lasers can't be recorded).
const SAMP = {}, POOL = {
  ar: ['ar15', 'ak47'], carbine: ['sks', 'ar15'], pulse: ['ak47', 'cd', 'sks'], battle: ['m1917', 'marlin', 'm1894'], smg: ['ppsh', 'cgm45'],
  lmg: ['ak47', 'cd'], marksman: ['arisaka', 'm1894', 'sks'], sniper: ['mosin', 'savage', 'tikka'], pump: ['mossberg', 'nova', 'model12'],
  hcannon: ['sw642', 'single6', 'm1911'], sidearm: ['ppq', 'bersa', 'mk3', 'm1911'], launcher: ['mossberg', 'model12'], fusion: ['tikka', 'm1917'],
};
const BASE_RATE = { launcher: 0.52, lmg: 0.94, hcannon: 0.92, sniper: 0.95 };   // launchers: a big-bore shotgun slowed into a tube "thoomp"
function loadSamples() {
  const keys = [...new Set([...Object.values(POOL).flat(), ...Object.values(FOLEY).flat().flatMap((v) => Object.values(v)).flat().map((k) => 'rl_' + k)])];
  for (const k of keys) fetch('sfx/' + k + '.mp3').then((r) => r.arrayBuffer()).then((b) => AC.decodeAudioData(b)).then((buf) => { SAMP[k] = buf; }).catch(() => {});
}
function gdest(send) { const s = AC.createGain(); s.connect(GUN); if (send) { const v = AC.createGain(); v.gain.value = send; s.connect(v).connect(VERB); } return s; }
function play(key, { rate = 1, gain = 1, send = 0.35, at = 0, lp = 0, bus = 0 } = {}) {
  const buf = SAMP[key]; if (!buf) return false; const t = AC.currentTime + at, s = AC.createBufferSource(); s.buffer = buf; s.playbackRate.value = rate;
  const g = AC.createGain(); g.gain.value = gain; let n = s; if (lp) { const f = AC.createBiquadFilter(); f.type = 'lowpass'; f.frequency.value = lp; n.connect(f); n = f; }
  n.connect(g).connect(bus ? gdest(send) : dest(send)); s.start(t); return true;
}
const PUNCH = {
  ar: [120, 42, 0.16, 0.75, 0.62, 0.55, 1100, 5200, 0.45], carbine: [130, 46, 0.13, 0.65, 0.64, 0.5, 1200, 5600, 0.45], pulse: [125, 44, 0.14, 0.7, 0.62, 0.5, 1150, 5800, 0.45],
  battle: [105, 36, 0.24, 0.95, 0.56, 0.7, 950, 4800, 0.55], smg: [150, 55, 0.09, 0.55, 0.68, 0.4, 1400, 6500, 0.4], lmg: [100, 34, 0.2, 0.9, 0.58, 0.65, 950, 4600, 0.5],
  marksman: [100, 32, 0.28, 1.0, 0.55, 0.75, 900, 7000, 0.6], sniper: [80, 24, 0.5, 1.15, 0.5, 0.9, 750, 8000, 0.7], pump: [85, 26, 0.36, 1.15, 0.52, 0.9, 800, 3800, 0.5],
  hcannon: [95, 28, 0.36, 1.1, 0.52, 0.85, 850, 4400, 0.6], sidearm: [140, 50, 0.12, 0.65, 0.64, 0.45, 1300, 6000, 0.45], launcher: [60, 20, 0.6, 1.2, 0.4, 0.9, 500, 2600, 0.35],
  fusion: [75, 24, 0.45, 1.1, 0.5, 0.8, 800, 4000, 0.4] };
function subKick(at, f0, f1, dur, gain) {      // sine kick on the gun bus: the chest "thump" every D2 gun has under the crack
  const t = AC.currentTime + at, o = AC.createOscillator(); o.type = 'sine'; o.frequency.setValueAtTime(f0, t); o.frequency.exponentialRampToValueAtTime(f1, t + dur * 0.7);
  const g = AC.createGain(); g.gain.setValueAtTime(0.0001, t); g.gain.linearRampToValueAtTime(gain, t + 0.003); g.gain.exponentialRampToValueAtTime(0.0001, t + dur); o.connect(g).connect(gdest(0.08)); o.start(t); o.stop(t + dur + 0.05); }
function shotSample(g, cls) {
  const pool = POOL[cls] || POOL.ar, h = hash(g), key = pool[Math.floor(h * pool.length) % pool.length];
  const rate = (BASE_RATE[cls] || 1) * (0.94 + 0.12 * hash(g + '~')) * rnd(0.025);
  if (!play(key, { rate, gain: cls === 'smg' ? 0.85 : 1, send: cls === 'sniper' || cls === 'launcher' ? 0.55 : 0.38, bus: 1 })) return false;
  const [s0, s1, sd, sg, br, bg, blp, cf, cg] = PUNCH[cls] || PUNCH.ar, pp = 0.92 + 0.16 * hash(g + '^');
  subKick(0, s0 * pp, s1 * pp, sd, sg);                                                        // chest thump
  play(key, { rate: rate * br, gain: bg, lp: blp, send: 0.6, bus: 1 });                        // boom: the same real shot an octave-ish down, lowpassed
  noise(0, { dur: 0.006, f: cf, type: 'highpass', gain: cg, a: 0.0002, curve: 1.5, send: 0.04 }); // sharp leading crack
  return true;
}
export function sfxGun(g, cls, isEnergy) { if (!AC) return;
  if (MYS[g] && MYS[g].real && mythPlay(g, 'shot')) { subKick(0, 95, 42, 0.16, 0.55); return; }   // guns with their own real recordings
  if (catShot(g, cls, isEnergy || cls === 'fusion')) return;
  const h = hash(g), h2 = hash(g + '#'), p = 0.86 + 0.28 * h, b = 0.85 + 0.3 * h2;
  if (shotSample(g, cls)) {                                   // real recording first
    if (cls === 'launcher') noise(0.03, { dur: 0.9, f: 1800 * b, f1: 6500, type: 'highpass', gain: 0.22, curve: 1.6 });   // rocket / grenade leaving the tube
    if (isEnergy || cls === 'fusion') energy(p);
    return; }
  if (R[g]) return R[g](); (CLS[cls] || CLS.ar)(p, b); if (isEnergy && cls !== 'fusion') energy(p); }   // samples still loading: synth fallback
// recorded reload foley (CC0 OpenGameArt packs, cut by make_reload_samples.py): per action, per gun family
const FOLEY = { magout: [{ p: ['pmagout'], r: ['rmagout', 'rmagout2'] }], magin: [{ p: ['pmagin'], r: ['rmagin', 'pmagin'] }],
  rack: [{ p: ['pslide'], r: ['rbolt', 'rbolt2'], b: ['boltback', 'boltfwd', 'boltup', 'boltdown'], s: ['rack', 'pump'] }], pump: [{ p: ['pump'], r: ['pump'], s: ['pump', 'rack'] }],
  shell: [{ p: ['shell', 'shell1'], r: ['shell', 'shell1'] }] };
const FAM = { sidearm: 'p', hcannon: 'p', smg: 'r', ar: 'r', carbine: 'r', pulse: 'r', lmg: 'r', battle: 'b', marksman: 'b', sniper: 'b', pump: 's', launcher: 'r', fusion: 'r' };
let CUR = 'ar', ENER = false, CURG = '';
export function sfxCls(cls, energy, g) { CUR = cls || 'ar'; ENER = !!energy; CURG = g || ''; if (g) sfxPrep(g); }
// Mythic guns: their own layered sample sets (CC0 OpenGameArt: Kenney Sci-Fi Sounds, Zane Little Theremin Lasers) in sfx/myth/.
// shot / reload actions = list of [file, rate, gain, delay s, lowpass]
const MYS = {
  // GUNBLADE: 1911 close crack + its room take as tail + a faint force-field hum from the plasma blade
  gbl: { real: 1, files: { crack: 'wav', tail: 'wav', zap: 'ogg', in: 'wav', out: 'wav', rack: 'wav', equip: 'wav' },
    shot: [['crack', 1.0, 0.95, 0, 0], ['tail', 0.96, 0.3, 0.012, 3800], ['zap', 1.2, 0.12, 0.0, 0]],
    magout: [['out', 0.95, 0.8, 0, 0]], magin: [['in', 1.0, 0.9, 0, 0]], rack: [['rack', 1.05, 0.9, 0, 0]], equip: [['equip', 0.95, 0.6, 0, 0], ['zap', 0.9, 0.35, 0.05, 0]] },
  // CQC: Mossberg close blast + Model 12 room tail; pump racked after every shot (the shotgun half), revolver loading clicks
  cqc: { real: 1, files: { crack: 'wav', tail: 'wav', in: 'wav', out: 'wav', rack: 'wav', equip: 'wav' },
    shot: [['crack', 1.0, 1.0, 0, 0], ['tail', 0.95, 0.35, 0.012, 3600], ['rack', 1.05, 0.45, 0.32, 0]],
    magout: [['out', 0.9, 0.8, 0, 0]], magin: [['in', 1.0, 0.9, 0, 0]], rack: [['rack', 1.0, 0.9, 0, 0]], equip: [['equip', 0.95, 0.65, 0, 0], ['rack', 1.0, 0.4, 0.12, 0]] },
  // BURNING JUSTICE: AK-47 close shot body + its own longer take as the room tail + a faint firework fizz (the burning crystal)
  // MALWARE: PPSh-style fast SMG crack + short tail, digital glitch layer per shot
  lsk: { real: 1, files: { crack: 'wav', tail: 'wav', in: 'wav', out: 'wav', rack: 'wav', equip: 'wav', spin: 'wav' },   // Lil Shocka: sci-fi zap + pistol crack, reverberant arc-shock tail, arc buzz
    shot: [['crack', 1.0, 0.95, 0, 0], ['tail', 0.95, 0.5, 0.01, 3000]],
    magout: [['out', 1.0, 0.8, 0, 0]], rack: [['rack', 1.0, 0.85, 0, 0], ['spin', 1.0, 0.35, 0.06, 0]],
    equip: [['equip', 1.0, 0.6, 0, 0]], click: [['in', 1.0, 0.7, 0, 0]], drop: [['out', 1.0, 0.85, 0, 0]] },
  fsk: { real: 1, files: { boom: 'wav', whoosh: 'wav', tail: 'wav', zap: 'wav', out: 'wav', load: 'wav', close: 'wav', equip: 'wav', impact: 'wav' },   // Flying Skies: steampunk rocket shot layers + future grenade hit
    shot: [['boom', 1.0, 1.0, 0, 0], ['whoosh', 0.9, 0.6, 0.01, 0], ['tail', 0.9, 0.45, 0.02, 3000], ['zap', 1.0, 0.18, 0, 0]],
    magout: [['out', 0.9, 0.85, 0, 0]], magin: [['load', 0.9, 0.95, 0, 0]], rack: [['close', 0.9, 0.95, 0, 0]], equip: [['equip', 0.9, 0.7, 0, 0], ['zap', 1.2, 0.15, 0.1, 0]],
    impact: [['impact', 0.95, 1.0, 0, 0]] },
  ppc: { real: 1, files: { boom: 'wav', whoosh: 'wav', tail: 'wav', zap: 'wav', out: 'wav', load: 'wav', close: 'wav', equip: 'wav', impact: 'wav' },   // Popcorn Popper: cork pop + launcher thump, popcorn rustle on the drum
    shot: [['boom', 1.0, 1.0, 0, 0], ['whoosh', 0.9, 0.4, 0.01, 0], ['tail', 0.9, 0.35, 0.02, 3000], ['zap', 1.0, 0.25, 0.03, 0]],
    magout: [['out', 0.9, 0.85, 0, 0]], magin: [['load', 0.9, 0.95, 0, 0]], rack: [['close', 0.9, 0.95, 0, 0]], equip: [['equip', 0.9, 0.7, 0, 0]],
    impact: [['impact', 0.95, 1.0, 0, 0]] },
  pbx: { real: 1, files: { crack: 'wav', tail: 'wav', in: 'wav', out: 'wav', rack: 'wav', equip: 'wav', spin: 'wav' },   // Prototype: short arc zaps over a reverberant arc tail (trace beam)
    shot: [['crack', 1.0, 0.6, 0, 0], ['tail', 0.95, 0.25, 0.01, 3000]],
    magout: [['out', 1.0, 0.8, 0, 0]], rack: [['rack', 1.0, 0.85, 0, 0], ['spin', 1.0, 0.4, 0.05, 0]],
    equip: [['equip', 1.0, 0.6, 0, 0], ['spin', 1.0, 0.3, 0.1, 0]], click: [['in', 1.0, 0.7, 0, 0]], drop: [['out', 1.0, 0.85, 0, 0]] },
  // THE WALL: three real 12-gauge blasts stacked as one slug shot, dark rolling tail, chk-CHK pump, turbine ring whir (scratch twl_snd.py)
  twl: { real: 1, files: { crack: 'wav', tail: 'wav', in: 'wav', out: 'wav', rack: 'wav', equip: 'wav', spin: 'wav' },
    shot: [['crack', 1.0, 1.0, 0, 0], ['tail', 1.0, 0.5, 0.02, 0], ['spin', 1.0, 0.22, 0.06, 0]],
    magout: [['out', 1.0, 0.9, 0, 0]], magin: [['in', 1.0, 0.95, 0, 0]], rack: [['rack', 1.0, 1.0, 0, 0]],
    equip: [['equip', 1.0, 0.8, 0, 0]] },
  old: { real: 1, files: { crack: 'wav', tail: 'wav', in: 'wav', out: 'wav', rack: 'wav', equip: 'wav', spin: 'wav' },   // The Olden Days: three real wartime rifles on one instant, hot-filament zap and crackle, brass latch, cells humming up after a reload
    shot: [['crack', 1.0, 1.0, 0, 0], ['tail', 0.95, 0.5, 0.01, 2400], ['spin', 1.0, 0.12, 0.08, 0]],
    magout: [['out', 1.0, 0.85, 0, 0]], magin: [['in', 1.0, 0.95, 0, 0]], rack: [['rack', 1.0, 0.95, 0, 0]],
    equip: [['equip', 1.0, 0.8, 0, 0], ['spin', 1.0, 0.2, 0.35, 0]] },
  rgl: { real: 1, files: { crack: 'wav', tail: 'wav', in: 'wav', out: 'wav', rack: 'wav', equip: 'wav', spin: 'wav' },   // RO9UEL1KE: shotgun boom + chest thump under an 8-bit pew, cartridge clicks, power-up arpeggio rack
    shot: [['crack', 1.0, 1.0, 0, 0], ['tail', 0.95, 0.5, 0.01, 2400], ['spin', 1.0, 0.2, 0.05, 0]],
    magout: [['out', 0.9, 0.85, 0, 0]], magin: [['in', 0.92, 0.9, 0, 0]], rack: [['rack', 0.95, 0.95, 0, 0]],
    equip: [['equip', 0.85, 0.65, 0, 0], ['spin', 0.9, 0.3, 0.06, 0]] },
  fbe: { real: 1, files: { loop: 'flame_loop.wav', rev: 'flame_rev.wav', start: 'flame_start.wav', end: 'flame_end.wav', out: 'flame_out.wav', load: 'flame_load.wav', close: 'flame_close.wav', equip: 'flame_equip.wav' },   // Flameburst Engine (Sonniss GDC): house fire + jet blast + gas burner stream, 426 Hemi under load, Corvette C7 throttle blips (mkflame.py); the held loop is sfxFlame
    shot: [], magout: [['out', 1.0, 0.85, 0, 0]], magin: [['load', 1.0, 0.95, 0, 0]], rack: [['close', 1.0, 0.95, 0, 0]], equip: [['equip', 1.0, 0.75, 0, 0]] },
  aac: { real: 1, files: { crack: 'wav', tail: 'wav', in: 'wav', out: 'wav', rack: 'wav', equip: 'wav', spin: 'wav' },   // All-American Compensator: 12 ga + comp crack, pump rack, tube hum
    shot: [['crack', 1.0, 1.0, 0, 0], ['tail', 0.95, 0.5, 0.01, 2400], ['spin', 1.0, 0.2, 0.05, 0]],
    magout: [['out', 0.9, 0.85, 0, 0]], magin: [['in', 0.92, 0.9, 0, 0]], rack: [['rack', 0.95, 0.95, 0, 0]],
    equip: [['equip', 0.85, 0.65, 0, 0], ['spin', 0.9, 0.3, 0.06, 0]] },
  asg: { real: 1, files: { crack: 'wav', tail: 'wav', in: 'wav', out: 'wav', rack: 'wav', equip: 'wav', spin: 'wav' },   // A.S.G: pitched rifle crack + zap sparkle, glow-drum hum
    shot: [['crack', 1.0, 1.0, 0, 0], ['spin', 1.0, 0.15, 0.03, 0], ['tail', 0.95, 0.45, 0.01, 2800]],
    magout: [['out', 1.0, 0.8, 0, 0]], rack: [['rack', 1.0, 0.85, 0, 0], ['spin', 1.0, 0.4, 0.05, 0]],
    equip: [['equip', 1.0, 0.6, 0, 0], ['spin', 1.0, 0.3, 0.1, 0]], click: [['in', 1.0, 0.7, 0, 0]], drop: [['out', 1.0, 0.85, 0, 0]] },
  bct: { real: 1, files: { crack: 'wav', tail: 'wav', in: 'wav', out: 'wav', rack: 'wav', equip: 'wav', spin: 'wav' },   // Bearcat: heavy .45 crack + high glow chitter, short arc tail
    shot: [['crack', 1.0, 1.0, 0, 0], ['tail', 0.95, 0.45, 0.01, 2800]],
    magout: [['out', 1.0, 0.8, 0, 0]], rack: [['rack', 1.0, 0.85, 0, 0], ['spin', 1.0, 0.3, 0.06, 0]],
    equip: [['equip', 1.0, 0.6, 0, 0]], click: [['in', 1.0, 0.7, 0, 0]], drop: [['out', 1.0, 0.85, 0, 0]] },
  bdx: { real: 1, files: { boom: 'wav', whoosh: 'wav', tail: 'wav', zap: 'wav', out: 'wav', load: 'wav', close: 'wav', equip: 'wav', impact: 'wav' },   // Black Death: dark rocket + low hit, reversed arc wail, pump close
    shot: [['boom', 1.0, 1.0, 0, 0], ['whoosh', 0.9, 0.6, 0.01, 0], ['tail', 0.9, 0.45, 0.02, 3000], ['zap', 1.0, 0.18, 0, 0]],
    magout: [['out', 0.9, 0.85, 0, 0]], magin: [['load', 0.9, 0.95, 0, 0]], rack: [['close', 0.9, 0.95, 0, 0]], equip: [['equip', 0.9, 0.7, 0, 0], ['zap', 1.2, 0.15, 0.1, 0]],
    impact: [['impact', 0.95, 1.0, 0, 0]] },
  cpk: { real: 1, files: { crack: 'wav', tail: 'wav', in: 'wav', out: 'wav', rack: 'wav', equip: 'wav', spin: 'wav' },   // Compact Killer: two real pistol shots, a falling gravity pulse, stardust chimes and a spinning star chamber
    shot: [['crack', 1.0, 1.0, 0, 0], ['tail', 0.97, 0.45, 0.01, 2800], ['spin', 1.1, 0.16, 0.05, 0]],
    magout: [['out', 1.0, 0.8, 0, 0]], magin: [['in', 1.0, 0.9, 0, 0]], rack: [['rack', 1.0, 0.85, 0, 0], ['spin', 1.0, 0.4, 0.06, 0]],
    equip: [['equip', 1.0, 0.6, 0, 0]], click: [['in', 1.0, 0.7, 0, 0]], drop: [['out', 1.0, 0.85, 0, 0]] },
  dmf: { real: 1, files: { crack: 'wav', tail: 'wav', in: 'wav', out: 'wav', rack: 'wav', equip: 'wav', spin: 'wav' },   // Damn Fine: rifle crack + arc snap, rolling thunder tail
    shot: [['crack', 1.0, 1.0, 0, 0], ['spin', 1.0, 0.15, 0.03, 0], ['tail', 0.95, 0.45, 0.01, 2800]],
    magout: [['out', 1.0, 0.8, 0, 0]], rack: [['rack', 1.0, 0.85, 0, 0], ['spin', 1.0, 0.4, 0.05, 0]],
    equip: [['equip', 1.0, 0.6, 0, 0], ['spin', 1.0, 0.3, 0.1, 0]], click: [['in', 1.0, 0.7, 0, 0]], drop: [['out', 1.0, 0.85, 0, 0]] },
  ddg: { real: 1, files: { crack: 'wav', tail: 'wav', roar: 'wav', in: 'wav', out: 'wav', rack: 'wav', equip: 'wav' },   // Dark Dragoon: heavy sniper crack + low thump, void-dragon growl, long tail, heavy bolt 0.62 s after the shot
    shot: [['crack', 1.0, 1.0, 0, 0], ['tail', 0.97, 0.42, 0.012, 3600], ['roar', 1.0, 0.22, 0.03, 0], ['rack', 0.95, 0.75, 0.62, 0]],
    magout: [['out', 0.95, 0.85, 0, 0]], magin: [['in', 0.95, 0.9, 0, 0]], rack: [['rack', 0.95, 0.9, 0, 0]],
    equip: [['equip', 1.0, 0.6, 0, 0], ['roar', 1.1, 0.35, 0.05, 0]], click: [['in', 1.0, 0.7, 0, 0]], drop: [['out', 1.0, 0.85, 0, 0]] },
  // DEAD CROW HUNTER: rifle crack + cannon body, rolling thunder tail, raven croak now and then, wingbeats on draw and reload (scratch dch_snd.py)
  dch: { real: 1, files: { crack: 'wav', tail: 'wav', caw: 'wav', in: 'wav', out: 'wav', rack: 'wav', equip: 'wav' },
    shot: [['crack', 1.0, 1.0, 0, 0], ['tail', 1.0, 0.34, 0.015, 0], ['caw', 1.0, 0.05, 0.03, 0]],
    magout: [['out', 1.0, 0.9, 0, 0]], magin: [['in', 1.0, 1.0, 0, 0]], rack: [['rack', 1.0, 0.85, 0, 0]],
    equip: [['equip', 1.0, 0.8, 0, 0]], click: [['caw', 0.9, 0.35, 0, 0]], drop: [['out', 1.0, 0.85, 0, 0]] },
  djd: { real: 1, files: { crack: 'wav', tail: 'wav', hiss: 'wav', in: 'wav', out: 'wav', rack: 'wav', equip: 'wav' },   // Dragonic Jade: deep 12 ga blast + dragon growl tail + acid hiss, heavy pump
    shot: [['crack', 1.0, 1.0, 0, 0], ['tail', 0.96, 0.45, 0.012, 2400], ['hiss', 1.0, 0.18, 0.03, 0]],
    magout: [['out', 0.9, 0.85, 0, 0]], magin: [['in', 0.95, 0.9, 0, 0]], rack: [['rack', 0.95, 0.95, 0, 0]],
    equip: [['equip', 1.0, 0.65, 0, 0], ['hiss', 1.1, 0.15, 0.08, 0]] },
  dyb: { real: 1, files: { crack: 'wav', tail: 'wav', zap: 'wav', in: 'wav', out: 'wav', rack: 'wav', equip: 'wav' },   // Dynabeam: FM arc crack + shock body, crackling coil tail, tube zap
    shot: [['crack', 1.0, 1.0, 0, 0], ['tail', 0.96, 0.4, 0.01, 3000], ['zap', 1.0, 0.15, 0.02, 0]],
    magout: [['out', 1.0, 0.8, 0, 0]], magin: [['in', 1.0, 0.9, 0, 0]], rack: [['rack', 1.0, 0.85, 0, 0]],
    equip: [['equip', 1.0, 0.6, 0, 0], ['zap', 1.1, 0.25, 0.5, 0]], click: [['in', 1.0, 0.7, 0, 0]], drop: [['out', 1.0, 0.85, 0, 0]] },
  xrr: { real: 1, files: { boom: 'wav', whoosh: 'wav', tail: 'wav', spray: 'wav', out: 'wav', load: 'wav', close: 'wav', equip: 'wav', impact: 'wav' },   // EXTREME RADROCKET: punchy rocket + bright whoosh, spray-can hiss, spray-can rattle on equip
    shot: [['boom', 1.0, 1.0, 0, 0], ['whoosh', 1.0, 0.6, 0.01, 0], ['tail', 0.95, 0.45, 0.02, 3000], ['spray', 1.0, 0.2, 0.03, 0]],
    magout: [['out', 1.0, 0.85, 0, 0]], magin: [['load', 1.0, 0.95, 0, 0]], rack: [['close', 1.0, 0.95, 0, 0]], equip: [['equip', 1.0, 0.7, 0, 0]],
    impact: [['impact', 1.0, 1.0, 0, 0]] },
  eac: { real: 1, files: { crack: 'wav', tail: 'wav', zap: 'wav', in: 'wav', out: 'wav', rack: 'wav', equip: 'wav' },   // Electric Accelerator: pitched-up arc crack, short crackle tail, tube zap
    shot: [['crack', 1.0, 1.0, 0, 0], ['tail', 0.96, 0.4, 0.01, 3000], ['zap', 1.0, 0.15, 0.02, 0]],
    magout: [['out', 1.0, 0.8, 0, 0]], magin: [['in', 1.0, 0.9, 0, 0]], rack: [['rack', 1.0, 0.85, 0, 0]],
    equip: [['equip', 1.0, 0.6, 0, 0], ['zap', 1.1, 0.25, 0.5, 0]], click: [['in', 1.0, 0.7, 0, 0]], drop: [['out', 1.0, 0.85, 0, 0]] },
  elk: { real: 1, files: { crack: 'wav', tail: 'wav', zap: 'wav', in: 'wav', out: 'wav', rack: 'wav', equip: 'wav' },   // Enigmatic Luck: deep void crack, reversed suck-back tail + zap
    shot: [['crack', 1.0, 1.0, 0, 0], ['tail', 0.96, 0.4, 0.01, 3000], ['zap', 1.0, 0.15, 0.02, 0]],
    magout: [['out', 1.0, 0.8, 0, 0]], magin: [['in', 1.0, 0.9, 0, 0]], rack: [['rack', 1.0, 0.85, 0, 0]],
    equip: [['equip', 1.0, 0.6, 0, 0], ['zap', 1.1, 0.25, 0.5, 0]], click: [['in', 1.0, 0.7, 0, 0]], drop: [['out', 1.0, 0.85, 0, 0]] },
  fex: { real: 1, files: { boom: 'wav', tail: 'wav', index: 'wav', out: 'wav', load: 'wav', close: 'wav', equip: 'wav', impact: 'wav' },   // Fined Explosives: grenade thoomp + low tail, drum ratchet index
    shot: [['boom', 1.0, 1.0, 0, 0], ['tail', 1.0, 0.45, 0.02, 2500], ['index', 1.0, 0.5, 0.12, 0]],
    magout: [['out', 1.0, 0.85, 0, 0]], magin: [['load', 1.0, 0.95, 0, 0]], rack: [['close', 1.0, 0.95, 0, 0]], equip: [['equip', 1.0, 0.7, 0, 0]],
    impact: [['impact', 1.0, 1.0, 0, 0]] },
  fwk: { real: 1, files: { boom: 'wav', whoosh: 'wav', tail: 'wav', out: 'wav', load: 'wav', rack: 'wav', equip: 'wav', impact: 'wav' },   // Fireworks: 12 ga blast + firework whistle + sparkle, crackling sun-bomb bursts, pump rack
    shot: [['boom', 1.0, 1.0, 0, 0], ['whoosh', 1.1, 0.35, 0.03, 0], ['tail', 1.0, 0.4, 0.2, 0]],
    magout: [['out', 1.0, 0.85, 0, 0]], magin: [['load', 1.0, 0.95, 0, 0]], rack: [['rack', 1.0, 0.95, 0, 0]], equip: [['equip', 1.0, 0.7, 0, 0]],
    impact: [['impact', 1.0, 0.8, 0, 0]] },
  fac: { real: 1, files: { crack: 'wav', tail: 'wav', zap: 'wav', in: 'wav', out: 'wav', rack: 'wav', equip: 'wav' },   // Flaming Accelerator: hot crack + fire-roar tail, flame whoosh
    shot: [['crack', 1.0, 1.0, 0, 0], ['tail', 0.96, 0.4, 0.01, 3000], ['zap', 1.0, 0.15, 0.02, 0]],
    magout: [['out', 1.0, 0.8, 0, 0]], magin: [['in', 1.0, 0.9, 0, 0]], rack: [['rack', 1.0, 0.85, 0, 0]],
    equip: [['equip', 1.0, 0.6, 0, 0], ['zap', 1.1, 0.25, 0.5, 0]], click: [['in', 1.0, 0.7, 0, 0]], drop: [['out', 1.0, 0.85, 0, 0]] },
  // GOD RAY: real shot + cannon body, falling FM ray, thunder crackle; rolling tail with a far choir; canister powers down and back up (scratch gry_snd.py)
  gry: { real: 1, files: { crack: 'wav', tail: 'wav', arc: 'wav', in: 'wav', out: 'wav', rack: 'wav', equip: 'wav' },
    shot: [['crack', 1.0, 1.0, 0, 0], ['tail', 1.0, 0.32, 0.02, 0], ['arc', 1.0, 0.16, 0.05, 0]],
    magout: [['out', 1.0, 0.9, 0, 0]], magin: [['in', 1.0, 1.0, 0, 0]], rack: [['rack', 1.0, 0.85, 0, 0]],
    equip: [['equip', 1.0, 0.75, 0, 0]], click: [['arc', 1.0, 0.4, 0, 0]], drop: [['out', 1.0, 0.85, 0, 0]] },
  gsx: { real: 1, files: { crack: 'wav', tail: 'wav', roar: 'wav', in: 'wav', out: 'wav', rack: 'wav', equip: 'wav' },   // Godslayer GX: heavy sniper crack + arc snap, electric hum, long tail, heavy bolt 0.62 s after the shot
    shot: [['crack', 1.0, 1.0, 0, 0], ['tail', 0.97, 0.42, 0.012, 3600], ['roar', 1.0, 0.22, 0.03, 0], ['rack', 0.95, 0.75, 0.62, 0]],
    magout: [['out', 0.95, 0.85, 0, 0]], magin: [['in', 0.95, 0.9, 0, 0]], rack: [['rack', 0.95, 0.9, 0, 0]],
    equip: [['equip', 1.0, 0.6, 0, 0], ['roar', 1.1, 0.35, 0.05, 0]], click: [['in', 1.0, 0.7, 0, 0]], drop: [['out', 1.0, 0.85, 0, 0]] },
  hlj: { real: 1, files: { crack: 'wav', tail: 'wav', zap: 'wav', in: 'wav', out: 'wav', rack: 'wav', equip: 'wav' },   // Hallelujah: heavy revolver boom, bright choir-bell ring tail, holy-fire whoosh
    shot: [['crack', 1.0, 1.0, 0, 0], ['tail', 0.96, 0.4, 0.01, 3000], ['zap', 1.0, 0.15, 0.02, 0]],
    magout: [['out', 1.0, 0.8, 0, 0]], magin: [['in', 1.0, 0.9, 0, 0]], rack: [['rack', 1.0, 0.85, 0, 0]],
    equip: [['equip', 1.0, 0.6, 0, 0], ['zap', 1.1, 0.25, 0.5, 0]], click: [['in', 1.0, 0.7, 0, 0]], drop: [['out', 1.0, 0.85, 0, 0]] },
  jjr: { real: 1, files: { crack: 'wav', tail: 'wav', zap: 'wav', in: 'wav', out: 'wav', rack: 'wav', equip: 'wav' },   // Jumping Jackrabbit: three real rifles on one instant, a struck coil spring singing under every action
    shot: [['crack', 1.0, 1.0, 0, 0], ['tail', 0.96, 0.4, 0.01, 3000], ['zap', 1.0, 0.15, 0.02, 0]],
    magout: [['out', 1.0, 0.8, 0, 0]], magin: [['in', 1.0, 0.9, 0, 0]], rack: [['rack', 1.0, 0.85, 0, 0]],
    equip: [['equip', 1.0, 0.6, 0, 0], ['zap', 1.1, 0.25, 0.5, 0]], click: [['in', 1.0, 0.7, 0, 0]], drop: [['out', 1.0, 0.85, 0, 0]] },
  kgk: { real: 1, files: { crack: 'wav', tail: 'wav', roar: 'wav', in: 'wav', out: 'wav', rack: 'wav', equip: 'wav' },   // Kingkiller GX: heavy sniper crack + arc snap, electric hum, long tail, heavy bolt 0.62 s after the shot
    shot: [['crack', 1.0, 1.0, 0, 0], ['tail', 0.97, 0.42, 0.012, 3600], ['roar', 1.0, 0.22, 0.03, 0], ['rack', 0.95, 0.75, 0.62, 0]],
    magout: [['out', 0.95, 0.85, 0, 0]], magin: [['in', 0.95, 0.9, 0, 0]], rack: [['rack', 0.95, 0.9, 0, 0]],
    equip: [['equip', 1.0, 0.6, 0, 0], ['roar', 1.1, 0.35, 0.05, 0]], click: [['in', 1.0, 0.7, 0, 0]], drop: [['out', 1.0, 0.85, 0, 0]] },
  ltl: { real: 1, files: { boom: 'wav', whoosh: 'wav', tail: 'wav', out: 'wav', load: 'wav', rack: 'wav', equip: 'wav', impact: 'wav' },   // Let There Be Light: 12 ga blast + roaring flame whoosh out of the vents, fire crackle tail, pump rack
    shot: [['boom', 1.0, 1.0, 0, 0], ['whoosh', 1.1, 0.35, 0.03, 0], ['tail', 1.0, 0.4, 0.2, 0]],
    magout: [['out', 1.0, 0.85, 0, 0]], magin: [['load', 1.0, 0.95, 0, 0]], rack: [['rack', 1.0, 0.95, 0, 0]], equip: [['equip', 1.0, 0.7, 0, 0]],
    impact: [['impact', 1.0, 0.8, 0, 0]] },
  lnh: { real: 1, files: { crack: 'wav', tail: 'wav', roar: 'wav', in: 'wav', out: 'wav', rack: 'wav', equip: 'wav' },   // Lionhunter GX: heavy sniper crack + arc snap, electric hum, long tail, heavy bolt 0.62 s after the shot
    shot: [['crack', 1.0, 1.0, 0, 0], ['tail', 0.97, 0.42, 0.012, 3600], ['roar', 1.0, 0.22, 0.03, 0], ['rack', 0.95, 0.75, 0.62, 0]],
    magout: [['out', 0.95, 0.85, 0, 0]], magin: [['in', 0.95, 0.9, 0, 0]], rack: [['rack', 0.95, 0.9, 0, 0]],
    equip: [['equip', 1.0, 0.6, 0, 0], ['roar', 1.1, 0.35, 0.05, 0]], click: [['in', 1.0, 0.7, 0, 0]], drop: [['out', 1.0, 0.85, 0, 0]] },
  lsw: { real: 1, files: { crack: 'wav', tail: 'wav', zap: 'wav', in: 'wav', out: 'wav', rack: 'wav', equip: 'wav' },   // Liteshow: bright gilded SMG snap + crystal chime, short tail
    shot: [['crack', 1.0, 1.0, 0, 0], ['tail', 0.96, 0.4, 0.01, 3000], ['zap', 1.0, 0.15, 0.02, 0]],
    magout: [['out', 1.0, 0.8, 0, 0]], magin: [['in', 1.0, 0.9, 0, 0]], rack: [['rack', 1.0, 0.85, 0, 0]],
    equip: [['equip', 1.0, 0.6, 0, 0], ['zap', 1.1, 0.25, 0.5, 0]], click: [['in', 1.0, 0.7, 0, 0]], drop: [['out', 1.0, 0.85, 0, 0]] },
  mgc: { real: 1, files: { shot: 'magma_shot.wav', roar: 'magma_roar.wav', tail: 'magma_tail.wav', splat0: 'magma_splat0.wav', splat1: 'magma_splat1.wav', splat2: 'magma_splat2.wav', out: 'magma_out.wav', load: 'magma_load.wav', rack: 'magma_rack.wav', equip: 'magma_equip.wav' },   // Magma Cannon (Sonniss GDC): wet volcanic thump, roaring globs, Kilauea lava crackle; mud splat + sizzle where they land (mkmagma.py)
    shot: [['shot', 1.0, 1.15, 0, 0], ['roar', 1.0, 0.5, 0.05, 0], ['tail', 1.0, 0.38, 0.22, 0]],
    magout: [['out', 1.0, 0.85, 0, 0]], magin: [['load', 1.0, 0.95, 0, 0]], rack: [['rack', 1.0, 0.95, 0, 0]], equip: [['equip', 1.0, 0.7, 0, 0]],
    impact: [['splat0', 1.0, 0.8, 0, 0]] },
  mdw: { real: 1, files: { crack: 'wav', tail: 'wav', zap: 'wav', in: 'wav', out: 'wav', rack: 'wav', equip: 'wav' },   // Medal Of War: hard military carbine crack, tight bolt clack, short tail
    shot: [['crack', 1.0, 1.0, 0, 0], ['tail', 0.96, 0.4, 0.01, 3000], ['zap', 1.0, 0.15, 0.02, 0]],
    magout: [['out', 1.0, 0.8, 0, 0]], magin: [['in', 1.0, 0.9, 0, 0]], rack: [['rack', 1.0, 0.85, 0, 0]],
    equip: [['equip', 1.0, 0.6, 0, 0], ['zap', 1.1, 0.25, 0.5, 0]], click: [['in', 1.0, 0.7, 0, 0]], drop: [['out', 1.0, 0.85, 0, 0]] },
  mgd: { real: 1, files: { crack: 'wav', tail: 'wav', zap: 'wav', in: 'wav', out: 'wav', rack: 'wav', equip: 'wav' },   // Mega Death: deep void FM thump + growl + arc crack, capsule hum tail, heavy capsule swap
    shot: [['crack', 1.0, 1.0, 0, 0], ['tail', 0.96, 0.4, 0.01, 2600], ['zap', 1.0, 0.2, 0.02, 0]],
    magout: [['out', 1.0, 0.8, 0, 0]], magin: [['in', 1.0, 0.9, 0, 0]], rack: [['rack', 1.0, 0.85, 0, 0]],
    equip: [['equip', 1.0, 0.6, 0, 0], ['zap', 0.9, 0.25, 0.5, 0]], click: [['in', 1.0, 0.7, 0, 0]], drop: [['out', 1.0, 0.85, 0, 0]] },
  msd: { real: 1, files: { boom: 'wav', whoosh: 'wav', tail: 'wav', zap: 'wav', out: 'wav', load: 'wav', close: 'wav', equip: 'wav', impact: 'wav', roar: 'wav' },   // Monsterous Destroyer: low hit + dragon growl + rocket hiss, shell drop/load + latch
    shot: [['boom', 1.0, 1.0, 0, 0], ['whoosh', 0.9, 0.6, 0.01, 0], ['tail', 0.9, 0.45, 0.02, 3000], ['zap', 1.0, 0.18, 0, 0], ['roar', 1.1, 0.25, 0.05, 0]],
    magout: [['out', 0.9, 0.85, 0, 0]], magin: [['load', 0.9, 0.95, 0, 0]], rack: [['close', 0.9, 0.95, 0, 0]], equip: [['equip', 0.9, 0.7, 0, 0], ['roar', 1.0, 0.35, 0.15, 0]],
    impact: [['impact', 0.95, 1.0, 0, 0]] },
  // PLUNDERER'S TREASURE: real PPSh + Carl Gustav + 1911 on one instant, brass ring, wheel ratchet, treasure coins in the reload (mixed by scratch plt_snd.py)
  plt: { real: 1, files: { crack: 'wav', ring: 'wav', tail: 'wav', in: 'wav', out: 'wav', rack: 'wav', wheel: 'wav', equip: 'wav' },
    shot: [['crack', 1.0, 1.0, 0, 0], ['ring', 1.0, 0.13, 0.004, 0], ['tail', 0.97, 0.36, 0.01, 0]],
    magout: [['out', 1.0, 0.9, 0, 0]], magin: [['in', 1.0, 1.0, 0, 0]], rack: [['rack', 1.0, 0.85, 0, 0], ['wheel', 1.0, 0.5, 0.2, 0]],
    equip: [['equip', 1.0, 0.75, 0, 0]], click: [['in', 1.0, 0.7, 0, 0]], drop: [['out', 1.0, 0.85, 0, 0]] },
  pbl: { real: 1, files: { shot: 'void_shot.wav', roar: 'void_roar.wav', tail: 'void_tail.wav', fly: 'void_fly.wav', pull: 'void_pull.wav', blast: 'void_blast.wav', out: 'void_out.wav', load: 'void_load.wav', close: 'void_close.wav', equip: 'void_equip.wav' },   // Portable Black Launcher (Sonniss GDC): sub implosion, portal wind in flight, drain suction that swells and cuts dead, warped plasma blast (mkvoid.py)
    shot: [['shot', 1.0, 1.1, 0, 0], ['roar', 1.0, 0.5, 0.04, 0], ['tail', 1.0, 0.35, 0.2, 0]],
    magout: [['out', 1.0, 0.85, 0, 0]], magin: [['load', 1.0, 0.95, 0, 0]], rack: [['close', 1.0, 0.95, 0, 0]], equip: [['equip', 1.0, 0.7, 0, 0]],
    impact: [['blast', 1.0, 0.7, 0, 0]] },
  rmp: { real: 1, files: { crack: 'wav', tail: 'wav', flame: 'wav', coil: 'wav', in: 'wav', out: 'wav', rack: 'wav', equip: 'wav' },   // Ramparter: heavy sniper crack + gold ring, fire burst, coil recharge whine, bolt 0.6 s after
    shot: [['crack', 1.0, 1.0, 0, 0], ['tail', 0.97, 0.42, 0.012, 3600], ['flame', 1.0, 0.3, 0.02, 0], ['coil', 1.0, 0.22, 0.25, 0], ['rack', 0.95, 0.75, 0.62, 0]],
    magout: [['out', 0.95, 0.85, 0, 0]], magin: [['in', 0.95, 0.9, 0, 0]], rack: [['rack', 0.95, 0.9, 0, 0]],
    equip: [['equip', 1.0, 0.6, 0, 0]], click: [['in', 1.0, 0.7, 0, 0]], drop: [['out', 1.0, 0.85, 0, 0]] },
  rhg: { real: 1, files: { crack: 'wav', tail: 'wav', heat: 'wav', in: 'wav', out: 'wav', rack: 'wav', equip: 'wav' },   // Red Hot Gun: rifle crack + flame burst, hot-metal sizzle tail, heat hiss
    shot: [['crack', 1.0, 1.0, 0, 0], ['tail', 0.96, 0.4, 0.01, 2600], ['heat', 1.0, 0.18, 0.03, 0]],
    magout: [['out', 1.0, 0.8, 0, 0]], magin: [['in', 1.0, 0.9, 0, 0]], rack: [['rack', 1.0, 0.85, 0, 0]],
    equip: [['equip', 1.0, 0.6, 0, 0]], click: [['in', 1.0, 0.7, 0, 0]], drop: [['out', 1.0, 0.85, 0, 0]] },
  smr: { real: 1, files: { crack: 'wav', tail: 'wav', twang: 'wav', gear: 'wav', in: 'wav', out: 'wav', rack: 'wav', equip: 'wav' },   // Saint Marching: cannon thump + bowstring twang, amber hum tail, cylinder gear ratchet
    shot: [['crack', 1.0, 1.0, 0, 0], ['twang', 1.0, 0.5, 0.0, 0], ['tail', 0.96, 0.4, 0.01, 3000], ['gear', 1.0, 0.4, 0.25, 0]],
    magout: [['out', 1.0, 0.8, 0, 0]], magin: [['in', 1.0, 0.9, 0, 0]], rack: [['rack', 1.0, 0.85, 0, 0]],
    equip: [['equip', 1.0, 0.6, 0, 0], ['gear', 1.1, 0.35, 0.3, 0]], click: [['in', 1.0, 0.7, 0, 0]], drop: [['out', 1.0, 0.85, 0, 0]] },
  sep: { real: 1, files: { boom: 'wav', whoosh: 'wav', tail: 'wav', drill: 'wav', out: 'wav', load: 'wav', close: 'wav', equip: 'wav', impact: 'wav' },   // Simon's EPL: heavy thump + spinning drill whine, rocky rumble tail, drum ratchet
    shot: [['boom', 1.0, 1.0, 0, 0], ['whoosh', 0.9, 0.6, 0.01, 0], ['tail', 0.9, 0.45, 0.02, 3000], ['drill', 1.0, 0.35, 0, 0]],
    magout: [['out', 0.9, 0.85, 0, 0]], magin: [['load', 0.9, 0.95, 0, 0]], rack: [['close', 0.9, 0.95, 0, 0]], equip: [['equip', 0.9, 0.7, 0, 0], ['drill', 1.2, 0.2, 0.1, 0]],
    impact: [['impact', 0.95, 1.0, 0, 0]] },
  smw: { real: 1, files: { crack: 'wav', tail: 'wav', zap: 'wav', in: 'wav', out: 'wav', rack: 'wav', equip: 'wav' },   // Something Wonderful: suppressed thup + slide clack, violet plasma purr, glassy chime on equip
    shot: [['crack', 1.0, 1.0, 0, 0], ['tail', 0.97, 0.35, 0.01, 3000], ['zap', 1.0, 0.22, 0.0, 0]],
    magout: [['out', 1.0, 0.8, 0, 0]], magin: [['in', 1.0, 0.9, 0, 0]], rack: [['rack', 1.0, 0.85, 0, 0]],
    equip: [['equip', 1.0, 0.6, 0, 0], ['zap', 0.8, 0.2, 0.3, 0]], click: [['in', 1.0, 0.7, 0, 0]], drop: [['out', 1.0, 0.85, 0, 0]] },
  sdr: { real: 1, files: { crack: 'wav', tail: 'wav', soul: 'wav', gear: 'wav', in: 'wav', out: 'wav', rack: 'wav', equip: 'wav' },   // Souldrainer: magnum boom, reverse soul inhale + hollow moan, brass cylinder ratchet
    shot: [['crack', 1.0, 1.0, 0, 0], ['soul', 1.0, 0.4, 0.05, 0], ['tail', 0.96, 0.4, 0.01, 3000], ['gear', 1.0, 0.35, 0.22, 0]],
    magout: [['out', 1.0, 0.8, 0, 0]], magin: [['in', 1.0, 0.9, 0, 0]], rack: [['rack', 1.0, 0.85, 0, 0]],
    equip: [['equip', 1.0, 0.6, 0, 0], ['gear', 1.05, 0.35, 0.3, 0]], click: [['in', 1.0, 0.7, 0, 0]], drop: [['out', 1.0, 0.85, 0, 0]] },
  spd: { real: 1, files: { crack: 'wav', snap: 'wav', tail: 'wav', charge: 'wav', in: 'wav', out: 'wav', rack: 'wav', equip: 'wav' },   // Speedster: suppressed thump + coil snap, crackle tail, capacitor whine
    shot: [['crack', 1.0, 0.95, 0, 0], ['snap', 1.0, 0.42, 0.004, 0], ['tail', 1.0, 0.2, 0.02, 4000]],
    magout: [['out', 1.0, 0.8, 0, 0]], magin: [['in', 1.0, 0.9, 0, 0], ['charge', 1.0, 0.4, 0.12, 0]], rack: [['rack', 1.0, 0.85, 0, 0]],
    equip: [['equip', 1.0, 0.6, 0, 0]], click: [['in', 1.2, 0.5, 0, 0]], drop: [['out', 1.0, 0.85, 0, 0]] },
  sgn: { real: 1, files: { crack: 'wav', flare: 'wav', tail: 'wav', core: 'wav', in: 'wav', out: 'wav', rack: 'wav', equip: 'wav' },   // Sungun: solar boom + fire roar, ember tail, core dims and re-ignites
    shot: [['crack', 1.0, 1.0, 0, 0], ['flare', 1.0, 0.5, 0.015, 0], ['tail', 1.0, 0.36, 0.03, 4000]],
    magout: [['out', 1.0, 0.8, 0, 0]], magin: [['in', 1.0, 0.9, 0, 0], ['core', 1.0, 0.45, 0.1, 0]], rack: [['rack', 1.0, 0.85, 0, 0]],
    equip: [['equip', 1.0, 0.6, 0, 0]], click: [['in', 1.1, 0.5, 0, 0]], drop: [['out', 1.0, 0.85, 0, 0]] },
  obr: { real: 1, files: { crack: 'wav', tail: 'wav', in: 'wav', out: 'wav', rack: 'wav', equip: 'wav', spin: 'wav' },   // One Barrel: single heavy breech shot + capacitor whine
    shot: [['crack', 0.8, 1.0, 0, 0], ['tail', 0.72, 0.65, 0.012, 1900]],
    magout: [['out', 1.0, 0.8, 0, 0], ['spin', 1.0, 0.45, 0.06, 0]], rack: [['rack', 1.0, 0.85, 0, 0], ['spin', 0.85, 0.4, 0.1, 0]],
    equip: [['equip', 1.0, 0.6, 0, 0], ['rack', 1.15, 0.35, 0.08, 0]],
    click: [['in', 1.2, 0.7, 0, 0]], drop: [['out', 1.05, 0.85, 0, 0], ['spin', 1.2, 0.35, 0.05, 0]] },
  tmu: { real: 1, files: { crack: 'time_crack.wav', tail: 'time_tail.wav', tick: 'time_tick.wav', in: 'time_in.wav', out: 'time_out.wav', rack: 'time_rack.wav', rewind: 'time_rewind.wav', equip: 'time_equip.wav' },   // Times Up (Sonniss GDC): energy bolt over a revolver crack, real chronometer ticks, chime tail, tape-rewind reload (mktime.py)
    shot: [['crack', 1.0, 1.0, 0, 0], ['tail', 1.0, 0.22, 0.03, 0], ['tick', 1.0, 0.16, 0.1, 0]],
    magout: [['out', 1.0, 0.8, 0, 0], ['rewind', 1.0, 0.4, 0.05, 0]], magin: [['in', 1.0, 0.9, 0, 0]], rack: [['rack', 1.0, 0.85, 0, 0]],
    equip: [['equip', 1.0, 0.65, 0, 0]], click: [['tick', 1.0, 0.6, 0, 0]], drop: [['out', 1.0, 0.85, 0, 0]] },
  nhk: { real: 1, files: { crack: 'hawk_crack.wav', tail: 'hawk_tail.wav', cry: 'hawk_cry.wav', open: 'hawk_open.wav', dump: 'hawk_dump.wav', load: 'hawk_load.wav', close: 'hawk_close.wav', equip: 'hawk_equip.wav' },   // Nighthawk (Sonniss GDC): Barrett .338 sniper crack on a .44 Magnum body, an eagle's cry riding the echo, real revolver cylinder foley (mkhawk.py)
    shot: [['crack', 1.0, 1.0, 0, 0], ['tail', 1.0, 0.45, 0.015, 0], ['cry', 1.0, 0.09, 0.16, 0]],
    click: [['open', 1.0, 0.8, 0, 0]], drop: [['dump', 1.0, 0.8, 0, 0]], magout: [['open', 1.0, 0.8, 0, 0]], magin: [['load', 1.0, 0.9, 0, 0]], rack: [['close', 1.0, 0.95, 0, 0]],
    equip: [['equip', 1.0, 0.65, 0, 0]] },
  cif: { real: 1, files: { crack: 'wav', tail: 'ogg', in: 'wav', out: 'wav', rack: 'wav', equip: 'ogg', spin: 'wav' },
    shot: [['crack', 0.92, 1.0, 0, 0], ['tail', 0.8, 0.55, 0.01, 2600]],
    magout: [['out', 1.0, 0.8, 0, 0], ['spin', 1.1, 0.4, 0.05, 0]], rack: [['rack', 1.2, 0.8, 0, 0], ['spin', 0.9, 0.5, 0.08, 0]],
    equip: [['equip', 0.8, 0.6, 0, 0], ['spin', 1.0, 0.35, 0.05, 0]],
    click: [['in', 1.35, 0.7, 0, 0]], drop: [['out', 1.0, 0.85, 0, 0], ['spin', 1.25, 0.3, 0.04, 0]],   // latch thumbed, crane out + ejector stroke
    magin: [['in', 0.85, 0.95, 0, 0]], cloth: [['spin', 1.6, 0.18, 0, 1800]] },                       // speedloader seats / hand moves
  csw: { real: 1, files: { crack: 'wav', tail: 'wav', in: 'wav', out: 'wav', rack: 'wav', equip: 'wav', flick: 'mp3', stop: 'ogg', win: 'mp3', lose: 'mp3' },
    shot: [['crack', 1.0, 1.0, 0, 0], ['tail', 0.95, 0.35, 0.012, 3600]],
    magout: [['out', 1.0, 0.8, 0, 0]], magin: [['in', 1.0, 0.9, 0, 0]], rack: [['rack', 1.0, 0.9, 0, 0]], equip: [['equip', 1.0, 0.6, 0, 0], ['flick', 1.2, 0.3, 0.1, 0]],
    flick: [['flick', 1.0, 0.55, 0, 0], ['rack', 1.6, 0.25, 0, 0]], stop: [['stop', 1.1, 0.7, 0, 0]], win: [['win', 1.0, 0.8, 0, 0]], lose: [['lose', 1.0, 0.8, 0, 0]], cloth: [['out', 0.8, 0.3, 0, 0]] },
  mbz: { real: 1, files: { crack: 'wav', tail: 'wav', in: 'wav', out: 'wav', rack: 'wav', equip: 'wav', spin: 'wav' },   // Moar Booletz: Wav Junction 12 ga shotgun fire + tail, pump rack, safety-switch drum clacks
    shot: [['crack', 0.95, 1.0, 0, 0], ['tail', 0.95, 0.45, 0.01, 2600], ['spin', 1.2, 0.18, 0.05, 0]],
    magout: [['out', 0.9, 0.85, 0, 0], ['spin', 0.8, 0.35, 0.06, 0]], magin: [['in', 0.92, 0.9, 0, 0], ['spin', 0.9, 0.3, 0.04, 0]], rack: [['rack', 0.95, 0.95, 0, 0]],
    equip: [['equip', 0.85, 0.65, 0, 0], ['spin', 0.9, 0.3, 0.06, 0]] },
  vld: { real: 1, files: { crack: 'wav', tail: 'wav', in: 'wav', out: 'wav', rack: 'wav', equip: 'wav', spin: 'wav' },   // Vile Lead: Super Thump M1919 belt-fed crack + tail, MG 42 top-cover clacks
    shot: [['crack', 0.95, 1.0, 0, 0], ['tail', 0.9, 0.32, 0.01, 3000]],
    magout: [['out', 0.9, 0.85, 0, 0], ['spin', 0.8, 0.35, 0.06, 0]], magin: [['in', 0.92, 0.9, 0, 0], ['spin', 0.9, 0.3, 0.04, 0]], rack: [['rack', 0.9, 0.95, 0, 0]],
    equip: [['equip', 0.85, 0.65, 0, 0], ['spin', 0.9, 0.3, 0.06, 0]] },
  ckm: { real: 1, files: { crack: 'wav', tail: 'wav', clank: 'ogg', in: 'wav', out: 'wav', rack: 'wav', equip: 'wav' },
    shot: [['crack', 0.9, 0.95, 0, 0], ['tail', 0.85, 0.35, 0.012, 3200], ['clank', 1.2, 0.1, 0.02, 0]],
    magout: [['out', 0.9, 0.85, 0, 0]], magin: [['in', 0.92, 0.9, 0, 0]], rack: [['rack', 0.85, 0.95, 0, 0], ['clank', 0.9, 0.3, 0.05, 0]], equip: [['equip', 0.9, 0.65, 0, 0], ['clank', 0.8, 0.35, 0.08, 0]] },
  mlw: { real: 1, files: { crack: 'wav', tail: 'wav', glitch: 'ogg', in: 'wav', out: 'wav', rack: 'wav', equip: 'wav' },
    shot: [['crack', 1.04, 0.9, 0, 0], ['tail', 1.0, 0.25, 0.01, 4200], ['glitch', 1.4, 0.08, 0.0, 0]],
    magout: [['out', 1.0, 0.8, 0, 0]], magin: [['in', 1.05, 0.9, 0, 0]], rack: [['rack', 1.05, 0.9, 0, 0]], equip: [['equip', 1.0, 0.6, 0, 0], ['glitch', 0.9, 0.3, 0.05, 0]] },
  // SLEEPING JOE: Mosin bolt-rifle crack + Tikka tail + void hum; bolt cycle 0.55 s after the shot
  slj: { real: 1, files: { crack: 'wav', tail: 'wav', void: 'ogg', in: 'wav', out: 'wav', rack: 'wav', equip: 'ogg' },
    shot: [['crack', 0.95, 1.0, 0, 0], ['tail', 0.9, 0.45, 0.015, 2400], ['void', 0.8, 0.3, 0.0, 0], ['rack', 1.0, 0.55, 0.55, 0]],
    magout: [['out', 1.0, 0.85, 0, 0]], magin: [['in', 0.95, 0.9, 0, 0]], rack: [['rack', 1.0, 0.9, 0, 0]], equip: [['equip', 1.0, 0.6, 0, 0], ['rack', 1.1, 0.35, 0.15, 0]] },
  // KING CANNON: 1911 crack + tail, roaring sci-fi hum sweetener, slide rack
  kgc: { real: 1, files: { crack: 'king_crack.wav', tail: 'king_tail.wav', roar: 'king_roar.wav', growl: 'king_growl.wav', in: 'king_in.wav', out: 'king_out.wav', rack: 'king_rack.wav', equip: 'king_equip.wav' },   // King Cannon (Sonniss GDC): .50 pistol + howitzer + autocannon, the lion roars with the shot, coins and drawn steel in the handling (mkking.py)
    shot: [['crack', 1.0, 1.0, 0, 0], ['roar', 1.0, 0.34, 0.03, 0], ['tail', 1.0, 0.4, 0.02, 0]],
    magout: [['out', 1.0, 0.85, 0, 0]], magin: [['in', 1.0, 0.95, 0, 0]], rack: [['rack', 1.0, 0.9, 0, 0], ['growl', 1.0, 0.3, 0.1, 0]],
    equip: [['equip', 1.0, 0.65, 0, 0], ['growl', 1.05, 0.28, 0.25, 0]], drop: [['out', 1.0, 0.85, 0, 0]] },
  // HEADHUNTER: Arisaka bolt-rifle crack + second take as tail, faint coil hum; shotgun-cock as the bolt cycle 0.45 s after each shot
  hhr: { real: 1, files: { crack: 'wav', tail: 'wav', hum: 'ogg', in: 'wav', out: 'wav', rack: 'wav', equip: 'ogg' },
    shot: [['crack', 1.0, 0.95, 0, 0], ['tail', 0.95, 0.35, 0.012, 3200], ['hum', 1.3, 0.08, 0.0, 0], ['rack', 1.15, 0.55, 0.45, 0]],
    magout: [['out', 1.0, 0.85, 0, 0]], magin: [['in', 0.95, 0.9, 0, 0]], rack: [['rack', 1.0, 0.9, 0, 0]], equip: [['equip', 1.0, 0.6, 0, 0], ['rack', 1.1, 0.35, 0.12, 0]] },
  // ELECTROSTATIC: heavy Carl Gustav crack + its room tail, loud electric zap layered on every shot; capacitor zap on rack/equip
  ems: { real: 1, files: { crack: 'wav', tail: 'wav', zap: 'ogg', in: 'wav', out: 'wav', rack: 'wav', equip: 'ogg' },
    shot: [['crack', 1.1, 0.8, 0, 0], ['tail', 1.0, 0.35, 0.015, 3000], ['zap', 1.0, 0.35, 0.0, 0]],
    magout: [['out', 0.95, 0.85, 0, 0]], magin: [['in', 0.9, 0.9, 0, 0]], rack: [['rack', 1.0, 0.85, 0, 0], ['zap', 1.4, 0.25, 0.03, 0]], equip: [['equip', 1.0, 0.65, 0, 0], ['zap', 1.2, 0.2, 0.1, 0]] },
  // DELTA: tight AR-15 crack + second AR take as room tail + short cyan energy zap; pistol/AR reload foley
  dlt: { real: 1, files: { crack: 'wav', tail: 'wav', zap: 'ogg', in: 'wav', out: 'wav', rack: 'wav', equip: 'ogg' },
    shot: [['crack', 1.05, 0.9, 0, 0], ['tail', 1.0, 0.28, 0.012, 4200], ['zap', 1.6, 0.08, 0.0, 0]],
    magout: [['out', 1.05, 0.85, 0, 0]], magin: [['in', 1.0, 0.9, 0, 0]], rack: [['rack', 1.1, 0.9, 0, 0], ['zap', 1.9, 0.1, 0.03, 0]], equip: [['equip', 1.0, 0.6, 0, 0], ['rack', 1.2, 0.3, 0.12, 0]] },
  // BLACK HUNTER: dry SKS crack + .300 Blackout room tail + low void hum sweetener; AR mag foley, shotgun-cock bolt rack
  bhn: { real: 1, files: { crack: 'wav', tail: 'wav', void: 'ogg', in: 'wav', out: 'wav', rack: 'wav', equip: 'ogg' },
    shot: [['crack', 0.96, 0.95, 0, 0], ['tail', 0.9, 0.35, 0.012, 3400], ['void', 1.5, 0.1, 0.0, 0]],
    magout: [['out', 1.0, 0.85, 0, 0]], magin: [['in', 0.95, 0.9, 0, 0]], rack: [['rack', 1.1, 0.9, 0, 0], ['void', 1.8, 0.12, 0.04, 0]], equip: [['equip', 1.0, 0.6, 0, 0], ['rack', 1.15, 0.35, 0.12, 0]] },
  bjx: { real: 1, files: { crack: 'wav', tail: 'wav', burn: 'ogg', in: 'wav', out: 'wav', rack: 'wav', equip: 'wav' },
    shot: [['crack', 1.0, 0.95, 0, 0], ['tail', 0.96, 0.3, 0.012, 3800], ['burn', 1.3, 0.07, 0.01, 0]],
    magout: [['out', 0.95, 0.8, 0, 0]], magin: [['in', 1.0, 0.9, 0, 0]], rack: [['rack', 0.95, 0.9, 0, 0]], equip: [['equip', 0.95, 0.65, 0, 0], ['rack', 1.1, 0.35, 0.1, 0]] },
  // BOOMNIMYTE: low-frequency launch thump + rod whoosh as the rocket leaves + room tail + capacitor zap from the star core; crunch on impact
  bnm: { real: 1, files: { boom: 'ogg', whoosh: 'wav', tail: 'wav', zap: 'ogg', out: 'wav', load: 'mp3', close: 'mp3', equip: 'wav', impact: 'ogg' },
    shot: [['boom', 1.0, 1.0, 0, 0], ['whoosh', 0.8, 0.6, 0.01, 0], ['tail', 0.85, 0.4, 0.02, 3200], ['zap', 0.9, 0.18, 0, 0]],
    magout: [['out', 0.8, 0.85, 0, 0]], magin: [['load', 0.85, 0.95, 0, 0]], rack: [['close', 0.85, 0.95, 0, 0], ['zap', 1.2, 0.15, 0.05, 0]], equip: [['equip', 0.85, 0.7, 0, 0], ['zap', 1.0, 0.2, 0.1, 0]],
    impact: [['impact', 0.9, 1.0, 0, 0]] },
  // KRAKATOA: slow deep launch thump, long tube whoosh, room tail and a low lava burn under it
  krk: { real: 1, files: { boom: 'mgc_boom.wav', whoosh: 'mgc_whoosh.wav', tail: 'mgc_tail.wav', out: 'mgc_out.wav', load: 'mgc_load.wav', close: 'mgc_close.wav', equip: 'mgc_equip.wav', impact: 'mgc_impact.wav', burn: 'bjx_burn.ogg' },
    shot: [['boom', 0.84, 0.95, 0, 0], ['whoosh', 0.72, 0.55, 0.015, 0], ['tail', 0.8, 0.4, 0.02, 2800], ['burn', 0.7, 0.12, 0.03, 0]],
    magout: [['out', 0.75, 0.8, 0, 0]], magin: [['load', 0.78, 0.9, 0, 0]], rack: [['close', 0.8, 0.9, 0, 0]], equip: [['equip', 0.8, 0.65, 0, 0], ['burn', 0.9, 0.08, 0.1, 0]],
    impact: [['impact', 0.8, 0.95, 0, 0]] },
  // ---- Mythic guns: real recordings (CC0 Free Firearm Sound Library + airsoft/equipment foley), layered like AAA shooters:
  //      body (close dry shot) + punch (subKick) + tail (room recording, separate) + mech (the gun's own action) + one quiet signature sweetener
  // ABSOLUTE COLD: dry Mosin Nagant crack, long Tikka room tail, heavy bolt cycled 0.62 s after the shot, faint ice crack
  abc: { real: 1, files: { crack2: 'wav', tail: 'wav', bolt: 'mp3', crack: 'wav', out: 'wav', in: 'wav', equip: 'wav' },
    shot: [['crack2', 1.0, 1.0, 0, 0], ['tail', 0.97, 0.42, 0.012, 4200], ['crack', 1.5, 0.1, 0.02, 0], ['bolt', 0.92, 0.75, 0.62, 0]],
    magout: [['out', 0.95, 0.85, 0, 0]], magin: [['in', 0.95, 0.9, 0, 0]], rack: [['bolt', 0.92, 0.9, 0, 0]], equip: [['equip', 0.9, 0.6, 0, 0], ['bolt', 1.0, 0.35, 0.08, 0]] },
  // BEAM OF KELPA-67: short dry AR-15 snap (clean at full auto), light AR tail, faint capacitor zap under it
  bok: { real: 1, files: { snap: 'wav', tail: 'wav', zap: 'ogg', out: 'wav', in: 'wav', rack: 'wav', equip: 'wav' },
    shot: [['snap', 1.0, 0.95, 0, 0], ['tail', 1.02, 0.22, 0.01, 3600], ['zap', 1.6, 0.08, 0.004, 0]],
    magout: [['out', 0.86, 0.85, 0, 0]], magin: [['in', 0.84, 0.95, 0, 0]], rack: [['rack', 0.8, 0.95, 0, 0]], equip: [['equip', 1.05, 0.7, 0, 0]] },
  // reloads use a real handgun reload (mag drop / insert / slide, CC0 zer0_sol) and a real pump shotgun foley pack (rack, shells in)
  // SHOOTIN RAWKET: three real big-bore revolver/lever shots on one instant, the micro-rocket motor lights and tears away, dark tail, then the
  // cylinder indexes and the hammer cocks; impact = full explosion with sub drop and falling debris (mixed by scratch srk_snd.py)
  srk: { real: 1, files: { crack: 'wav', ignite: 'wav', tail: 'wav', index: 'wav', hammer: 'wav', out: 'wav', drop: 'wav', in: 'wav', spin: 'wav', close: 'wav', equip: 'wav', impact: 'wav' },
    shot: [['crack', 1.0, 1.0, 0, 0], ['ignite', 1.0, 0.4, 0.04, 0], ['tail', 1.0, 0.5, 0.05, 0], ['index', 1.0, 0.42, 0.15, 0], ['hammer', 1.0, 0.4, 0.2, 0]],
    magout: [['out', 1.0, 0.9, 0, 0], ['drop', 1.0, 0.45, 0.42, 0]], magin: [['in', 1.0, 1.0, 0, 0], ['spin', 1.0, 0.7, 0.2, 0], ['close', 1.0, 0.45, 0.72, 0]], rack: [['hammer', 0.9, 0.7, 0, 0]], equip: [['equip', 1.0, 0.75, 0, 0]],
    impact: [['impact', 1.0, 1.15, 0, 0]] }
};
const MYB = {};
// ---- every other gun: a real-recording bank per gun class (sfx/cat, cut from the CC0 Free Firearm Sound Library by mkcat.py)
//   _a/_b = two close shots of the matching real gun (each gun picks one + its own pitch), _tail = the same gun at mid distance (room tail),
//   _sci = ring-modulated real shot + laser drop + coil echoes, layered on top for energy / sci-fi guns
const CATS = ['ar', 'carbine', 'pulse', 'battle', 'smg', 'lmg', 'marksman', 'sniper', 'pump', 'hcannon', 'sidearm', 'fusion'];
// [body gain, tail gain, tail lowpass, kick start Hz, kick end Hz, kick dur, kick gain, sci gain, real-body gain when sci-fi]
const CATP = { ar: [1, 0.4, 3600, 110, 45, 0.12, 0.5, 0.55, 0.6], carbine: [0.95, 0.32, 4200, 120, 50, 0.1, 0.42, 0.55, 0.6], pulse: [0.95, 0.35, 4000, 115, 48, 0.1, 0.45, 0.55, 0.6],
  battle: [1, 0.5, 3200, 100, 40, 0.15, 0.6, 0.5, 0.65], smg: [0.8, 0.25, 4400, 130, 60, 0.08, 0.32, 0.5, 0.55], lmg: [1, 0.5, 3000, 95, 40, 0.14, 0.6, 0.5, 0.65],
  marksman: [1, 0.55, 3200, 95, 38, 0.16, 0.6, 0.5, 0.7], sniper: [1, 0.7, 2800, 80, 32, 0.22, 0.75, 0.5, 0.75], pump: [1, 0.65, 2600, 70, 28, 0.26, 0.95, 0.6, 0.95],
  hcannon: [1, 0.5, 3000, 90, 38, 0.16, 0.6, 0.5, 0.7], sidearm: [0.85, 0.3, 4000, 125, 55, 0.08, 0.35, 0.5, 0.6], fusion: [1, 0.6, 2600, 70, 28, 0.24, 0.9, 0.8, 0.8] };
// v2 (Sonniss GDC 2016/2018 bundles, royalty-free): real HK416/G36C/FAMAS/FAL/G3/MP7/MP5/MG4/Barrett/Sako/Remington 870/Saiga/S&W/Glock shots,
//   outdoor + room tails, SoundMorph / Digital Rain / Gamemaster sci-fi shots, Pole Position gun foley, flyby, casing drops and impacts (cut by mkson.py)
const CATF = { magout: 'wav', magin: 'wav', slide: 'wav', servo: 'wav', pump: 'wav', shell: 'wav', bolt: 'wav', cyl: 'wav' };
// movement foley (Sonniss GDC 2016/2018): Levan Nadashvili soldier/civilian footsteps, Joshua Reinhardt boots on concrete,
//   SoundMorph + Gamemaster soldier gear, SoundBits cloth whoosh, Antisample gravel slide (cut by mkmove in research notes)
const MOVE = ['step0', 'step1', 'step2', 'step3', 'step4', 'step5', 'step6', 'crouch0', 'crouch1', 'gear0', 'gear1', 'gear2', 'cloth', 'jump', 'land', 'slide', 'crouch',
  'fly_ign', 'fly_push', 'fly_loop', 'fly_wind', 'fly_glide', 'fly_pass', 'fly_out', 'fly_land'];   // flight: Sonniss GDC 2020 David Dumais Sci-fi Flyby / Air Magic / Spells / Sci-Fi Systems + PMSFX Scifi Passby (cut by mkfly.py)
const WORLD = ['whiz', 'cas_a', 'cas_b', 'cas_s', 'imp_c', 'imp_m', 'sg_a', 'sg_b', 'sg_c', 'hit_w0', 'hit_w1', 'hit_w2', 'hit_c0', 'hit_c1', 'hit_c2', 'hit_m0', 'hit_m1', 'hit_m2', 'hit_ok', 'hit_crit'];   // sg_* shared shotgun blasts + hit_* bullet impacts: mkboomstick.py
function catLoad() { const ld = (k, url) => fetch(url).then((r) => r.arrayBuffer()).then((b) => AC.decodeAudioData(b)).then((buf) => { MYB[k] = buf; }).catch(() => {});
  for (const c of CATS) for (const k of ['a', 'b', 'tail', 'sci']) ld('c_' + c + '_' + k, 'sfx/cat/' + c + '_' + k + '.wav');
  for (const [k, e] of Object.entries(CATF)) ld('f_' + k, 'sfx/cat/f_' + k + '.' + e);
  for (const k of WORLD) ld('x_' + k, 'sfx/cat/' + k + '.wav');
  for (const k of BOOMS) ld('b_' + k, 'sfx/boom/' + k + '.wav');
  for (const k of MOVE) ld('m_' + k, 'sfx/move/' + k + '.wav'); }
function lay(key, rate, gain, at, lp, send) { const buf = MYB[key]; if (!buf) return false; const s = AC.createBufferSource(); s.buffer = buf; s.playbackRate.value = rate;
  const gn = AC.createGain(); gn.gain.value = gain; let n = s; if (lp) { const f = AC.createBiquadFilter(); f.type = 'lowpass'; f.frequency.value = lp; n.connect(f); n = f; }
  n.connect(gn).connect(gdest(send)); s.start(AC.currentTime + at); return true; }
let SGN = -1;
function catShot(g, cls, sci) { const c = CATP[cls] ? cls : null; if (!c) return false; const P = CATP[c], h = hash(g);
  const rate = (0.94 + 0.12 * hash(g + '~')) * rnd(0.025), body = h < 0.5 ? 'a' : 'b';
  if (c === 'pump' && MYB.x_sg_a) {                         // shotguns without their own mix: real SPAS-12 / Saiga-12 / Remington 870 blasts, a different take every shot, pitched per gun
    let i; do { i = Math.floor(Math.random() * 3); } while (i === SGN); SGN = i; const r = (0.93 + 0.12 * hash(g + '~')) * rnd(0.025);
    { const q = AC.createBufferSource(), a = AC.createGain(), v = AC.createGain(); q.buffer = MYB['x_sg_' + 'abc'[i]]; q.playbackRate.value = r; a.gain.value = 0.36; v.gain.value = 0.3; q.connect(a).connect(BLAST); a.connect(v).connect(VERB); q.start(AC.currentTime); }   // straight to the explosion bus: the gun bus squeezes the low end flat
    lay('c_pump_' + body, rate, sci ? 0.3 : 0.4, 0, 0, 0.3); if (sci) lay('c_pump_sci', (0.9 + 0.2 * hash(g + '^')) * rnd(0.02), 0.6, 0, 0, 0.6);
    subKick(0.002, 74 * (0.92 + 0.16 * h), 26, 0.3, 0.85); return true; }
  const sg = c === 'pump' || c === 'fusion';   // sci-fi shotguns keep the full real boom with an energy layer on top; energy rifles/pistols are sci-fi first
  if (!lay('c_' + c + '_' + body, rate, P[0] * (sci ? (sg ? 0.95 : 0.3) : 1), 0, sci && !sg ? 3800 : 0, 0.5)) return false;   // transient + body
  lay('c_' + c + '_tail', rate * 0.98, P[1] * (sci && !sg ? 0.5 : 1), 0.012, P[2], 0.7);                                       // environmental tail
  if (sci) lay('c_' + c + '_sci', (0.9 + 0.2 * hash(g + '^')) * rnd(0.02), sg ? 0.6 : 1.0, 0, 0, 0.6);
  subKick(0, P[3] * (0.92 + 0.16 * h), P[4], P[5], P[6]);
  if (c === 'pump' || c === 'fusion') subKick(0.004, 55, 24, 0.32, 0.5);           // shotguns: the extra low boom
  return true; }
// library recordings often open with up to 1.5 s of silence: cut everything before the first sample above 2% of the peak (-34 dB),
// keeping 2 ms of pre-roll, so a shot / rack / click lands on its event instead of late (gbl played 1.54 s after the trigger)
function trimLead(buf) { let pk = 0; const C = []; for (let c = 0; c < buf.numberOfChannels; c++) { const d = buf.getChannelData(c); C.push(d); for (let i = 0; i < d.length; i++) { const v = Math.abs(d[i]); if (v > pk) pk = v; } }
  let on = buf.length; for (const d of C) for (let i = 0; i < d.length; i++) if (Math.abs(d[i]) > pk * 0.02) { on = Math.min(on, i); break; }
  const st = Math.max(0, on - Math.round(buf.sampleRate * 0.002)); if (st < buf.sampleRate * 0.004 || st >= buf.length - 32) return buf;
  const o = AC.createBuffer(buf.numberOfChannels, buf.length - st, buf.sampleRate); C.forEach((d, c) => o.getChannelData(c).set(d.subarray(st))); return o; }
// a gun's own recordings load when that gun is picked up (they used to load all at once: 60 MB of files, ~150 MB of memory); the last 10 guns stay
const PREP = new Map();
export function sfxPrep(g) { if (!MYS[g] || !MYS[g].files) return; if (!AC) { PREP.delete(g); PREP.set(g, 0); return; } const had = PREP.get(g); PREP.delete(g); PREP.set(g, 1); if (had) return;
  for (const [k, ext] of Object.entries(MYS[g].files)) fetch('sfx/myth/' + (ext.includes('.') ? ext : g + '_' + k + '.' + ext) + '?v=42v').then((r) => r.arrayBuffer()).then((b) => AC.decodeAudioData(b)).then((buf) => { if (PREP.has(g)) MYB[g + '_' + k] = trimLead(buf); }).catch(() => {});
  while (PREP.size > 10) { const o = PREP.keys().next().value; PREP.delete(o); for (const k in MYS[o].files) delete MYB[o + '_' + k]; } }
function mythLoad() { for (const g of [...PREP.keys()]) sfxPrep(g); }
function mythPlay(g, act) { if (!MYS[g] || !MYS[g].real) return false; const L = MYS[g] && MYS[g][act]; if (!L) return false; let ok = false;
  for (const [k, rate, gain, at, lp] of L) { const buf = MYB[g + '_' + k]; if (!buf) continue; ok = true;
    const t = AC.currentTime + at, s = AC.createBufferSource(); s.buffer = buf; s.playbackRate.value = rate * rnd(0.03);
    const gn = AC.createGain(); gn.gain.value = gain; let n = s; if (lp) { const f = AC.createBiquadFilter(); f.type = 'lowpass'; f.frequency.value = lp; n.connect(f); n = f; }
    n.connect(gn).connect(gdest(act === 'shot' ? 0.6 : 0.2)); s.start(t); }
  return ok; }
let SPLN = -1;
export function sfxSplat(d = 10, pan = 0, vol = 1) { if (!AC) return false; let i; do { i = Math.floor(Math.random() * 3); } while (i === SPLN); SPLN = i; const buf = MYB['mgc_splat' + i]; if (!buf) return false;   // lava hitting something: heard from where it lands
  const s = AC.createBufferSource(), a = AC.createGain(), f = AC.createBiquadFilter(), P = AC.createStereoPanner(); s.buffer = buf; s.playbackRate.value = rnd(0.06); a.gain.value = vol / (1 + Math.pow(d / 22, 1.4)); f.type = 'lowpass'; f.frequency.value = 18000 / (1 + Math.pow(d / 30, 1.5)); P.pan.value = Math.max(-0.75, Math.min(0.75, pan * 0.8));
  s.connect(f).connect(a).connect(P).connect(gdest(0.25)); s.start(AC.currentTime + Math.min(0.3, d / 343)); return true; }
export function sfxVoid(k, d = 10, pan = 0, vol = 1) { if (!AC) return null; const buf = MYB['pbl_' + k]; if (!buf) return null;   // black hole: flight hum, suction, blast; returns a stop
  const s = AC.createBufferSource(), a = AC.createGain(), f = AC.createBiquadFilter(), P = AC.createStereoPanner(), t = AC.currentTime + Math.min(0.12, d / 343), g = vol / (1 + Math.pow(d / 26, 1.4)); s.buffer = buf; s.playbackRate.value = k === 'pull' ? 1 : rnd(0.04); a.gain.value = g; f.type = 'lowpass'; f.frequency.value = 19000 / (1 + Math.pow(d / 34, 1.5)); P.pan.value = Math.max(-0.75, Math.min(0.75, pan * 0.8));
  s.connect(f).connect(a).connect(P).connect(gdest(0.3)); s.start(t); return () => { try { const n = AC.currentTime; a.gain.setTargetAtTime(0, n, 0.05); s.stop(n + 0.3); } catch (e) {} }; }
const FLS = { g: null };
export function sfxFlame(g) { if (!AC) return; const t = AC.currentTime;          // flamethrower held: ignition, then the stream and the engine as two loops, the engine climbing with the trigger; let go: gutter-out and rev-down
  if (g && !FLS.g) { if (!MYB[g + '_loop'] || !MYB[g + '_rev']) return; FLS.g = g; FLS.t = t; lay(g + '_start', rnd(0.03), 1.0, 0, 0, 0.35); for (const [k, v, at] of [['loop', 0.62, 0.10], ['rev', 0.32, 0.16]]) { const s = AC.createBufferSource(), a = AC.createGain(); s.buffer = MYB[g + '_' + k]; s.loop = true; a.gain.value = 0; a.gain.setTargetAtTime(v, t + 0.03, at); s.connect(a).connect(gdest(0.35)); s.start(t, Math.random() * Math.max(0, s.buffer.duration - 0.1)); FLS[k] = { s, a }; }
    FLS.rev.s.playbackRate.setValueAtTime(0.7, t); FLS.rev.s.playbackRate.setTargetAtTime(1.12, t, 0.55); }
  else if (!g && FLS.g) { const h = FLS.g; FLS.g = null; lay(h + '_end', rnd(0.03), Math.min(0.85, 0.35 + (t - FLS.t) * 0.6), 0, 0, 0.45); for (const k of ['loop', 'rev']) { const { s, a } = FLS[k]; a.gain.cancelScheduledValues(t); a.gain.setTargetAtTime(0, t, k === 'loop' ? 0.05 : 0.09); if (k === 'rev') s.playbackRate.setTargetAtTime(0.6, t, 0.2); s.stop(t + 0.6); } } }
export function sfxMyth(g, act) { if (AC) mythPlay(g, act); }
// world sounds: casing drops, bullet impacts, flybys / ricochets; gain falls off with distance
let LASTSTEP = -1;
export function sfxMove(k, gain = 1, rate = 1) { if (!AC) return false;
  if (k === 'step' || k === 'crouchstep') { const list = k === 'step' ? [0, 1, 2, 3, 4, 5, 6] : [0, 1]; let i; do { i = list[Math.floor(Math.random() * list.length)]; } while (list.length > 1 && i === LASTSTEP); LASTSTEP = i;
    return lay('m_' + (k === 'step' ? 'step' : 'crouch') + i, rate * rnd(0.06), 0.55 * gain * rnd(0.12), 0, 0, 0.08); }
  if (k === 'gear') return lay('m_gear' + Math.floor(Math.random() * 3), rnd(0.08), 0.35 * gain, 0, 0, 0.05);
  return lay('m_' + k, rate * rnd(0.04), 0.7 * gain, 0, 0, 0.12); }
// flight loops: thruster roar + air rush, gain/pitch driven every frame by thrust (0-1) and speed (m/s); fades in/out, never restarts mid-flight
const FL = { on: false };
export function sfxFly(thrust, speed, glide = 0) { if (!AC || !MYB.m_fly_loop || !MYB.m_fly_wind) return;
  const want = thrust > 0.01 || glide > 0.01 || speed > 9;
  if (want && !FL.on) { FL.on = true; for (const k of ['loop', 'wind']) { const s = AC.createBufferSource(); s.buffer = MYB['m_fly_' + k]; s.loop = true; const g = AC.createGain(); g.gain.value = 0;
      const f = AC.createBiquadFilter(); f.type = 'lowpass'; f.frequency.value = 1200; s.connect(f).connect(g).connect(gdest(0.1)); s.start(AC.currentTime, Math.random() * 2); FL[k] = { s, g, f }; } }
  if (!FL.on) return; const t = AC.currentTime, tc = 0.06;
  FL.loop.g.gain.setTargetAtTime(want ? 0.5 * thrust : 0, t, tc); FL.loop.s.playbackRate.setTargetAtTime(0.85 + 0.35 * thrust + 0.012 * speed, t, 0.1); FL.loop.f.frequency.setTargetAtTime(700 + 3800 * thrust, t, 0.08);
  const w = Math.min(1, speed / 14) * 0.8 + 0.35 * glide; FL.wind.g.gain.setTargetAtTime(want ? 0.12 + 0.5 * w : 0, t, tc * 2); FL.wind.s.playbackRate.setTargetAtTime(0.8 + 0.4 * Math.min(1, speed / 14), t, 0.15); FL.wind.f.frequency.setTargetAtTime(1500 + 6000 * w, t, 0.1);
  if (!want) { FL.on = false; const L = FL.loop, W = FL.wind; setTimeout(() => { try { L.s.stop(); W.s.stop(); } catch (e) {} }, 600); } }
// a round landing: one of three takes per surface, heard from where it lands (level, air loss, side, travel time); a shotgun pattern is a few hits, not nine
const HITT = [], HITL = {};
export function sfxHit(surf, d = 10, pan = 0, k = 1) { if (!AC) return false; const t = AC.currentTime; while (HITT.length && t - HITT[0] > 0.05) HITT.shift(); const n = HITT.length; if (n >= 3) return false; HITT.push(t);
  const c = surf === 'metal' ? 'm' : surf === 'wood' ? 'w' : 'c'; let i; do { i = Math.floor(Math.random() * 3); } while (i === HITL[c]); HITL[c] = i; const buf = MYB['x_hit_' + c + i]; if (!buf) return false;
  const s = AC.createBufferSource(), a = AC.createGain(), f = AC.createBiquadFilter(), P = AC.createStereoPanner(); s.buffer = buf; s.playbackRate.value = rnd(0.07) * (1.08 - 0.08 * k); a.gain.value = 0.85 * Math.min(1.2, 0.6 + 0.4 * k) * [1, 0.6, 0.4][n] / (1 + Math.pow(d / 26, 1.3));
  f.type = 'lowpass'; f.frequency.value = 19000 / (1 + Math.pow(d / 40, 1.5)); P.pan.value = Math.max(-0.75, Math.min(0.75, pan * 0.8)); s.connect(f).connect(a).connect(P).connect(dest(0.25)); s.start(t + Math.min(0.25, d / 343) + n * 0.012);   // not on the gun bus: the shot itself would duck it
  if (c === 'm' && !n && Math.random() < 0.3) lay('x_whiz', 1.3 * rnd(0.08), 0.4 / (1 + d / 20), 0.04 + Math.min(0.25, d / 343), 0, 0.3); return true; }
let TICKT = -1;
export function sfxTick(crit) { if (!AC || AC.currentTime - TICKT < 0.03) return; TICKT = AC.currentTime; lay('x_hit_' + (crit ? 'crit' : 'ok'), rnd(0.04), crit ? 0.6 : 0.45, 0, 0, 0.05); }   // you hit someone: short thump at the ear, brighter for a head shot
export function sfxWorld(k, dist = 2, rate = 1) { if (!AC) return; const v = Math.min(1, 6 / Math.max(1, dist)); lay('x_' + k, rate * rnd(0.06), 0.7 * v, 0, dist > 20 ? 3000 : 0, 0.25); }
export const SFXHOOK = { f: null };      // controller vibration listens to the same mechanical sounds
export function sfx(k) { if (SFXHOOK.f) SFXHOOK.f(k); if (!AC) return;
  if (k === 'pump' && MYS[CURG] && MYS[CURG].real && !MYS[CURG].pump && MYS[CURG].rack) k = 'rack';   // a pump stroke uses the gun's own recorded rack
  if (MYS[CURG] && MYS[CURG][k] && mythPlay(CURG, k) && MYS[CURG].real) return;   // real-recorded Mythic guns replace the shared foley
  if (k === 'equip') return;
  if (k === 'cloth' && sfxMove('cloth', 0.7)) return;
  { const fk = k === 'magout' ? 'magout' : k === 'magin' ? 'magin' : k === 'pump' ? 'pump' : k === 'shell' ? 'shell' : k === 'rack' ? (CUR === 'pump' ? 'pump' : CUR === 'hcannon' ? 'cyl' : ['battle', 'marksman', 'sniper'].includes(CUR) ? 'bolt' : 'slide') : null;
    const r = { sidearm: 1.05, hcannon: 0.95, smg: 1.0, lmg: 0.82, battle: 0.88, sniper: 0.85, marksman: 0.9, launcher: 0.78 }[CUR] || 0.92;
    if (fk && lay('f_' + fk, r * rnd(0.04), 0.85, 0, 0, 0.15)) { if (ENER && k !== 'shell') lay('f_servo', 1 + 0.2 * Math.random(), 0.35, 0.05, 0, 0.1); return; } }
  const f = FOLEY[k] && FOLEY[k][0]; if (f) { const fam = FAM[CUR] || 'r', list = f[fam] || f.r || f.p, key = 'rl_' + list[Math.floor(Math.random() * list.length)];
    if (play(key, { rate: (CUR === 'launcher' ? 0.8 : 1) * rnd(0.04), gain: 0.75, send: 0.12 })) { if (ENER && (k === 'magin' || k === 'rack')) (R.servo)(); return; } }
  (R[k] || R.click)(); }
// ---- explosions (all of them): layered live from real Sonniss GDC 2015-2019 recordings, mixed by mkboom.py.
//   b = close blast (howitzer / mortar crack + body + deep boom), t = rolling tail, d = falling rubble, f = the same blast from far away.
//   d = distance in m, pan = -1..1, K = blast size (0.5 small .. 1.35 rocket launcher). Returns false while the files are still loading.
const BOOMS = ['b0', 'b1', 'b2', 'b3', 't0', 't1', 't2', 'd0', 'd1', 'd2', 'f0', 'f1'], BLAST_T = []; const BLAST_L = {};
function pickB(c, n) { let i; do { i = Math.floor(Math.random() * n); } while (n > 1 && i === BLAST_L[c]); BLAST_L[c] = i; return 'b_' + c + i; }
export function sfxBoom(d = 12, pan = 0, K = 1, vol = 1) { if (!AC || !BLAST || !MYB.b_b0) return false;
  const t = AC.currentTime, at = Math.min(0.3, d / 343), far = Math.min(1, Math.max(0, (d - 22) / 55)), lev = vol * Math.min(1.1, 0.62 + 0.38 * K) / (1 + Math.pow(d / 75, 1.5)), rate = Math.min(1.18, Math.max(0.84, 1.2 - 0.24 * K));
  while (BLAST_T.length && t - BLAST_T[0] > 1.2) BLAST_T.shift(); const busy = BLAST_T.length; if (busy && t - BLAST_T[busy - 1] < 0.045) return true; BLAST_T.push(t);   // a cluster on one frame is one blast
  const P = AC.createStereoPanner(); P.pan.value = Math.max(-0.75, Math.min(0.75, pan * 0.8)); P.connect(BLAST);
  const one = (key, r, g, dt, lp) => { const buf = MYB[key]; if (!buf || g < 0.02) return; const s = AC.createBufferSource(); s.buffer = buf; s.playbackRate.value = r * rnd(0.035); const a = AC.createGain(); a.gain.value = g * lev; let n = s;
    if (lp < 16000) { const f = AC.createBiquadFilter(); f.type = 'lowpass'; f.frequency.value = lp; f.Q.value = 0.3; n.connect(f); n = f; } n.connect(a).connect(P); s.start(t + at + dt); };
  one(pickB('b', 4), rate, 1 - 0.65 * far, 0, 18000 / (1 + Math.pow(d / 26, 1.6)));
  one(pickB('f', 2), rate, 0.9 * far, 0, 20000);
  if (busy < 4) one(pickB('t', 3), rate * 0.97, 0.42 * (1 - busy * 0.18), 0.07, 20000);
  if (busy < 3) one(pickB('d', 3), 1.02, 0.5 * (1 - far) * Math.min(1, K), 0.34 + 0.12 * Math.random(), 20000);
  const du = Math.min(1, lev) * (1 - 0.5 * far), g = OUT.gain; g.cancelScheduledValues(t); g.setTargetAtTime(0.8 * (1 - 0.6 * du), t + at, 0.012); g.setTargetAtTime(0.8, t + at + 0.4, 0.28);   // everything else steps back for a moment
  return { at, du }; }
export const SFX_KEYS = Object.keys(R);

// ---- shots, steps and warnings from somewhere else in the world: the normal recipes, played through a distance filter (later, duller, quieter, to one side)
const FAR = []; let FARN = 0, FART = [];
function farBus(d, pan, vol) { let b = FAR[FARN++ % 14]; if (!b) { b = { g: AC.createGain(), f: AC.createBiquadFilter(), d: AC.createDelay(1.5), p: AC.createStereoPanner() }; b.f.type = 'lowpass'; b.f.Q.value = 0.2; b.g.connect(b.f).connect(b.d).connect(b.p).connect(OUT); FAR.push(b); } const t = AC.currentTime; b.g.gain.setValueAtTime(vol, t); b.f.frequency.setValueAtTime(Math.max(500, 19000 / (1 + Math.pow(d / 45, 1.4))), t); b.d.delayTime.setValueAtTime(Math.min(1.4, d / 343), t); b.p.pan.setValueAtTime(Math.max(-0.85, Math.min(0.85, pan * 0.9)), t); return b.g; }
export function sfxFar(g, cls, en, d, pan) { if (!AC || !OUT) return; const t = AC.currentTime; while (FART.length && t - FART[0] > 0.12) FART.shift(); if (FART.length > (d < 60 ? 6 : 3)) return; FART.push(t); if (d < 130 && MYS[g] && MYS[g].files && !PREP.has(g)) sfxPrep(g); const b = farBus(d, pan, 0.62 / (1 + Math.pow(d / 26, 1.35))), k = [OUT, VERB, GUN, BLAST]; try { OUT = VERB = GUN = BLAST = b; sfxGun(g, cls, en); } finally { [OUT, VERB, GUN, BLAST] = k; } }
export function sfxStepFar(d, pan) { if (!AC || !OUT || d > 45) return; const b = farBus(d, pan, 1.1 / (1 + Math.pow(d / 9, 1.5))), k = [OUT, VERB, GUN, BLAST]; try { OUT = VERB = GUN = BLAST = b; sfxMove('step', 1.2, 0.92); } finally { [OUT, VERB, GUN, BLAST] = k; } }
const uiTone = (at, f0, f1, dur, g, type = 'sawtooth', lp = 1800) => { const t = AC.currentTime + at, o = AC.createOscillator(), a = AC.createGain(), f = AC.createBiquadFilter(); o.type = type; o.frequency.setValueAtTime(f0, t); o.frequency.linearRampToValueAtTime(f1, t + dur * 0.6); f.type = 'lowpass'; f.frequency.value = lp; a.gain.setValueAtTime(0, t); a.gain.linearRampToValueAtTime(g, t + 0.06); a.gain.setValueAtTime(g, t + dur - 0.2); a.gain.linearRampToValueAtTime(0, t + dur); o.connect(f).connect(a); a.connect(OUT); a.connect(VERB); o.start(t); o.stop(t + dur + 0.02); };
export function sfxAlarm() { if (!AC) return; for (let i = 0; i < 2; i++) { uiTone(i * 1.15, 310, 465, 1.0, 0.09); uiTone(i * 1.15, 155, 233, 1.0, 0.09, 'square', 700); } }
export function sfxKO() { if (!AC) return; uiTone(0, 880, 880, 0.24, 0.07, 'triangle', 6000); uiTone(0.09, 1318, 1318, 0.4, 0.08, 'triangle', 6000); lay('x_hit_crit', 0.7, 0.7, 0, 0, 0.2); }
export function sfxUI(k) { if (!AC) return; if (k === 'move') { uiTone(0, 1500, 1100, 0.21, 0.02, 'square', 3200); lay('x_hit_ok', 1.7, 0.16, 0, 5000, 0); } else if (k === 'ok') { lay('x_hit_crit', 0.55, 0.5, 0, 0, 0.3); uiTone(0, 210, 90, 0.35, 0.12, 'triangle', 900); } else uiTone(0, 420, 260, 0.24, 0.05, 'square', 1500); }
export function sfxVol(v) { if (OUT && BLAST) { const c = window.__sfxCeil; if (c) c.gain.value = 0.94 * v; } }
// battle royale, pods and melee (Sonniss GDC mixes in sfx/br, cut by game/mkbr.py). o: { d distance, pan, rate, vol }
const BRB = {}; let brP = null; export const BRS = {}; function brLoad() { if (brP || !AC) return; brP = 1; for (const k of BRN) fetch('sfx/br/' + k + '.ogg').then((r) => { if (!r.ok) throw 0; return r.arrayBuffer(); }).then((b) => AC.decodeAudioData(b)).then((q) => { BRB[k] = q; }).catch(() => {}); }
const BRN = ['swing', 'punch', 'kick', 'thud', 'crash', 'door', 'retro', 'release', 'ship', 'wind', 'pin', 'throw', 'cell', 'med', 'kit', 'downed', 'beat', 'revive', 'revived', 'box', 'ring', 'win', 'body', 'pickup', 'zip'];
export function sfxBR(k, { d = 0, pan = 0, rate = 1, vol = 1, loop = false } = {}) { if (!AC) return null; brLoad(); const q = BRB[k]; if (!q) return null; const s = AC.createBufferSource(), g = AC.createGain(), f = AC.createBiquadFilter(), p = AC.createStereoPanner(); s.buffer = q; s.loop = loop; s.playbackRate.value = rate * (loop ? 1 : rnd(0.04)); f.type = 'lowpass'; f.frequency.value = Math.max(500, 20000 / (1 + d * d / 900)); g.gain.value = vol / (1 + d / 14); p.pan.value = Math.max(-0.9, Math.min(0.9, pan * 1.4)); s.connect(f).connect(g).connect(p).connect(k === 'crash' ? (BLAST || gdest(0)) : gdest(0.1)); s.start(); return { s, g, stop(t = 0.2) { try { g.gain.setTargetAtTime(0, AC.currentTime, t / 3); s.stop(AC.currentTime + t * 2); } catch (e) {} } }; }
