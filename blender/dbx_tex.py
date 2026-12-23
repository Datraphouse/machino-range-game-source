# run after baking dbx: deeper plasma blue, softer steel (reads the untouched copies in blender/dbx_tex_orig)
from PIL import Image; import numpy as np, os
h=os.path.dirname(os.path.abspath(__file__)); src=h+'/dbx_tex_orig/'; dst=h+'/../game/assets_uc_dbx/'
for g in ('upper','lower','attach'):
    o=np.asarray(Image.open(src+g+'_orm.png').convert('RGB')).astype(float).copy(); m=o[...,2]>150
    o[...,1]=np.where(m,np.clip(o[...,1]*.8+82,0,255),o[...,1]); Image.fromarray(o.astype('uint8')).save(dst+g+'_orm.png')
    if g!='attach':
        c=np.asarray(Image.open(src+g+'_color.png').convert('RGB')).astype(float); c=np.where(m[...,None],c*.82,c); Image.fromarray(c.astype('uint8')).save(dst+g+'_color.png')
a=np.asarray(Image.open(src+'attach_color.png').convert('RGB')).astype(float).copy(); w=np.clip((a[...,2]-a[...,0]-20)/30,0,1)[...,None]
d=255*(a/255)**np.array([2.6,1.7,1.15]); hot=np.clip((a.min(2)-205)/30,0,1)[...,None]; d=d*(1-hot)+a*hot
Image.fromarray((a*(1-w)+d*w).clip(0,255).astype('uint8')).save(dst+'attach_color.png')
