#!/bin/bash
# Build + quick render + anti-slab gate + comparison sheet for one Rare gun.
# bash rare_gate.sh <id> "<Ref Name.jpg>"      (run from anywhere)
ID=$1; REF=$2
B="/c/Program Files/Blender Foundation/Blender 5.2/blender.exe"
H="$(cd "$(dirname "$0")" && pwd)"; R="$H/.."
cd "$H" && "$B" -b --python build_$ID.py -- render quick 2>&1 | grep -E "TRIANGLES|^Error|Error:|line [0-9]+, in <|Exception" | grep -v "mcp\|addon_utils\|unregister" | cut -c1-300
cd "$H/dna" && "$B" -b --factory-startup --disable-autoexec ../$ID.blend --python deep_study.py -- deep_ours/$ID.json ours 2>&1 | grep -E "^OK|Error:"
python slab_check.py deep_ours/$ID.json | grep -E "\*|SLAB|within|arch| flat "
python width_check.py deep_ours/$ID.json
cd "$R" && python - "$ID" "$REF" <<'EOF'
import sys
from PIL import Image
i, ref = sys.argv[1], sys.argv[2]
r = Image.open('C:/Users/USER/Downloads/Armor Wars Royale/Uncommon Grade/' + ref).convert('RGB'); r.thumbnail((960, 540))
fs = ['side', 'q_front_hi', 'q_rear_hi', 'q_front_low', 'top']
T = [Image.open('renders/%s/%s.png' % (i, f)).convert('RGB').crop((80, 45, 880, 495)).resize((960, 540)) for f in fs]
s = Image.new('RGB', (1920, 1620), 'white'); s.paste(r, (0, 0)); s.paste(T[0], (960, 0))
for k, t in enumerate(T[1:]): s.paste(t, ((k % 2) * 960, 540 + (k // 2) * 540))
s.save('renders/%s/sheet.jpg' % i, quality=86); print('SHEET renders/%s/sheet.jpg' % i)
EOF
