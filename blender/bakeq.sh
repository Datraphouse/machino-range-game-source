#!/bin/bash
# bash bakeq.sh id:groups ...   one bake at a time (4 GB GPU); groups '' = all. Old assets are backed up once.
cd "$(dirname "$0")"; B="/c/Program Files/Blender Foundation/Blender 5.2/blender.exe"
for q in "$@"; do g=${q%%:*}; r=${q#*:}; A=$(ls -d ../game/assets_*_$g | head -1); [ -n "$A" ] && [ -d "$A" ] && [ ! -d ../game/pre_rdrum/$g ] && { mkdir -p ../game/pre_rdrum/$g; cp -r $A/. ../game/pre_rdrum/$g/; cp ../game/dist/anim/$g.glb ../game/pre_rdrum/$g/dist_$g.glb; }
  s=$SECONDS; for t in 1 2 3; do BAKE_ONLY=$r "$B" -b --python build_$g.py -- bake > bake_$g.log 2>&1; grep -q "exported glb" bake_$g.log && break; done; "$B" -b ${g}_baked.blend --python rare_meta.py -- meta/$g.json >> bake_$g.log 2>&1
  python fix_swatch.py ../game/assets_uc_$g bake_$g.log >> bake_$g.log 2>&1
  echo "$g $((SECONDS-s))s $(grep -c 'baked' bake_$g.log) passes; $(grep -c 'exported glb' bake_$g.log) export; $(grep -E 'Error: ' bake_$g.log | grep -v unregister | head -2)" | tee -a bakeq.done; done
