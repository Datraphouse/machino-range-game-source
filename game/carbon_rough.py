# roughen dark low-metal surfaces (carbon, polymer) so they stop mirroring the sky at grazing angles; gold and steel untouched. usage: carbon_rough.py assets_uc_<id> [min_rough 0-255]
import sys,os,numpy as np; from PIL import Image
D=sys.argv[1]; lo=float(sys.argv[2]) if len(sys.argv)>2 else 122
for z in ('upper','lower','attach'):
    f=os.path.join(D,z+'_orm.png'); a=np.asarray(Image.open(f).convert('RGB')).copy(); r=a[...,1].astype(float); k=np.clip((150-a[...,2].astype(float))/30,0,1)*(r>20)
    a[...,1]=np.clip(r*(1-k)+np.maximum(r*1.62,lo)*k,0,255).astype(np.uint8); Image.fromarray(a).save(f); print(z,'changed',round(float((k>.5).mean()),2))
