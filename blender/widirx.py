import sys, numpy as np; sys.path.insert(0,'refcam'); sys.path.insert(0,'.')
from refcam.irx_vp import CAM as C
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
for a in (('muz collar',45,339.5,386),('bell cyl',955,308,370),('barrel rear',1035,262,281),('barrel col',1015,260.6,290),('scope front',1010,117,227),('scope neck',1125,148,201),('scope tube',1190,141,205),('scope eyebody',1290,133,205),('scope eye end',1355,143,195),('turret?',1155,104,138),('stock tube',1430,272,293),('cyl drum',1240,290,336),('elcan tube',1070,360,431)): round_(*a)
pair('brk f top',(82,334),(28,324.6)); pair('brk f bot',(82,399),(29,393)); pair('hg nose top',(374,268),(354,267)); pair('hg nose mid',(378.6,292),(346.6,286)); pair('hg nose low',(383,310),(343,308)); pair('nose side',(384,340),(343,308)); pair('mag front',(1174,505),(1157,503)); pair('magbase f',(1173.6,508),(1151,505)); pair('blk front',(1121,432),(1085,433)); pair('uprf',(1167,475),(1157,475)); pair('box front',(913,383),(882,378)); pair('box bot',(908,445),(884,436)); pair('rail front',(1094,247),(1074,245)); pair('rec nose',(1080,258),(1047,261)); pair('rearsight',(1288,222),(1272,221)); pair('ring foot',(1134,232),(1105,223)); pair('ring foot2',(1236,228),(1207,222)); pair('ring top',(1158,139),(1141,139)); pair('ring1 mid',(1147,170),(1137,170)); pair('grip front',(1349,455),(1346,455)); pair('butt top',(1524,240),(1512,240)); pair('thumb',(1409,400),(1434,404)); pair('strut hi',(1450,353),(1432,345)); pair('cheek front',(1416,250),(1390,248)); pair('brk window',(106,376),(140,374)); pair('bracket front',(966,310),(951,256)); pair('hg bot', (926,370),(910,366))
for n,u,vs,y in (('brake 200',200,(330.4,336,386,394.6),24),('hg 400',400,(267,291,306,316,322,371.6,378),22),('hg 700',700,(259,281,317,331,353.6,366),22),('hg 900',900,(255,275,290,327,345.4,362),22),('brkt 990',990,(250,300,319,343,369),24),('foregrip 990',990,(369,389,411,439),22),('foregrip 1060',1060,(360,434),18),('rec 1130',1130,(262,298,336),24),('rec 1220',1220,(244,262,291,339,341,388),22),('mag 1200',1200,(388,508,525),14),('stock 1350',1350,(248,272,300,328,338),18),('stock 1520',1520,(253,291,324,341,398,427),18),('butt',1550,(238,440),14),('grip 1360',1360,(394,470),14)):
    print(n,'x',round(C.at_y(u,vs[0],y)[0],1),'z',[round(C.at_y(u,v,y)[1],1) for v in vs])
