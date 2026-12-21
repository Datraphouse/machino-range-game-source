#!/bin/bash
# bash rdcheck.sh "id parts side|down" ... : rebuild, quick views, slide test - three guns at a time
cd "$(dirname "$0")"; B="/c/Program Files/Blender Foundation/Blender 5.2/blender.exe"; export B; export W=$(cygpath -m "$PWD")
printf "%s\n" "$@" | xargs -P 3 -L1 bash -c 'g=$0; d=$1; a=$2; "$B" -b --python build_$g.py > qv/$g.log 2>&1; F="-b --factory-startup $g.blend --python"
"$B" $F quickview.py -- $W/qv/$g >> qv/$g.log 2>&1 & "$B" $F quickview.py -- $W/qv/${g}_d $d >> qv/$g.dlog 2>&1 & "$B" $F slideclip.py -- $g $a 2>&1 | grep "CLIP\|Error:" > qv/$g.clip; wait
(echo "== $g"; grep -h "RDRUM\|Error: \|line [0-9]*, in <" qv/$g.log | grep -v unregister | cut -c1-200; grep -v "{}" qv/$g.clip) '
