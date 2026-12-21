# before/after trace sheets + scores for the video. Leaves every <gun>.blend as the NEW build.
B="/c/Program Files/Blender Foundation/Blender 5.2/blender.exe"
cd "$(dirname "$0")"; V=../renders/video; mkdir -p $V; echo "{}" > /tmp/scores.json
for spec in rifle:rifle:military shotgun:shotgun:knockemdead charge:charge:antimatter revolver:revolver:bigdady gun:pistol:sidearm09 reissue:reissue:reissue defender:defender:defender trusted:trusted:trusted peb:peb:peb response:response:response; do
  IFS=: read b g bl <<< "$spec"
  cp build_$b.py /tmp/new_$b.py; cp build_$b.py.bak_v1 build_$b.py
  "$B" -b --python build_$b.py >/dev/null 2>&1
  p0=$("$B" -b $bl.blend --python gun_trace.py -- $g 2>&1 | grep "^TRACE" | awk '{print $4}')
  s0=$(cd ..; python blender/trace_sheet.py $g | awk '{print $NF}'); cp ../renders/trace/${g}_trace.jpg $V/${g}_before.jpg
  cp /tmp/new_$b.py build_$b.py
  "$B" -b --python build_$b.py >/dev/null 2>&1
  p1=$("$B" -b $bl.blend --python gun_trace.py -- $g 2>&1 | grep "^TRACE" | awk '{print $4}')
  s1=$(cd ..; python blender/trace_sheet.py $g | awk '{print $NF}'); cp ../renders/trace/${g}_trace.jpg $V/${g}_after.jpg
  python -c "import json;d=json.load(open('/tmp/scores.json'));d['$g']=[$s0,$s1,$p0,$p1];json.dump(d,open('/tmp/scores.json','w'))"
  echo "$g side $s0 -> $s1   persp $p0 -> $p1"
done
cp /tmp/scores.json $V/scores.json
cp ../renders/trace/rifle_profiles.jpg $V/ 2>/dev/null
