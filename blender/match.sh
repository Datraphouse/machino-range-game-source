#!/bin/bash
# bash match.sh <id>: gate + conn + render through the photo camera + overlay
B="/c/Program Files/Blender Foundation/Blender 5.2/blender.exe"
bash gate_c.sh $1 x 2>&1 | grep -E "TRIANG|LOW|HIGH|within|SLAB|Error|line [0-9]" | grep -v unregister
"$B" -b $1.blend --python conn_check.py 2>&1 | grep -E "FLOAT|CONN_CHECK" | tail -12
"$B" -b $1.blend --python refcam_render.py -- $1 2>&1 | grep -E "Error" | grep -v unregister; python refcam_cmp.py $1 "C:/Users/USER/Downloads/Armor Wars Royale/redo/$1_match.jpg"
