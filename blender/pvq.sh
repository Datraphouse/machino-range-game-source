# quick look: build + photo render + crops only (full gate = pvi.sh)
cd "$(dirname "$0")"; S="$(cygpath -m "$LOCALAPPDATA")"/Temp/claude/s/669932849831/scratchpad; B="/c/Program Files/Blender Foundation/Blender 5.2/blender.exe"; rm -f icx.blend refcam/icx_r.png
"$B" -b --python build_icx.py -- norender > prev_icx.log 2>&1; grep -E "^BAD|SKIP|Error|TRIANG" prev_icx.log | grep -v "mcp\|addon\|unregister" | cut -c1-260 | tail -5
[ -f icx.blend ] || { echo BUILD FAILED; tail -5 prev_icx.log; exit 1; }
"$B" -b icx.blend --python refcam_render.py -- icx > /dev/null 2>&1; python refcam_cmp.py icx "C:/Users/USER/Downloads/Armor Wars Royale/redo/icx_match.jpg"
k=1; for c in "140,110,340,300" "320,140,560,320" "140,240,400,400" "500,190,760,400" "640,130,860,300" "690,220,900,400" "820,130,1040,300" "820,280,1060,420" "980,180,1140,420" "660,370,920,480" "850,380,1080,520" "1010,400,1240,690"; do python cmpc.py icx $S/c$k.jpg $c & k=$((k+1)); done; wait
