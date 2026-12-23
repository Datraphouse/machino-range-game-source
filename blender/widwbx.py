import sys, numpy as np; sys.path.insert(0,'refcam'); sys.path.insert(0,'.')
from refcam.wbx_vp import CAM as C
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
for a in (('tube nose',165,559,None),): pass
for a in (('launch rear',520,535,640),('launch cage',560,530,632),('top tube',300,352,384)): round_(*a)
P={'slide top':((39,256),(11.5,252)),'slide mid':((42,330),(11.5,322)),'slide bot':((49,399),(24,390)),'rail':((31.5,238),(17.5,237)),'ridge':((38.5,222),(35.5,222)),'box top':((100,424),(56.5,416)),'box mid':((101,480),(56.5,468)),'box bot':((102,548),(66,532)),'stem':((126,413.5),(103,408)),'plate':((180,576),(141,556)),'launch top':((166,610),(111.5,600)),'launch low':((160,770),(119,745)),'optic front':((836,186),(778.5,182)),'optic top':((845,124),(793,122)),'opt rail':((743,222),(712.5,220)),'opt block':((834,228),(780,224)),'low bot':((205,824),(172,803)),'hammer':((1070,336),(1040,333))}
for n,(a,b) in P.items(): pair(n,a,b)
for n,u,vs,y in (('slide 80',80,(250,392),18),('body 200',200,(240,278,343,352,390),18),('body 600',600,(230,248,283,296,370),18),('body 780',780,(234,250,274,287,356),18),('lowbox 200',200,(405,430,545),22),('lowbox 600',600,(390,470,490),22),('lowbox 700',700,(480,487),22),('frame 740',740,(390,482),18),('block 780',780,(360,500),20),('frame 900',900,(437,463),16),('guard',890,(480,607),8),('grip 1000',1000,(372,745),14),('grip 1100',1100,(505,715),14),('ham',1088,(337,352),6),('pump 230',230,(697,824),26),('pump 540',540,(650,758),26),('launch 300',300,(560,690),26),('fg 700',700,(500,548,640,690),22),('fg 790',790,(515,533,650),22),('optic 880',880,(117,190,230),18),('cylwin 920',920,(290,318,340,384,407,425),30),('cyl 880',880,(445,280),20)):
    print(n,'x',round(C.at_y(u,vs[0],y)[0],1),'z',[round(C.at_y(u,v,y)[1],1) for v in vs])
