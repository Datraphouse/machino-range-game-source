# quick look at any photo-camera gun: bash pq.sh <id> "x0,y0,x1,y1" ...   (build + photo render + close-up pairs c1..cN; full gate = pg.sh)
cd "$(dirname "$0")"; g=$1; shift; S="$(cygpath -m "$LOCALAPPDATA")"/Temp/claude/s/669932849831/scratchpad; B="/c/Program Files/Blender Foundation/Blender 5.2/blender.exe"; rm -f $g.blend refcam/${g}_r.png $S/c[0-9]*.jpg
"$B" -b --python build_$g.py -- norender > prev_$g.log 2>&1; grep -E "^BAD|SKIP|Error|TRIANG|^OPTIC" prev_$g.log | grep -v "mcp\|addon\|unregister" | cut -c1-420 | tail -16
[ -f $g.blend ] || { echo BUILD FAILED; tail -5 prev_$g.log; exit 1; }
"$B" -b $g.blend --python refcam_render.py -- $g > /dev/null 2>&1; python refcam_cmp.py $g "C:/Users/USER/Downloads/Armor Wars Royale/redo/${g}_match.jpg"
k=1; for c in "$@"; do python cmpc.py $g $S/c$k.jpg $c & k=$((k+1)); done; wait
