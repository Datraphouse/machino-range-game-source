# redo.sh <buildname> <gid> <blend> : original build -> freeze trace frame -> new build -> trace + sheet
B="/c/Program Files/Blender Foundation/Blender 5.2/blender.exe"
cd "$(dirname "$0")"
cp build_$1.py /tmp/new_$1.py; cp build_$1.py.bak_v1 build_$1.py
"$B" -b --python build_$1.py >/dev/null 2>&1
[ "$4" = "nofreeze" ] || "$B" -b $3.blend --python gun_trace.py -- $2 2>&1 | grep "^TRACE" | sed 's/^/BEFORE /'
cp /tmp/new_$1.py build_$1.py
"$B" -b --python build_$1.py 2>&1 | grep -E "CONFORM|REBUILD|Error:|line [0-9]+, in"
"$B" -b $3.blend --python gun_trace.py -- $2 2>&1 | grep "^TRACE" | sed 's/^/AFTER /'
cd ..; python blender/trace_sheet.py $2 | tail -1
