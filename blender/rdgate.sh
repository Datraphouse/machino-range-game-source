#!/bin/bash
cd "$(dirname "$0")"; export B="/c/Program Files/Blender Foundation/Blender 5.2/blender.exe"
printf "%s\n" "$@" | xargs -P 4 -I{} bash -c 'g={}; r=$("$B" -b $g.blend --python conn_check.py 2>&1 | grep -E "FLOAT.*(Drum|SpinCore|Ammo|Barrel|Receiver|Frame)|CONN_" | cut -c1-150 | tail -9); cd dna; "$B" -b --factory-startup --disable-autoexec ../$g.blend --python deep_study.py -- deep_ours/$g.json ours >/dev/null 2>&1; echo "== $g
$(python slab_check.py deep_ours/$g.json | grep -E "\*|SLAB" | grep -E "LOW|HIGH|SLAB" | cut -c1-80)
$r"'
