#!/bin/bash
# full check: bash gate.sh id "Ref.jpg" u0 u1 "NAME"
cd "$(dirname "$0")"; rm -f ../renders/$1/q_front_hi.png ../renders/$1/side.png
bash uc2_gate_m.sh $1 "$2" 2>&1 | grep -E "Error|TRI|LOW|HIGH|THIN|starred|WIDTH|FLAT"
if [ ! -f ../renders/$1/q_front_hi.png ]; then echo BUILD FAILED; bash try.sh $1; exit 1; fi
python zsheet.py $1 | tail -1; python cmp_side.py $1 $3 $4 | tail -1
python beforeafter.py $1 "$5" "C:/Users/USER/Downloads/Armor Wars Royale/Mythic Grade/$2" ../renders/$1_old.png | tail -1
"/c/Program Files/Blender Foundation/Blender 5.2/blender.exe" -b $1.blend --python conn_check.py 2>&1 | grep -E "FLOAT|CONN_" | cut -c1-240
