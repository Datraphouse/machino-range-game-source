#!/bin/bash
# gate without attachments that fold (e.g. bipod): bash gate_nb.sh <id> Obj1,Obj2   (after gate_c.sh built <id>.blend)
ID=$1; DROP=$2; B="/c/Program Files/Blender Foundation/Blender 5.2/blender.exe"; H="$(cd "$(dirname "$0")" && pwd)"
cd "$H" && "$B" -b $ID.blend --python-expr "import bpy
for n in '$DROP'.split(','):
    o=bpy.data.objects.get(n)
    if o: bpy.data.objects.remove(o, do_unlink=True)
bpy.ops.wm.save_as_mainfile(filepath='${ID}_nb.blend')" >/dev/null 2>&1
cd "$H/dna" && "$B" -b --factory-startup --disable-autoexec ../${ID}_nb.blend --python deep_study.py -- deep_ours/${ID}_nb.json ours 2>&1 | grep -E "Error:"
python slab_check.py deep_ours/${ID}_nb.json | grep -E "\*|SLAB|within"
python width_check.py deep_ours/${ID}_nb.json
