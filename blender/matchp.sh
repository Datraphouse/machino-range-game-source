#!/bin/bash
# bash matchp.sh <id>: like match.sh, but after the build the gate, connection check and photo-camera render run side by side
B="/c/Program Files/Blender Foundation/Blender 5.2/blender.exe"; cd "$(dirname "$0")"
rm -f "refcam/$1_r.png" "$1.blend" "dna/deep_ours/$1.json"   # stale results must never be scored
for t in 1 2 3; do   # Blender 5.2 exact booleans crash now and then (threading); a retry gives the same mesh
"$B" -b --python build_$1.py -- ${2:-norender} 2>&1 | grep -E "TRIANGLES|^Error|Error:|line [0-9]+, in |SIGHT|GRIP|FORE|MAG|TRIG" | grep -v "mcp\|addon_utils\|unregister" | cut -c1-300
[ -f "$1.blend" ] && break; echo "blender crashed, try $t"; done
[ -f "$1.blend" ] || { echo "BUILD FAILED"; exit 1; }
(cd dna; "$B" -b --factory-startup --disable-autoexec ../$1.blend --python deep_study.py -- deep_ours/$1.json ours 2>&1 | grep -E "Error:"; python slab_check.py deep_ours/$1.json | grep -E "\*|SLAB|within"; python width_check.py deep_ours/$1.json) > /tmp/mp_$1.a &
("$B" -b $1.blend --python conn_check.py 2>&1 | grep -E "FLOAT|CONN_CHECK" | tail -14) > /tmp/mp_$1.b &
("$B" -b $1.blend --python refcam_render.py -- $1 2>&1 | grep Error | grep -v unregister; [ -f "refcam/$1_r.png" ] || "$B" -b $1.blend --python refcam_render.py -- $1 >/dev/null 2>&1; python refcam_cmp.py $1 "C:/Users/USER/Downloads/Armor Wars Royale/redo/$1_match.jpg") > /tmp/mp_$1.c &
wait; cat /tmp/mp_$1.a /tmp/mp_$1.b /tmp/mp_$1.c
