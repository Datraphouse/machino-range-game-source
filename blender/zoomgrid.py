import sys
from PIL import Image,ImageDraw
src,x0,y0,x1,y1,out=sys.argv[1],*map(int,sys.argv[2:6]),sys.argv[6]
s=960/max(x1-x0,y1-y0)
im=Image.open(src).convert('RGB').crop((x0,y0,x1,y1)); im=im.resize((int((x1-x0)*s),int((y1-y0)*s)));d=ImageDraw.Draw(im)
for k in range(0,max(x1-x0,y1-y0)+1,10):
  c=(255,0,0) if k%50==0 else (130,180,255)
  if k<=x1-x0: d.line([(k*s,0),(k*s,im.height)],fill=c); 
  if k<=y1-y0: d.line([(0,k*s),(im.width,k*s)],fill=c)
  if k%50==0: d.text((k*s+2,2),str(x0+k),fill=(255,0,0)); d.text((2,k*s+2),str(y0+k),fill=(255,0,0))
im.save(out)
