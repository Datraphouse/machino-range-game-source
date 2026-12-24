S="$(cygpath -m "$LOCALAPPDATA")/Temp/claude/s/669932849831/scratchpad"; cd "$1/blender"; g=$2; shift 2; B="/c/Program Files/Blender Foundation/Blender 5.2/blender.exe"; export MSYS2_ARG_CONV_EXCL='*'; k=1
for c in "$@"; do "$B" -b $g.blend --python refcam_zoom.py -- $g "$c,4,$k" >/dev/null 2>&1 & k=$((k+1)); [ $(( (k-1)%2 )) = 0 ] && wait; done; wait
python - "$S" "$g" "$@" <<'P'
import sys; from PIL import Image
S,g=sys.argv[1:3]; ref=Image.open('../refs/myth/%s_ref.jpg'%g).convert('RGB')
for k,c in enumerate(sys.argv[3:],1):
    b=[int(v) for v in c.split(',')]; r=Image.open('refcam/%s_z%d.png'%(g,k)).convert('RGBA'); m=Image.new('RGB',r.size,(255,255,255)); m.paste(r,(0,0),r); a=ref.crop(b).resize(r.size,3); v=r.size[0]>r.size[1]*1.2
    o=Image.new('RGB',(r.size[0],r.size[1]*2+8) if v else (r.size[0]*2+8,r.size[1])); o.paste(a,(0,0)); o.paste(m,(0,r.size[1]+8) if v else (r.size[0]+8,0)); o.save(S+'/zz%d.jpg'%k,quality=92)
P
