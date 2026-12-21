#!/bin/bash
# bash bake1.sh id [id to wait for]
B="/c/Program Files/Blender Foundation/Blender 5.2/blender.exe"; cd "$(dirname "$0")"; ID=$1
rm -f meta/$ID.json; if [ -n "$2" ]; then until [ -f meta/$2.json ]; do sleep 10; done; fi
"$B" -b --python build_$ID.py -- render bake > bake_$ID.log 2>&1
"$B" -b ${ID}_baked.blend --python rare_meta.py -- meta/$ID.json >> bake_$ID.log 2>&1
tail -2 bake_$ID.log; ls -la meta/$ID.json
