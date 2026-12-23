# bash gvs.sh <id> : 6 all-round views of the built gun into the scratchpad v1..v6.jpg -> views.jpg
cd "$(dirname "$0")"; export MSYS2_ARG_CONV_EXCL='*'; S="$(cygpath -m "$LOCALAPPDATA")"/Temp/claude/s/669932849831/scratchpad; B="/c/Program Files/Blender Foundation/Blender 5.2/blender.exe"; rm -f $S/v[1-6].jpg
v(){ o=$1; shift; "$B" -b --factory-startup $G.blend --python glassview.py -- $S/v$o.jpg "$@" 2>&1 | grep "Error"; }; G=$1
v 1 0 1 0 & v 2 0 -1 0 & v 3 .02 .05 1 & wait; v 4 -.7 -.7 .3 & v 5 1 .35 .2 & v 6 .3 .5 -.8 & wait
python -c "
from PIL import Image
r=[Image.open('$S/v%d.jpg'%i) for i in range(1,7)]; w,h=r[0].size; o=Image.new('RGB',(2*w,3*h))
for i,x in enumerate(r): o.paste(x,(i%2*w,i//2*h))
o.thumbnail((1800,1800)); o.save('$S/views.jpg',quality=88); print(o.size)"
