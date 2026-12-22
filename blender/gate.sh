#!/bin/bash
# bash gate.sh <id> : gate + connections + photo render on an already built <id>.blend, side by side
B="/c/Program Files/Blender Foundation/Blender 5.2/blender.exe"; cd "$(dirname "$0")"; rm -f refcam/$1_r.png dna/deep_ours/$1.json
(cd dna; "$B" -b --factory-startup --disable-autoexec ../$1.blend --python deep_study.py -- deep_ours/$1.json ours >/dev/null 2>&1; python slab_check.py deep_ours/$1.json | grep -E "LOW|HIGH|SLAB|within") &
("$B" -b $1.blend --python conn_check.py 2>&1 | grep -E "FLOAT|CONN_CHECK" | cut -c1-120 | tail -20) &
("$B" -b $1.blend --python refcam_render.py -- $1 >/dev/null 2>&1; [ -f refcam/$1_r.png ] || "$B" -b $1.blend --python refcam_render.py -- $1 >/dev/null 2>&1; python refcam_cmp.py $1 "C:/Users/USER/Downloads/Armor Wars Royale/redo/$1_match.jpg") & wait
