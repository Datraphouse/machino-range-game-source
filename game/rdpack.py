# rdpack.py id:group,group ... : ship GLB + only the re-baked sheets at the old size; every other sheet goes back to its previous webp
import sys,os,shutil
from PIL import Image
for q in sys.argv[1:]:
    g,b=q.split(':'); b=b.split(','); d=[f'assets_{t}_{g}' for t in ('leg','rare','uc') if os.path.isdir(f'assets_{t}_{g}')][0]; shutil.copyfile(f'{d}/{g}.glb',f'dist/anim/{g}.glb')
    for gr in ('upper','lower','attach'):
        for k in ('color','normal','orm'):
            n=f'{g}_{gr}_{k}.webp'; old=f'pre_rdrum/webp/{n}'; dst=f'dist/anim/{n}'
            if gr not in b: shutil.copyfile(old,dst); continue
            src=f'{d}/{gr}_{k}.png'; assert os.path.getmtime(src)>os.path.getmtime('pre_rdrum/guns.bin')-7200,('stale',src)
            Image.open(src).convert('RGB').resize(Image.open(old).size,Image.LANCZOS).save(dst,quality=92 if k=='normal' else 88,method=6)
    print('packed',g,b)
