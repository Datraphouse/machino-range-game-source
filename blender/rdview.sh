#!/bin/bash
# bash rdview.sh id[:DrumParts] ... : rebuild + quick views (whole gun + the drum alone), three at a time
cd "$(dirname "$0")"; B="/c/Program Files/Blender Foundation/Blender 5.2/blender.exe"; export B; W=$(cygpath -m "$PWD")
printf "%s\n" "$@" | xargs -P 3 -I{} bash -c 'IFS=: read g d <<< "{}"; "$B" -b --python build_$g.py > qv/$g.log 2>&1; "$B" -b --factory-startup $g.blend --python quickview.py -- "'$W'/qv/$g" >> qv/$g.log 2>&1; "$B" -b --factory-startup $g.blend --python quickview.py -- "'$W'/qv/${g}_d" $d >> qv/$g.log 2>&1; echo "== $g"; grep -E "RDRUM|TRIANGLES |Error|line [0-9]+, in " qv/$g.log | grep -v "mcp\|addon" | cut -c1-240'
