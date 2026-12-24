import numpy as np
from PIL import Image, ImageFilter, ImageDraw
A=np.asarray(Image.open('../refs/myth/bdi_ref.jpg').convert('RGB')).astype(int)
mx=A.max(2); sat=mx-A.min(2)
B=np.asarray(Image.fromarray(A.astype('uint8')).copy().filter(ImageFilter.GaussianBlur(1))).astype(int); g=B.min(2)
cand=(mx<188)|((A[...,2]<A[...,0]-14))|((mx<205)&(sat>30))
im=Image.fromarray((cand*255).astype('uint8')).copy().filter(ImageFilter.MaxFilter(3)).filter(ImageFilter.MinFilter(3)).filter(ImageFilter.MinFilter(3)).filter(ImageFilter.MaxFilter(3))
ImageDraw.floodfill(im,(0,0),128); q=np.asarray(im).copy()
im=Image.fromarray(q).copy(); keep=[]
for _ in range(600):
    z=np.argwhere(np.asarray(im)==0)
    if not len(z): break
    y,x=z[0]; ImageDraw.floodfill(im,(int(x),int(y)),60); s=np.asarray(im)==60; n=int(s.sum()); op=n>120 and A[s].min(1).mean()>205 and A[s].min(1).std()<14
    if n>90: keep.append((int(x),int(y),n,int(A[s].min(1).mean()),bool(op)))
    a=np.asarray(im).copy(); a[s]=128 if op else 255; im=Image.fromarray(a).copy()
f=np.asarray(im)==255; im=Image.fromarray((f*255).astype('uint8')).copy(); ImageDraw.floodfill(im,(450,250),77); f=np.asarray(im)==77
import os
q=Image.fromarray((f*255).astype('uint8')).copy(); ImageDraw.Draw(q).polygon([(1040,118),(1060,111),(1096,104),(1120,104),(1152,108),(1156,128),(1040,130)],fill=255); ImageDraw.Draw(q).polygon([(1060,335),(1070,335),(1070,357),(1062,352)],fill=0); ImageDraw.Draw(q).polygon([(864,20),(898,18),(900,30),(898,116),(862,116),(862,30)],fill=255); f=np.asarray(q)==255
Image.fromarray((f*255).astype('uint8')).save('refcam/bdi_mask.png'); print(keep,f.sum()); Image.fromarray(np.where(f[...,None],A,[255,0,255]).astype('uint8')).save(os.environ['LOCALAPPDATA'].replace('\\','/')+'/Temp/claude/s/669932849831/scratchpad/mask.jpg')
