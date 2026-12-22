#!/bin/bash
# bash prev.sh <id> "crop crop" "crop crop" ... : build + gate + close-ups c1..cn.jpg
cd "$(dirname "$0")"; G=$1; shift; S="${SHOT_DIR:-$TEMP}"; rm -f $G.blend
for t in 1 2 3; do "/c/Program Files/Blender Foundation/Blender 5.2/blender.exe" -b --python build_$G.py -- norender > prev_$G.log 2>&1; [ -f $G.blend ] && break; grep -q "File \"<string>\"" prev_$G.log && break; done
grep -E "Error|line [0-9]+, in|SKIP|TRIANG" prev_$G.log | grep -v "mcp\|addon\|unregister" | cut -c1-150 | tail -5; [ -f $G.blend ] || { echo BUILD FAILED; exit 1; }
bash gate.sh $G | grep -v " ok "; k=1; for c in "$@"; do python cmpc.py $G $S/c$k.jpg $c & k=$((k+1)); done; wait
