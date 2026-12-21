B="/c/Program Files/Blender Foundation/Blender 5.2/blender.exe"
for p in "pistol sidearm09" "shotgun knockemdead" "revolver bigdady" "sniper rampager" "charge antimatter" "reissue reissue" "defender defender" "trusted trusted" "peb peb" "response response"; do
  set -- $p; "$B" -b $2.blend --python gun_trace.py -- $1 2>&1 | grep -E "^TRACE|^FIT|Error:" 
done
echo ALLTRACE
