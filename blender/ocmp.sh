#!/bin/bash
# bash ocmp.sh id PX0 PY0 MMPX  -> renders/<id>/cmp.png (ref top, ortho render blended + magenta outline below)
B="/c/Program Files/Blender Foundation/Blender 5.2/blender.exe"; cd "$(dirname "$0")"; ID=$1; REF=../refs/myth/${ID}_side.png
read W H < <(python -c "from PIL import Image; print(*Image.open('$REF').size)")
"$B" -b $ID.blend --python ortho_cmp.py -- $ID $2 $3 $4 $W $H ../renders/$ID/ocmp 2>&1 | grep -E "RAW|Error"
python - $REF ../renders/$ID/ocmp.raw.png ../renders/$ID/cmp.png <<'EOF'
import sys
from PIL import Image, ImageFilter
b=Image.open(sys.argv[1]).convert('RGBA'); r=Image.open(sys.argv[2]).convert('RGBA'); al=r.split()[3]
bl=Image.blend(b, Image.composite(r,b,al), 0.5); e=al.filter(ImageFilter.FIND_EDGES).point(lambda v:255 if v>40 else 0); bl.paste((255,0,255,255),mask=e)
W,H=b.size; o=Image.new('RGB',(W,H*2),'white'); o.paste(b.convert('RGB'),(0,0)); o.paste(bl.convert('RGB'),(0,H)); o.save(sys.argv[3]); print('CMP',sys.argv[3])
EOF
