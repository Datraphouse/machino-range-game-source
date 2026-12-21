# bake + meta + entries + bundle for one or more registered ids: bash leg_ship.sh id1 id2 ...
cd "$(dirname "$0")"
B="/c/Program Files/Blender Foundation/Blender 5.2/blender.exe"
tasklist 2>/dev/null | grep -qi bash || true
(nohup bash leg_queue.sh > /dev/null 2>&1 &)
for id in "$@"; do grep -q "packed $id" leg_queue.log 2>/dev/null && sed -i "/packed $id/d" leg_queue.log; sed -i "/^$id$/d" leg_done.txt; echo $id >> leg_queue.txt; done
for id in "$@"; do until grep -q "packed $id" leg_queue.log; do sleep 10; done; "$B" -b $id.blend --python rare_meta.py -- meta/$id.json > /dev/null 2>&1; echo "baked $id $(grep "packed $id" leg_queue.log)"; done
python -I leg_entries.py | tail -1 && python -I leg_insert.py | tail -1
cd ../game && node_modules/.bin/esbuild src/anim.js --bundle --format=iife --outfile=dist/anim/anim.js 2>&1 | tail -1
v=$(grep -o "v=29[a-z]*" dist/anim/index.html | head -1); n="v=29$(python -I -c "import sys;s=sys.argv[1][4:];print((s[:-1]+chr(ord(s[-1])+1)) if s and s[-1]<'z' else s+'a')" "$v")"
sed -i "s/$v/$n/g" dist/anim/index.html; echo "index $n"
