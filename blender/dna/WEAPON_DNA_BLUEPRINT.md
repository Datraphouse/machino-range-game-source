# Weapon DNA Blueprint: library audit, round 1

**Source:** 146 reference .blends (Common/Uncommon/Rare/Legendary/Exotic). Each was opened read-only with autoexec off, and nothing was saved or copied. Numbers only.

**Coverage:**
- 133 files audited.
- 4 failed to open: Acrius (Emperor's Pleasure), Summer Storm, Skyburner's Oath and Tesla's Revenge.
- 9 were skipped because they share a name with a file already audited.
- 114 were used for the ratios. The other 19 were left out because they have a display plane, a sideways scene or a pedestal stand.

**Raw data:** `blender/dna/json/*.json` (one file per gun) and `blender/dna/rows.json`.

**Not covered yet:** pillar 2 (foundry language) and pillar 6 (material zoning) need the renders and textures to be looked at. Pillar 5 timing has no data: only 1 of 133 files carries an action, so reload timing cannot be measured from this library.

## 1. Weapon space (shared by every file)

| Property | Value |
|---|---|
| Bore axis | **-Y = forward (muzzle)**, +Z up, X across |
| Origin (0,0,0) | **Primary grip / hand socket.** The root bone `Pedestal` sits within 4 cm of it in 46 of 50 rigs. |
| Trigger | Y -0.068 to -0.071, Z +0.070 to +0.084 (≈7 cm ahead of and 7–8 cm above the grip origin) |
| Hammer / rear sight base | Y -0.019, Z +0.125 |
| Bore height | Z +0.135 to +0.175 (barrel bones and cylinder axis) |
| Sight top (rifles) | Z ≈ 0.21; sidearms ≈ 0.17 |
| Typical tris | sidearm ~10k, compact ~13k, rifle ~19k, long ~17k |

## 2. Proportional table (medians)

All values are medians. "Fwd of grip" is the share of the total length that sits ahead of the grip origin.

| Archetype | n | Length L | H / L | W / L | Fwd of grip | Barrel / L | Mag bottom Z | Mag centre Y |
|---|---|---|---|---|---|---|---|---|
| Sidearm (pistol / revolver) | 23 | 0.47 m | 0.52 | 0.13 | 0.875 | 0.83 | -0.05 | ≈0 (in grip) |
| Compact (SMG / sidearm-scale shotgun) | 13 | 0.63 m | 0.52 | 0.12 | 0.54 | — | -0.115 | +0.02 |
| Rifle (AR / scout / pulse / shotgun) | 63 | 0.95 m | 0.33 | 0.086 | 0.67 | 0.64 | -0.09 | two clusters ↓ |
| Long (sniper / LFR / launcher) | 15 | 1.25 m | 0.23 | 0.092 | 0.77 | 0.57 | -0.04 | -0.16 |

**Magazine placement in rifles is two clusters, not one median:**
- **Conventional:** the magazine centre is 0.16–0.19 m ahead of the grip, at Y -0.16 to -0.185. Examples: Pariah, Lionheart, Cuboid, Refrain, SUROS.
- **Rear-fed / bullpup:** the magazine centre is 0.09–0.18 m behind the grip, at Y +0.09 to +0.18. Examples: Thistle, Encore, Nanty Narker, Sonata, Trax Dynia.

**Rules of thumb:**
- **Rifle:** 2/3 of the gun lives ahead of the hand, the barrel is about 0.64 L, and height is a third of length.
- **Sidearm:** nearly everything is ahead of the hand. Height is half the length because the grip drop dominates.

## 3. Mechanical signature (why they read as cohesive)

- **One anchor block per gun.** Mesh parts are split by function: Main, Barrel, Magazine, Stock, Sights, Reticle and Decals. The receiver ("Main") is the single biggest piece, 18–25% of the triangles. Barrel and stock hang off it and never float.
- **The grip origin is the design pivot.** Trigger, hammer and bore all sit at fixed offsets above and ahead of the hand. That is why viewmodels across 100+ guns share one hand pose.
- **The top line is clear.** Sights sit 4–6 cm above the bore. The reticle is its own mesh (`Reticle`, 20 files), which keeps the ADS sight line separate from the receiver.
- **Moving parts are few and obvious.** The most common bones are Magazine/Mag (38), Slider (14), Trigger (11), Cylinder + CraneRotate/Extend (9) and Hammer (8).
- **Decals are separate floating meshes** (`* Decals`, about 26 files). The paint and markings zone is split from the base material.

## 4. Rig blueprint

There are four rig archetypes. Every rig is one armature, the root is the grip, and children slide or rotate along a single axis.

```
A. Magazine rifle / SMG                 B. Revolver / hand cannon
Pedestal (grip, 0,0,0)                  Pedestal (grip)
├─ Mag      slide +Z/−Z (drops down)    ├─ Hammer        rot X (pivot Z .125)
├─ Slider   slide +Y (bolt, rearward)   ├─ Trigger       rot X (Y −.07, Z .07)
└─ Trigger  rot X                       ├─ MagRelease    slide
                                        └─ CraneRotate   rot Y (swing-out, Y −.15 Z .08)
C. Pump / break shotgun                       └─ CraneExtend   slide
Pedestal                                         └─ Cylinder    rot about bore (−Y)
├─ Pump   slide +Y (18 cm stroke bone)                └─ Magazine (rounds)
├─ Flap   rot (ejection cover)
└─ Slug   slide (shell)                 D. Launcher / heavy
                                        Pedestal
                                        ├─ Barrel        recoil slide
                                        ├─ Chamber ─ Magazine   slide +Y (rear load)
                                        ├─ MagCover_1 ─ MagCover_2  chained lids
                                        └─ Grip          rot (fold)
```

**Bone orientations:**
- Moving bones point along their axis of travel. Bolts and pumps point ±Y, magazines +Z, and side buttons X.
- Rotation bones (hammer, trigger) are short, 1 cm stubs pointing +Z.

**Constraints:**
- Only the hand-rigged exotic uses them. There are 14, all LIMIT_LOCATION and LIMIT_ROTATION, one pair per moving bone.
- None of the files use Damped Track or Copy Location.

**Drivers:** 287 drivers across the library, almost all from shader/material setups. None drive bones.

**Skinning:**
- Many files keep 80 vertex groups (the whole player skeleton: Pelvis, Thigh, Spine…). Only Pedestal and the part bones carry weight.
- For our guns, rigid parts get weight 1.0 to one bone and nothing else.

## 5. Original translation rules (for our guns)

1. **Keep the numbers, not the shapes.**
   - Grip origin at 0,0,0, muzzle along -Y (our three.js guns use +Z, so convert at export).
   - Trigger at (0, -0.07, 0.075), bore at Z 0.14–0.17, and sight top 4–6 cm above the bore.
   - Use the L / H / fwd ratios from the table for the archetype.
2. **Change at least 3 silhouette anchors against any one reference.** Examples:
   - Move the magazine cluster (conventional ↔ rear-fed ↔ side/angled).
   - Change the barrel exposure (shrouded ↔ skeletal ↔ stacked twin).
   - Switch the stock type (fixed ↔ wire ↔ none / brace).
   - Change the plate language (rounded composite ↔ faceted ceramic).
3. **Our rig names:**
   - `Weapon_Root` (= grip), `Body_Main`, `Bolt_Carrier` (the Slider role), `Mag_Main`, `Trigger`, `Hammer`/`Cylinder` where used, and `Muzzle_Point` (a leaf at the bore tip).
   - Each part is weighted 1.0 to its bone. No player-skeleton groups.
4. **Per moving bone:** a Limit Location or Limit Rotation pair that keeps only the travel axis (as the exotic does), plus our travel distances:
   - bolt 3–6 cm
   - pump ≈ 9 cm
   - mag drop ≥ 12 cm
   - hammer 35–45°
5. **Part split for export:** Body_Main, Barrel, Mag_Main, Stock, Sight, Reticle and Decals as separate nodes. This matches the gun-build-pipeline GLB rules.
6. **Budget:** match the archetype's median triangle count within ±40%, and stay under our 20–60k gun cap.


## 6. Visual audit, round 2 (all 146 opened in Blender with their own materials)

All 146 weapons were relinked to their own textures and saved in place; the old version is kept as `.blend1`. Each was rendered from the side, at three-quarter and from the top. The photos are in `renders/dna/shots/` and the contact sheets are `renders/dna/sheet_*.jpg`.

Material gaps:
- 0 textures are missing.
- 4 rips never had textures for a few parts: Death Adder, Borealis, The Fool's Remedy and Summer Storm. Those parts carry `STUDY_fallback_worn_metal`.

### Foundry design language (pillar 2)

| Family | Shapes | Surfaces | Seen in |
|---|---|---|---|
| Stamped brutalist | boxy slab receivers, flat-sided magazines, exposed rivets and stencil logos | painted steel with heavy, chunky edge chipping | Antiope, Guseva, Sondok, Roderic |
| Bulbous tech | rounded shells, spheres and lenses, exposed coolant/battery cells | pastel pink/teal paint, glass | Lamia, Manannan, Hard Light, Timecard |
| Ceremonial | long tapered white shells, ribbed gold inlay strips; gold magazines and muzzle tips are the only accents | almost no wear | Alone as a God, Conspirator, Inaugural Address |
| Field-classic | old-world wooden or polymer furniture, rails, skeleton stocks, taped grips | olive/wood with moderate wear | Pariah, Lincoln Green, Gravity Slingshot |
| Faction livery | ordinary tactical body | navy base with orange chevron bands across the receiver and handguard | Nameless Midnight, Origin Story, Curtain Call |
| Exotic | ONE oversized signature feature makes up about 30% of the silhouette | carries the identity | sculpted relief slide, dragon-head barrel, drum cylinder, perforated sphere radiator, looping coil |

### Silhouette rhythm (pillar 3)

- **Stepped top line, read rear to front:** low stock comb → receiver step-up → sight peak (the highest point, right above the grip) → long flat handguard → thin barrel and muzzle device. The sight peak is never more than about 0.25 L ahead of the grip, which keeps the first-person centre clear.
- **Negative space is the signature.** Skeleton or thumbhole stocks and open trigger guards appear in more than half of the rifles; slabs without cut-outs read as clunky.
- **The handguard is longer than the receiver on rifles,** and the barrel always pokes out 5–15% of L as a thin contrasting cylinder.
- **The magazine is the darkest or most saturated block** on the lower silhouette, which makes reloads easy to read.

### Material zoning (pillar 6)

- **Three zones, about 70/20/10:**
  - primary paint on the receiver, stock and shells;
  - a dark secondary on grips, rubber and magazine;
  - an accent of bare metal, gold, glow or decals.
- **Edge wear shows bright bare metal** on every convex edge. How much wear depends on the family: heavy for stamped brutalist and commons, light for ceremonial and exotics.
- **Grips always get their own material** (checkered rubber, cord or tape wrap, or wood), plus floating decal meshes for logos and stripes.
- **Glow is used sparingly:** reticles, small ammo displays and one energy channel on energy exotics.

### Rules for our own guns (adds to section 5)

- Pick ONE family's surface logic and a DIFFERENT family's shape logic. That keeps the result original.
- Keep the stepped top line and at least one negative-space cut-out.
- Keep the 70/20/10 zoning, with the edge-wear amount set by the family.
- Exotic-tier guns get one oversized signature feature of our own invention, never one from the library.

## Next rounds

- **Round 2:** render orthographic contact sheets per archetype for pillar 2 (foundry language) and pillar 3 (first-person occlusion).
- **Round 3:** read the shader setups for pillar 6 (material zoning).
- **Build:** then a first original gun to these numbers.

## 7. Part-level audit, round 3 (`part_audit.py` -> `part_audit.md` / `part_audit.json`)

Every part of the 133 audited guns was classified by its material/part name (barrel/handguard, body, grip, stock, mag, cylinder,
scope, reticle, glass, counter, decal) and measured against the grip socket. The design rules used for the Uncommon Grade batch:

| Rule | sidearm | compact | rifle | long |
|---|---|---|---|---|
| barrel + handguard run (share of L ahead of grip) | 0.01 -> 0.84 | 0.02 -> 0.64 | -0.02 -> 0.60 | 0.05 -> 0.70 |
| barrel/handguard height x width (mm) | 105 x 53 | 119 x 45 | 117 x 66 | 112 x 81 |
| body/receiver span | -0.03 -> 0.51 | -0.13 -> 0.40 | -0.09 -> 0.21 | -0.08 -> 0.29 |
| magazine centre (share of L) / bottom z | in grip / +0.07 | ~0 / -0.11 | -0.04 / -0.08 | +0.12 / -0.08 |
| magazine height x width (mm) | 85 x 37 | 82 x 41 | 141 x 37 | 123 x 32 |
| stock span (share of L) | (17% have one) | -0.38 -> -0.15 | -0.32 -> -0.07 | -0.21 -> -0.04 |
| stock height x width (mm) | - | 153 x 42 | 172 x 53 | 145 x 47 |
| optic/reticle height z (m) | 0.17 | 0.17-0.20 | 0.17-0.22 | 0.16-0.24 |
| tris share: barrel / body / grip / stock / optic | .38/.28/.19/.11/.03 | .16/.11/.18/.08/.05 | .21/.11/.18/.07/.07 | .09/.12/.20/.06/.13 |

Read-outs that change how we model:
- Rifles spend the most triangles on the barrel/handguard (21%) and the grip (18%), not the receiver (11%): detail goes where the
  eye and the hands are (vented handguards, muzzle devices, textured grips).
- The receiver of a rifle is short (only 0.30 L, from just behind the grip to 0.21 L ahead); everything ahead of it is handguard.
- Magazines sit just ahead of the grip on rifles (centre -0.04 L), 141 mm tall, 37 mm wide - narrow and tall, never chunky boxes.
- The optic sits right over the grip (rifle scope 0.01 -> 0.10 L), reticle 0.18-0.22 m above the grip socket.
- Long guns put the magazine further forward (0.07 -> 0.17 L) and spend 13% of triangles on the scope.
