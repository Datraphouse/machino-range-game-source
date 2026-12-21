#!/bin/bash
# bash rdship.sh newversion id ... : pack baked guns -> strap / round -> stubs -> bundle -> bump version (local copy only)
cd "$(dirname "$0")"; V=$1; shift; python rdpack.py "$@" || exit 1; set -- "${@%%:*}"
for g in "$@"; do if [ $g = kbl ]; then [ -f glb_presplit/kbl.pre_rdrum.glb ] || cp glb_presplit/kbl.glb glb_presplit/kbl.pre_rdrum.glb; cp dist/anim/kbl.glb glb_presplit/kbl.glb; python kbl_strap.py | tail -1 | cut -c1-120; fi; done
python round_glb.py "$@"; python make_stubs.py | tail -2; npx esbuild src/anim.js --bundle --format=iife --outfile=dist/anim/anim.js 2>&1 | tail -2
o=$(grep -o 'v=[0-9]*' dist/anim/index.html | head -1); sed -i "s/$o/v=$V/g" dist/anim/index.html; echo "$o -> v=$V"
