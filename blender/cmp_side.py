import sys
from PIL import Image
g,u0,u1=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]); d='../renders/%s/'%g
s=Image.open(d+'side.png').convert('RGB'); bb=s.convert('L').point(lambda v:255 if v<235 else 0).getbbox(); s=s.crop(bb)
r=Image.open('../refs/myth/%s_side.png'%g).convert('RGB'); bb=r.convert('L').point(lambda v:255 if v<225 else 0).getbbox(); r=r.crop((0,bb[1],r.width,bb[3]))
k=(u1-u0)/s.width; s=s.resize((int(s.width*k),int(s.height*k)),Image.LANCZOS); o=Image.new('RGB',(r.width,r.height+s.height+8),'white'); o.paste(r,(0,0)); o.paste(s,(u0,r.height+8)); o.save(d+'cmp.png')
