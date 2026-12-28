# python cmpc.py <id> out x0,y0,x1,y1 ... : photo | model crops side by side
import sys; from PIL import Image
g,out=sys.argv[1:3]; a=Image.open(f'../refs/myth/{g}_ref.jpg').convert('RGB'); b=Image.open(__import__('os').environ.get('RC_OUT') or f'refcam/{g}_r.png').convert('RGBA'); w=Image.new('RGBA',b.size,'white'); w.alpha_composite(b); b=w.convert('RGB').resize(a.size)
R=[]
for c in sys.argv[3:]:
    c=tuple(map(int,c.split(','))); h=int((c[3]-c[1])*780/(c[2]-c[0])); r=Image.new('RGB',(1570,h+6)); [r.paste(im.crop(c).resize((780,h),3),(i*790,0)) for i,im in enumerate((a,b))]; R.append(r)
o=Image.new('RGB',(1570,sum(r.height for r in R))); y=0
for r in R: o.paste(r,(0,y)); y+=r.height
o.save(out)
