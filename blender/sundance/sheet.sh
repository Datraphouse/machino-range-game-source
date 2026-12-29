# bash sheet.sh tag parts ref(x0,y0,x1,y1|full) shots...   -> out/<tag>.jpg : renders on top, reference below
cd "$(dirname "$0")/../.."; W=$(pwd -W); B=$(ls -d "/c/Program Files/Blender Foundation/"*/blender.exe | tail -1)
T=$1; P=$2; R=$3; shift 3
"$B" -b --factory-startup --python blender/sundance/run.py -- $T $P "$@" > blender/sundance/out/$T.log 2>&1
grep -E "Error|Traceback|line [0-9]+|TRIS|TOP" blender/sundance/out/$T.log | head -30
