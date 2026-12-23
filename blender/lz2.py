import sys; sys.path[:0]=['.','refcam']
from lzx_vp import CAM
import numpy as np
B=np.stack([CAM.X,CAM.Y,CAM.Z],1); Bi=np.linalg.inv(B); o=-Bi@CAM.T
def on_x(u,v,x): d=Bi@np.array([(u-CAM.pp[0])/CAM.f,(v-CAM.pp[1])/CAM.f,1.]); t=(x-o[0])/d[0]; return o+t*d
def on_z(u,v,z): d=Bi@np.array([(u-CAM.pp[0])/CAM.f,(v-CAM.pp[1])/CAM.f,1.]); t=(z-o[2])/d[2]; return o+t*d
def ring(P,zc=None):
    best=None
    for x in np.arange(10,-760,-1):
        Q=np.array([on_x(u,v,x)[1:] for u,v in P])
        if zc is None:  # circle on y=0 with free z
            A=np.stack([2*Q[:,1],np.ones(len(Q))],1); s,_,_,_=np.linalg.lstsq(A,(Q**2).sum(1),rcond=None); z=s[0]
        else: z=zc
        r=np.hypot(Q[:,0],Q[:,1]-z); e=r.std()
        if best is None or e<best[0]: best=(e,x,z,r.mean())
    return np.round(best,2)
def m(u,v,y): return tuple(float(c) for c in np.round(CAM.at_y(u,v,y)[:2],1))

def pair(n,near,far):
    b=None
    for w in np.arange(-5,60,.05):
        a=CAM.at_y(*near,w); c=CAM.at_y(*far,-w); e=np.hypot(a[0]-c[0],.6*(a[1]-c[1]))
        if b is None or e<b[0]: b=(e,w,a[0],a[1],c[1])
    print('%-8s hw %.1f  x %.1f z %.1f/%.1f err %.2f'%(n,b[1],b[2],b[3],b[4],b[0]))
if __name__=='__main__':
    print('len',CAM.at_y(1118,290,0)[0],'grip',CAM.at_y(930,470,0),'trig',CAM.at_y(845,415,0))
    for n,P in {'tip':[(11,352),(13,373),(28,351.6),(30,371)],'ringA':[(150,322),(154,333),(156,347),(156.4,360),(155,374),(152,385)],'knF':[(88,331),(92,345),(94.4,360),(94,375),(91,390)],'knR':[(112,327),(117,337),(119,352),(119.4,366),(118,380),(115,388)],'chF':[(65,333),(63,342),(64,356),(66,370)],'neck':[(131,331),(135.4,342),(137,358),(136,373),(132,384)],'stkR':[(1063,216),(1071,223),(1077,236),(1079,250),(1077,263),(1070,276)],'stkM':[(1005,221),(1012,230),(1015,242),(1015,255)],'lensA':[(824,222),(832,232),(837,245),(838,260),(837,269)],'lensB':[(862,229),(870,245),(871,262)]}.items(): print(n,ring(P),'bore0',ring(P,0.0))
    pair('batTop',(594,649),(556.4,625)); pair('batKn',(592,733),(556.4,706)); pair('batBot',(597,790),(556.5,756.5))
    pair('railLip',(110,208),(100.4,206)); pair('railBot',(110,230),(103.6,229.4)); pair('hump',(121,181),(112,182))
    pair('belT',(132,438),(116.6,426)); pair('belB',(148,514),(123,499))
    pair('pane',(576,58),(676,49)); pair('paneB',(576.3,144),(674,144)); pair('sightF',(647,177),(630,176)); pair('buckle',(152,420),(133,419))
    pair('stkPad',(1086,214),(1067,217)); 
    for q in ((165,320.6),(165,389.2),(240,317.6),(240,385.4)): print(q,m(*q,0))
