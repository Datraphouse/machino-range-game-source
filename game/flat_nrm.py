# soften baked normal maps of smooth painted guns: python flat_nrm.py <assets dir> <keep 0..1> ; originals go to ../blender/texbak_*
import sys,os,shutil,glob
import numpy as np
from PIL import Image,ImageFilter
d,k=sys.argv[1],float(sys.argv[2]); b='../blender/texbak_'+d.split('_')[-1]
for f in glob.glob(d+'/*_normal.png'):
    s=b+'/'+os.path.basename(f)+'.full.png'; os.path.exists(s) or shutil.copy(f,s)
    im=Image.open(s).convert('RGB').filter(ImageFilter.MedianFilter(5)); a=np.asarray(im).astype(float)/127.5-1; a[...,:2]*=k; a[...,2]=np.sqrt(np.clip(1-(a[...,:2]**2).sum(2),0,1)); Image.fromarray(np.clip((a+1)*127.5+.5,0,255).astype('uint8')).save(f)
    print(f,round(float(a[...,:2].std()),4))
