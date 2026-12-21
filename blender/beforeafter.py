import sys
from PIL import Image, ImageDraw, ImageFont
g,name,ref,old=sys.argv[1:5]; d='../renders/%s/'%g; W=1800; S=Image.new('RGB',(W,1560),'white'); D=ImageDraw.Draw(S); F=ImageFont.truetype('arialbd.ttf',30)
def put(p,x,y,w,h,t):
    i=Image.open(p).convert('RGB'); m=i.convert('L').point(lambda v:255 if v<238 else 0).getbbox() if t!='YOUR REFERENCE' else None
    if m: i=i.crop((max(0,m[0]-10),max(0,m[1]-10),min(i.width,m[2]+10),min(i.height,m[3]+10)))
    k=min(w/i.width,(h-44)/i.height); i=i.resize((int(i.width*k),int(i.height*k)),Image.LANCZOS); S.paste(i,(x+(w-i.width)//2,y+44+(h-44-i.height)//2)); D.text((x+14,y+8),t,fill=(40,40,40),font=F)
put(ref,0,0,900,520,'YOUR REFERENCE'); put(old,900,0,900,520,'BEFORE'); put(d+'q_front_hi.png',0,520,900,520,'REBUILT'); put(d+'side.png',900,520,900,520,'SIDE'); put(d+'q_rear_hi.png',0,1040,900,520,'REAR'); put(d+'zfront.png',900,1040,900,520,'DETAIL')
S.save(d+'progress.jpg',quality=88)
