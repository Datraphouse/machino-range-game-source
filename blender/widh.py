import sys; sys.path.insert(0,'.'); sys.path.insert(0,'refcam'); from hlx_vp import CAM as c
import numpy as np
f=lambda q:tuple(round(v,1) for v in q)
print('front face x=-4', {n:f(c.at_x(*p,-4)) for n,p in dict(botL=(70,474),botR=(103,493),wideR=(110,428),wideL=(60,430),wideL2=(65,370),midR=(103,360),upR=(93,310),upL=(64,300),upR2=(102,262),upL2=(72,250),plugT=(92,211.5),plugR=(100,226),plugB=(84.5,279)).items()})
print('cover front', {x:{n:f(c.at_x(*p,x)) for n,p in dict(topL=(84,181),topR=(105,184),R=(113,200),Rlow=(104,240),botR=(119,270),Lbot=(65,245),L=(68,222)).items()} for x in (-2,2)})
print('collar', {x:{n:f(c.at_x(*p,x)) for n,p in dict(top=(78,341),r=(101,405),bot=(87,461)).items()} for x in (0,-4)}, {n:f(c.at_x(*p,0)) for n,p in dict(ftop=(66,350),fl=(53.5,392),fb=(75,453),br=(80.5,405),bl=(58.3,391)).items()})
for y in (0,14,21,29,31):
    print('y',y,{n:f(c.at_y(*p,y)) for n,p in dict(shrB=(103,493),covT=(850,155),covLowF=(120,269),facet=(130,308),facet2=(130,377),belly=(808,508),slotL=(318,205),box=(790,440),cylLF=(985,250),cylLR=(1155,232),cylLoF=(985,346),cylLoR=(1152,327),mouth1=(977,243),cylTopF=(962,203),win=(1130,190),strap=(1145,153),strapT=(1140,138),guard=(1062,523),trig=(1060,502),gripT=(1230,270),gripB=(1190,655),baseB=(1203,707),baseR=(1303,660),ham=(1225,188),sight=(1135,125)).items()})
