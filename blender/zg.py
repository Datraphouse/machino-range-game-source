# gridded zoom: python zg.py ref.jpg out.png x0 y0 x1 y1 scale [step]
import sys; from PIL import Image, ImageDraw, ImageFont
r,o,x0,y0,x1,y1,k=sys.argv[1],sys.argv[2],*map(int,sys.argv[3:7]),float(sys.argv[7]); st=int(sys.argv[8]) if len(sys.argv)>8 else 20
im=Image.open(r).convert('RGB').crop((x0,y0,x1,y1)).resize((int((x1-x0)*k),int((y1-y0)*k)),3); ov=im.copy(); d=ImageDraw.Draw(ov); f=ImageFont.load_default(15)
for u in range(-(-x0//st)*st,x1,st): d.line([((u-x0)*k,0),((u-x0)*k,im.height)],fill=(255,60,60) if u%(st*5)==0 else (0,190,90),width=1)
for v in range(-(-y0//st)*st,y1,st): d.line([(0,(v-y0)*k),(im.width,(v-y0)*k)],fill=(255,60,60) if v%(st*5)==0 else (0,190,90),width=1)
im=Image.blend(im,ov,.45); d=ImageDraw.Draw(im)
for u in range(-(-x0//st)*st,x1,st): d.text(((u-x0)*k+2,1),str(u),fill=(255,0,0),font=f)
for v in range(-(-y0//st)*st,y1,st): d.text((1,(v-y0)*k+1),str(v),fill=(255,0,0),font=f)
im.save(o)
