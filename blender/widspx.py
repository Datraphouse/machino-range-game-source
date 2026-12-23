import sys; sys.path[:0]=['.','refcam']
from spx_vp import CAM as c
import numpy as np
def pair(n,far,near):
    best=None
    for x in np.arange(60,-420,-.5):
        a=c.at_x(*far,x); b=c.at_x(*near,x); e=abs(a[1]-b[1])
        s=a[0]+b[0]
        if best is None or abs(s)<best[0]: best=(abs(s),x,b[0],a[1],b[1])
    print(f'{n:14s} centred at x {best[1]:7.1f} half {best[2]:6.1f}  z far {best[3]:6.1f} near {best[4]:6.1f}')
for a in (('top flat',(196,123),(228,130.5)),('wide',(170,176),(230.5,190)),('seam',(171,209),(229,222.5)),('low',(176,286),(221,302)),('keel',(191,460),(229,483)),('optic top',(937.5,21),(976,23.5)),('optic bot',(917,105),(970,109)),('handle',(307,576),(336,595)),('nub',(260,515),(282,522)),('bore',(177,218.5),(201,221))): pair(*a)
print('brake'); 
for u,v in ((140,349),(131,460),(80,465),(70,355),(190,455),(175,346),(58,389)): print(u,v,[round(q,1) for q in c.at_y(u,v,0)])
print('cyl');
for u,v in ((1050,163),(1100,300),(1000,352),(905,170),(1108,250),(898,235),(1090,345)): print(u,v,[round(q,1) for q in c.at_y(u,v,0)],[round(q,1) for q in c.at_y(u,v,14)],[round(q,1) for q in c.at_y(u,v,22)])
xs=[round(c.at_y(910,q,0)[0],1) for q in (236,295)]; print('mouth x',xs)
for y in (0,18): print('y',y,{n:tuple(round(q,1) for q in c.at_y(u,v,y)) for n,(u,v) in dict(gripfront=(1131,500),gripback=(1306,500),basefront=(1132,700),baseback=(1349,640),hammer=(1210,158),frametop=(1050,138),framebot=(1000,385),shtop=(400,182),shbot=(400,274),lowtop=(400,308),lowbot=(330,437),keel=(300,480),optic=(1000,20),handlebot=(740,634)).items()})
