#!/bin/bash
# bash gv.sh id : rebuild + see-through views into the working folder's redo/, slide test and connection check in parallel
cd "$(dirname "$0")"; B="/c/Program Files/Blender Foundation/Blender 5.2/blender.exe"; D="C:/Users/USER/Downloads/Armor Wars Royale/redo"; export MSYS2_ARG_CONV_EXCL='*'
"$B" -b --python build_$1.py > qv/$1.log 2>&1; grep "Error: \|TRIANGLES" qv/$1.log | grep -v unregister | cut -c1-260
v(){ "$B" -b --factory-startup $G.blend --python glassview.py -- "$@" 2>&1 | grep "Error"; }; G=$1
v "$D/pv_side.jpg" 0 1 0 & v "$D/pv_q.jpg" .55 .8 .25 & v "$D/pv_drum.jpg" .35 .9 .25 .36 -.43 -.06 & v "$D/pv_rear.jpg" -.6 .75 .4 & wait
"$B" -b --factory-startup $1.blend --python slideclip.py -- $1 ${2:-side} 2>&1 | grep CLIP | grep -v "{}" & "$B" -b $1.blend --python conn_check.py 2>&1 | grep -E "FLOAT|CONN" | cut -c1-140 | head & wait
