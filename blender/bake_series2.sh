B="/c/Program Files/Blender Foundation/Blender 5.2/blender.exe"
for g in reissue defender trusted peb response; do
  "$B" -b --python build_$g.py -- render bake > ../renders/bake_$g.log 2>&1
  echo "$g $(grep -c DONE ../renders/bake_$g.log)"
done
echo ALLDONE
