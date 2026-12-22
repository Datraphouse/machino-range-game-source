# python zg.py ref out x0 y0 x1 y1 scale : zoomed crop with a labelled 10/50 px grid
import sys
from PIL import Image, ImageDraw
r,o=sys.argv[1:3]; x0,y0,x1,y1=map(int,sys.argv[3:7]); k=float(sys.argv[7])
a=Image.open(r).convert('RGB').crop((x0,y0,x1,y1)).resize((int((x1-x0)*k),int((y1-y0)*k)),3); d=ImageDraw.Draw(a,'RGBA')
for x in range(x0-x0%10,x1,10): d.line([((x-x0)*k,0),((x-x0)*k,a.height)],fill=(255,0,0,110 if x%50==0 else 28)); x%50==0 and d.text(((x-x0)*k+2,1),str(x),fill=(255,0,0,255))
for y in range(y0-y0%10,y1,10): d.line([(0,(y-y0)*k),(a.width,(y-y0)*k)],fill=(0,0,255,110 if y%50==0 else 28)); y%50==0 and d.text((1,(y-y0)*k+1),str(y),fill=(0,0,255,255))
a.save(o,quality=93)
