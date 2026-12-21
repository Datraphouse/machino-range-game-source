# Anti-slab weapon rulebook (from the D2 deep study, 129 guns measured)

Source: `deep_study.py` (60 cross-sections, a 1.5 mm side and top depth-ray grid, a normal histogram and per-part bounds) run over
the D2 library. These are numbers-only references: no D2 mesh, UV or texture is ever copied.
Aggregate: `deep/AGG.md` / `AGG.json`. Visuals: `renders/dna/deep_anatomy_plates.jpg`, `renders/dna/closeups/role_*.jpg`.
**Check every build:** `deep_study.py` on our .blend, then `python slab_check.py deep_ours/<id>.json`. Two or more starred misses means it is a slab: fix it before reporting.

## 1. What a slab is, in numbers (b11 vs D2 rifle median)
| metric | slab (b11) | D2 p50 | meaning |
|---|---|---|---|
| flat surface share | 0.70 | 0.54 | over 60% flat (<5° to an axis) reads as plywood |
| 25–55° chamfer share | 0.09 | 0.23 | **a quarter of all surface area is chamfer** |
| chamfer edges per cross-section | 4 | 10 | a D2 section is an 8–14 sided polygon, not a rounded rectangle |
| surface changes per 100 mm (side rows) | 1.1 | 2.8 | the side changes depth every ~35 mm (sidearm ~22 mm) |
| side-facing flat area | 0.48 | 0.29 | big flat side walls are the main slab signal |
| top depth layers | 9 | 15 | the top view is stepped too, not just the side |

## 2. Cross-section rules (cut the gun anywhere: what you should see)
- **Fill ratio of the section vs its bounding box: 0.74–0.88 (p50 0.80).** If it is over 0.88 it is a box. Lose 20% of the corner area to chamfers and taper.
- **8–14 chamfered corners per section** (sidearms 5–9), each about **5 mm** (3.5–9.5; long guns 6–14). These are flat 45° facets, not round bevels.
  A 0.5–1 mm round bevel does NOT count. That is why our guns read soft but still slabby.
- **The top is narrower than the middle:** width at 85% height ≈ **0.92 ×** width at 50%. Tops taper or crown; walls are never vertical to the top.
- **About 40 separate islands per section:** a D2 section is not one blob. Panels, rails, pins, rods, wires and cheek plates are separate shells
  laid over the core. Build in layers: a core, plus plates that sit proud with a visible gap or seam.

## 3. Along-length rules (rear 0 to muzzle 1)
- **Width varies:** coefficient of variation 0.20–0.37, and **width steps over 3 mm: sidearm 8, compact 9, rifle 13, long 19.**
- Median width profile, as a fraction of max width:
  - rifle: 0.43 at the butt → 0.6 at the stock → **0.70–0.79 at the receiver (u 0.3–0.65)** → 0.55 in front → 0.46 at the muzzle.
  - sidearm: 0.46 → 0.86 at the grip and frame → 0.72 at the waist → **0.9 at the front of the frame/slide** → 0.6 at the muzzle.
  - Widest point = receiver/magwell; the muzzle end is at most 60% of it; the butt starts narrow, at about 45%.
- Height peaks around the mag/grip (u ≈ 0.25–0.6), then drops to 0.2–0.3 of max at the muzzle. Never a constant-height bar.
- **Surface rhythm:** something must change (a step, slot, plate edge, collar or vent) every **22 mm (sidearm), 30 mm (compact) or 35–40 mm (rifle/long)**.

## 4. Side depth (looking straight at the side)
- About **16 distinct 1 mm depth layers**, total relief **35–80 mm** (sidearm 34, rifle 49, long 80).
- Step sizes: most are 1 mm, which means **ramps and chamfers between layers, not cliffs**. Real proud plates are 2–6 mm.
  Mix the two: a chamfered transition of 1 mm steps plus a few hard 3–5 mm plate lips.
- Only **20–35% of the side area sits at the dominant depth**. The rest is inset or proud.
- **Through-openings:** 3 (sidearm) to 9 (long) holes you can see through, about **5% of the silhouette**.
  Trigger guard, thumbhole/stock skeleton, handguard windows, the gap between barrel and under-rod, around optic mounts. A gun with 0–1 holes reads solid.

## 5. Part anatomy (p50, with the p10–p90 range in brackets; u = fraction of length from the rear)
| part | where | size | notes from the close-ups |
|---|---|---|---|
| receiver/body | u 0.21–0.60 | 0.64 of max W, 0.43 of H | stepped walls, round bosses/discs bolted on, cut slots, side rails with notches, wiring |
| barrel/shroud | u 0.27–0.74 (to 1.0) | 0.72 of W | collars every 30–60 mm, window cut-outs in a regular rhythm, a separate muzzle device ≥1.3× barrel Ø |
| optic | u 0.46–0.57, z0 0.84 H | 0.40 of W, 8% of L | a base mount with 2 clamps + screws, a hood that overhangs the glass, the side wall pierced |
| mag | u 0.40–0.56, starts at the bottom | 0.50 of W (0.26–0.94) | ribs/witness windows, a flared base plate, chamfered front and back edges |
| grip | u 0.24–0.82 | 0.82 of W, 0.74 of H | **inset grip panel inside a frame lip (~1.5 mm reveal)**, finger swell, a flared heel/magwell, the backstrap angled 15–20° |
| stock | u 0–0.34 | 0.59 of W, 0.52 of H | thumbhole/skeleton openings, a recessed side panel with a chamfered border, a separate butt pad |
| decals/counters | spread across the body | 2–5% of parts | ammo counters and labels on flat panels near the receiver top/side |

## 6. Surface type mix (area share)
- **flat 50%, soft (5–25°) 25%, chamfer (25–55°) 25%.** Long guns have more soft area (30%); they are more organic.
- Hit the chamfer share with real geometry (`tprism` corner facets, bevel `segments=1` at 4–8 mm), not with shading.

## 7. Budget lesson
- D2 tris p50: sidearm 10k, compact 13k, rifle 19k, long 17k. Ours were 40–60k and still read flatter.
  Spend triangles on **shape** (facets, steps, separate plates, holes), not on 3-segment round bevels of flat walls.

## 8. Build checklist (do this every time)
1. Draw the side profile, then the **top profile with its own taper**, plus one cross-section template per zone (butt, grip, receiver, handguard, muzzle).
2. Build the core with chamfered sections (8+ facets); width per zone from the profile table in §3.
3. Layer on plates proud by 2–5 mm with chamfered lips; leave seams/gaps between plates.
4. Cut 3–9 through-openings; add collars, slots and bosses until the rhythm in §3 is met.
5. Run `deep_study.py` + `slab_check.py` → fix any starred LOW (or HIGH fill) → render 8 views → report with the numbers.
