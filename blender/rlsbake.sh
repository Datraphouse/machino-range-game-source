# rlsbake.sh gun : re-bake one launcher's 3D sight and install it as webp
rm -f rls_$1.done; "/c/Program Files/Blender Foundation/Blender 5.2/blender.exe" -b --python build_rls_$1.py -- bake > bake_rls_$1.log 2>&1
python - $1 <<'P'
import sys,shutil,os; from PIL import Image
g=sys.argv[1]; A=f'../game/assets_leg_rls_{g}/'; D='../game/dist/anim/'
shutil.copy(A+f'rls_{g}.glb',D)
for p in ('upper','lower','attach'):
    for k in ('color','normal','orm'):
        o=D+f'rls_{g}_{p}_{k}.webp'; s=Image.open(o).size; Image.open(A+f'{p}_{k}.png').convert('RGB').resize(s,Image.LANCZOS).save(o,quality=88)
P
tail -c 400 bake_rls_$1.log | grep DONE > rls_$1.done; grep -c "exported glb" bake_rls_$1.log; ls -la ../game/dist/anim/rls_$1_upper_color.webp | cut -c25-
