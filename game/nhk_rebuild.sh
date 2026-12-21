set -e
cd "$(dirname "$0")/../blender"
B="/c/Program Files/Blender Foundation/Blender 5.2/blender.exe"
bash myth_gate.sh nhk "Nighthawk.jpg" 2>&1 | grep -E "TRIANG|starred|WIDTH"
"$B" -b nhk.blend --python conn_check.py 2>&1 | grep -E "FLOAT|CONN_CHECK"
"$B" -b --python build_nhk.py -- render bake > bake_nhk.log 2>&1; tail -2 bake_nhk.log
"$B" -b nhk.blend --python rare_meta.py -- meta/nhk.json >/dev/null 2>&1
python -I leg_entries.py | tail -1; python -I leg_insert.py | tail -1
cd ../game && python pack_series2.py nhk && node build.mjs nhk | tail -1
node_modules/.bin/esbuild src/anim.js --bundle --format=iife --outfile=dist/anim/anim.js 2>&1 | tail -1
sed -i 's/v=36a/v=36b/g' dist/anim/index.html
D="C:/Users/USER/Downloads/Armor Wars Royale/Machino Range/game"
cp dist/anim/anim.js dist/anim/index.html dist/anim/nhk* "$D/"; cp ../NIGHTHAWK.html "$D/NIGHTHAWK_inspect.html"; echo DEPLOYED
