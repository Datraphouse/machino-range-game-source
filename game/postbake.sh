# postbake.sh gameid oldv newv : waits for the bake, then packs and bundles
until [ -f ../blender/bakeq.done ]; do sleep 3; done
cat ../blender/bakeq.done
python pack_series2.py $1 2>&1 | tail -2 && python partcheck.py $1 | tail -3 && python make_stubs.py | tail -1 && npx esbuild src/anim.js --bundle --format=iife --outfile=dist/anim/anim.js 2>&1 | tail -1 && sed -i "s/v=$2/v=$3/g" dist/anim/index.html && cp fireqa.js oneqa.js rlq.js dist/anim/ && grep -o "v=[0-9]*" dist/anim/index.html | head -1
