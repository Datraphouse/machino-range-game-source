# Machino Range — Armor Wars test game (source)

**▶ Play it in your browser: [datraphouse.github.io/machino-range](https://datraphouse.github.io/machino-range/)**

Source for the Machino Range test game: a three.js third/first-person shooting range with procedurally modelled guns.

- `game/src/` — game code (three.js): `anim.js` (entry; guns, movement, animation), first-person viewmodel, sounds, map.
- `game/*.py, *.mjs` — packing, stubs and build helpers (`pack_series2.py`, `make_stubs.py`, `build.mjs`).
- `blender/` — headless Blender 5 build scripts for every gun (`build_<id>.py` + `<id>_parts.py`), bake, gate and check tools.
- `blender/dna/` — the anti-slab measurement tools (`deep_study.py`, `slab_check.py`).

Binary assets (GLB models, textures, .blend files, renders) are not in this repository.

## Build the game bundle
```
npm install three esbuild
npx esbuild game/src/anim.js --bundle --format=iife --outfile=dist/anim/anim.js
```
Serve `dist/anim/` with the packed asset folders next to `index.html`.
