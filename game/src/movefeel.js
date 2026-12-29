// Movement feel: one set of springs that the camera and the viewmodel share, so every move has weight.
// The view itself is never turned without input (pitch stays under 0.6 deg and is off in ADS): motion is sold with height, roll and the gun.
const damp = (a, b, k, dt) => a + (b - a) * (1 - Math.exp(-k * dt)), cl = (x, a, b) => Math.min(b, Math.max(a, x)), DEG = Math.PI / 180;
const spring = (k, z) => ({ x: 0, v: 0, k, c: 2 * Math.sqrt(k) * z });
function tickS(s, to, dt) { const n = Math.max(1, Math.ceil(dt / 0.008)), h = dt / n; for (let i = 0; i < n; i++) { s.v += ((to - s.x) * s.k - s.v * s.c) * h; s.x += s.v * h; } return s.x; }
export function createMoveFeel() {
  const CALM = matchMedia('(prefers-reduced-motion: reduce)').matches ? 0.35 : 1;
  const camY = spring(150, 0.55), roll = spring(70, 0.8), pit = spring(160, 0.6);
  const gy = spring(120, 0.5), gz = spring(130, 0.55), gp = spring(120, 0.5), gr = spring(80, 0.6), gx = spring(90, 0.65);
  let slideW = 0, flyW = 0, hover = 0, ads = 0, t = 0;
  const out = { y: 0, roll: 0, pitch: 0, pos: [0, 0, 0], rot: [0, 0, 0], slide: 0, fly: 0 };
  return { out,
    jump(k = 1) { camY.v -= 0.8 * k; gy.v -= 0.55 * k; gp.v += 0.9 * k; gz.v += 0.15 * k; },                       // push off: knees load, gun drags behind
    land(fell) { const k = cl(fell / 11, 0.2, 1.35); camY.v -= 2.4 * k; pit.v -= 0.16 * k; gy.v -= 1.25 * k; gp.v -= 2.6 * k; gr.v += 1.1 * k; },   // depth scales with the fall
    ignite(k = 1) { camY.v -= 2.1 * k; gy.v -= 1.5 * k; gp.v += 2.2 * k; gz.v += 0.5 * k; },                       // launch: body shoots up, head and gun lag, then catch up
    cut() { gy.v += 0.45; gp.v -= 0.7; },                                                                           // thrust stops: weightless for a beat
    slide() { camY.v -= 0.7; gy.v -= 0.5; gr.v += 1.6; gz.v += 0.5; },
    lurch(side) { roll.v -= side * 0.55; gx.v -= side * 0.5; gr.v -= side * 1.2; },
    dash(side, fw) { roll.v -= side * 1.5; gx.v -= side * 1.1; gr.v -= side * 2.2; gz.v += 1.1 * fw; gp.v += 0.9 * fw; camY.v -= 0.5; },   // air dash: head tips into it, the gun is left behind and catches up
    bounce(side) { roll.v -= side * 0.9; camY.v -= 0.6; gy.v -= 0.8; gr.v -= side * 1.8; },
    wall(side) { roll.v += side * 0.7; camY.v -= 0.5; gy.v -= 0.55; gr.v += side * 0.9; gx.v -= side * 0.35; },          // feet hit the wall
    // s: right/fwd = speed along the view axes, vy, air, sliding, flying, thrust, floating, ads
    tick(dt, s) { t += dt; ads = s.ads; const hip = (1 - 0.75 * ads) * CALM, gun = (1 - ads) * CALM;   // gun springs are fully off in ADS: the sight stays on the aim point
      slideW = damp(slideW, s.sliding ? 1 : 0, 11, dt); flyW = damp(flyW, s.flying ? 1 : 0, 7, dt); hover = damp(hover, s.floating ? 1 : 0, 4, dt);
      const side = cl(s.right / 7, -1.2, 1.2);
      // lean into the move: strafe 1.1 deg, flight bank 3.6 deg, slide holds a 2.6 deg cant plus its own lean
      out.roll = tickS(roll, -side * (1.1 + 2.5 * flyW) * DEG - slideW * (2.6 + 1.5 * side) * DEG + hover * Math.sin(t * 1.5) * 0.45 * DEG + (s.wall || 0) * 7.5 * DEG, dt) * hip;
      out.y = (tickS(camY, 0, dt) + hover * Math.sin(t * 2.3) * 0.02) * CALM; out.pitch = cl(tickS(pit, 0, dt), -0.0105, 0.0105) * (1 - ads) * CALM;
      const vy = s.air ? cl(s.vy, -14, 9) : 0;                       // gun trails vertical speed: sinks while rising, floats up while falling
      out.pos[0] = tickS(gx, -side * 0.012 * (1 + flyW), dt) * gun;
      out.pos[1] = (tickS(gy, -vy * (vy > 0 ? 0.0055 : 0.0035), dt) + hover * Math.sin(t * 2.3 - 0.7) * 0.007) * gun;
      out.pos[2] = tickS(gz, 0.018 * flyW, dt) * gun;
      out.rot[0] = (tickS(gp, vy * 0.007, dt) + hover * Math.sin(t * 2.3 - 1.2) * 0.012) * gun;
      out.rot[2] = (tickS(gr, -side * (0.05 + 0.07 * flyW) + (s.wall || 0) * 0.09, dt) + flyW * 0.06 + hover * Math.sin(t * 1.5 - 0.5) * 0.02) * gun;
      out.slide = slideW * (1 - ads); out.fly = flyW; return out; } }; }
