B="/c/Program Files/Blender Foundation/Blender 5.2/blender.exe"
for g in "$@"; do
  "$B" -b --python build_$g.py -- bake > ../renders/bake3_$g.log 2>&1
  echo "$g: done=$(grep -c '\] DONE\|DONE' ../renders/bake3_$g.log) tracebacks=$(grep -c Traceback ../renders/bake3_$g.log)"
  grep -A3 "Error" ../renders/bake3_$g.log | grep -v unregister | grep -v bl_rna | head -4
done
