import sys; from PIL import Image
tag,z,sc,*vs=sys.argv[1:]; z=float(z); sc=float(sc); D='out/'; T=Image.open('../../refs/sundance/turn.jpg').convert('RGB'); H=Image.open('../../refs/sundance/hero.jpg').convert('RGB'); CX=dict(f=201,b=570,s=934)
W=800; hh=1000; out=[]
for v in vs:
    k,_,box=v.partition('@'); a=Image.open(f'{D}{tag}_{k}.png').convert('RGB').resize((W,hh),3); s=545/1.85
    if box: r=H.crop([int(q) for q in box.split(',')]); r=r.resize((W,int(r.height*W/r.width)),3).crop((0,0,W,hh))
    else: h=sc*s; w=h*.8; cy=605-z*s; r=T.crop((int(CX[k]-w/2),int(cy-h/2),int(CX[k]+w/2),int(cy+h/2))).resize((W,hh),3)
    out.append((a,r))
im=Image.new('RGB',(W*len(out),2*hh)); [ (im.paste(a,(i*W,0)),im.paste(r,(i*W,hh))) for i,(a,r) in enumerate(out)]; q=min(1,1900/im.width); im.resize((int(im.width*q),int(im.height*q)),3).save(D+tag+'c.jpg',quality=90)
