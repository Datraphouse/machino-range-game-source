import sys; sys.path[:0]=['.','refcam']
from spx_vp import CAM as C
import numpy as np, math
def round_(n,u,v1,v2):
    x=C.at_y(u,(v1+v2)/2,0)[0]; best=None
    for zc in np.arange(-90,60,.25):
        rs=[]
        for v in (v1,v2):
            O=-np.array([C.X,C.Y,C.Z])@C.T; d=np.array([C.X,C.Y,C.Z])@C.ray(u,v); a=O[1:]-np.array([0,zc]); dd=d[1:]/np.linalg.norm(d[1:]); rs.append(abs(a[0]*dd[1]-a[1]*dd[0]))
        if best is None or abs(rs[0]-rs[1])<best[0]: best=(abs(rs[0]-rs[1]),zc,sum(rs)/2)
    print(f'{n:16s} x {x:7.1f} zc {best[1]:6.1f} r {best[2]:5.1f}')
round_('cyl',1050,164,350); round_('cyl rear',1085,172,343); round_('brake front',78,354,465); round_('brake ring',142,349,459); round_('neck',165,354,450); round_('mid',178,347,452); round_('rear ring',200,343,455)
for x in (-205,-212,-218,-224): 
    a=C.at_x(910,236,x); b=C.at_x(909.7,295,x); print(x,[round(q,1) for q in a+b],'d',round(math.hypot(a[0]-b[0],a[1]-b[1]),1),'r', round(math.hypot(C.at_x(910,213.7,x)[1]-C.at_x(910.5,258,x)[1],0)/2,1),'rim',[round(q,1) for q in C.at_x(930,248,x)], [round(q,1) for q in C.at_x(937,290,x)])
print('fore near edge y,z', [[round(q,1) for q in C.at_x(u,v,-34)] for u,v in ((335,560),(331,500),(352,455),(375,410))])
print('lower shroud front', [[round(q,1) for q in C.at_x(u,v,-4)] for u,v in ((232,372),(265,345),(232,450),(240,437))])
for n,P in dict(rail=(428,420),railr=(617,410),gearc=(765,263),bolt=(808,370),frtop=(890,150),frlow=(1000,370),guardbot=(1010,525),guardfr=(945,460),trig=(1020,440),latch=(1160,280),gripbolt=(1232,428),basebolt=(1272,612),topback=(1128,108),optback=(1085,100),opthood=(1028,30),armend=(925,455),armlow=(860,500),handle=(745,634),windowbot=(740,555)).items(): print(n,P,[tuple(round(q,1) for q in C.at_y(*P,y)) for y in (10,15,20,25)])
