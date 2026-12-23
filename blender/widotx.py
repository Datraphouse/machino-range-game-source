import sys, numpy as np; sys.path.insert(0,'refcam'); sys.path.insert(0,'.')
from refcam.otx_vp import CAM as C
def pair(n,P,Q):
    q=np.array([C.at_y(*P,20)[0],20.,C.at_y(*P,20)[1]]); F=lambda q: np.r_[np.array(C.proj(q[0],q[1],q[2]))-P, np.array(C.proj(q[0],-q[1],q[2]))-Q]
    for _ in range(20): r=F(q); J=np.array([(F(q+h)-r)/.01 for h in np.eye(3)*.01]).T; q=q-np.linalg.lstsq(J,r,rcond=None)[0]
    print(f'{n:16s} x {q[0]:7.1f} half {q[1]:5.1f} z {q[2]:6.1f} err {np.abs(F(q)).max():.1f}')
def round_(n,u,v1,v2):   # silhouette of a round body on the axis plane: tangent rays -> centre z, radius
    from math import hypot
    x=C.at_y(u,(v1+v2)/2,0)[0]; best=None
    for zc in np.arange(-80,120,.25):
        rs=[]
        for v in (v1,v2):
            O=-np.array([C.X,C.Y,C.Z])@C.T; d=np.array([C.X,C.Y,C.Z])@C.ray(u,v); a=O[1:]-np.array([0,zc]); dd=d[1:]/np.linalg.norm(d[1:]); rs.append(abs(a[0]*dd[1]-a[1]*dd[0]))
        if best is None or abs(rs[0]-rs[1])<best[0]: best=(abs(rs[0]-rs[1]),zc,sum(rs)/2)
    print(f'{n:16s} x {x:7.1f} zc {best[1]:6.1f} r {best[2]:5.1f}')
for a in (('supp f',100,336.3,407.2),('supp knurl',220,328.4,401),('supp sleeve',310,324,395.6),('supp ring',340,323.4,392.8),('neck',361,342.6,370.6),('collar',410,336,373.4),('ring',442,337,368),('barrel',510,335.4,361.6),('gas block',410,292.2,320.6),('gas mid',480,291.6,318),('gas rear',550,287.6,315.4),('gas pin',574,291,309),('hg ring',580,329,359.6),('gas ring',586,281,313.4),('lens',855,186.4,244),('eyepiece',1021,182,238),('laser',910,231,253),('dial',985,196,228)): round_(*a)
pair('gas blk front',(400,294.6),(391,293.6)); pair('blk foot',(375,341.6),(366,340.4)); pair('hg front top?',(616,270.6),(596,271)); pair('hg bottom',(626,400.6),(600,402)); pair('cover front low',(748,274),(737,266)); pair('cover front top',(760,264.6),(746,260)); pair('hood tip',(862,199),(834,203)); pair('hood top',(846,174),(832,174)); pair('mag floor',(1082,563),(1063,556)); pair('mag body front',(1101,482),(1097,484)); pair('butt top',(1325,290),(1314,280)); pair('cheek front',(1196,266),(1172,264)); pair('tube/stock',(1157,287),(1148,288)); pair('guard fr',(961,383),(946,384)); pair('guard bot',(970,421),(956,420)); pair('grip front',(1034,480),(1032,478)); pair('thumbhole',(1156,330),(1114,328)); pair('rear hole',(1306,330),(1266,326)); pair('butt hole bot',(1290,397),(1264,390)); pair('laser far',(873,232),(833,231)); pair('cover rear',(1062,268.6),(1044,254)); pair('cover slot thru',(770,272.6),(770,272))
for n,u,vs,y in (('hg 680',680,(268,300,322,358,386),22),('hg 640',640,(270,327,389),22),('body 900',900,(258,286,331,353,391),20),('body 1000',1000,(252,276,290,325,346,381),20),('stock 1200',1200,(263,280,316,467),18),('stock 1300',1300,(281,395,470),18),('grip 1050',1050,(385,421,514),14),('scope 900',900,(173,211,229),20),('mag',1150,(445,602),12)):
    print(n,'x',round(C.at_y(u,vs[0],y)[0],1),'z',[round(C.at_y(u,v,y)[1],1) for v in vs])
