import sys; sys.path[:0]=['.','refcam']
from rwx_vp import CAM
import numpy as np
B=np.stack([CAM.X,CAM.Y,CAM.Z],1); Bi=np.linalg.inv(B); o=-Bi@CAM.T
def on_x(u,v,x): d=Bi@np.array([(u-CAM.pp[0])/CAM.f,(v-CAM.pp[1])/CAM.f,1.]); t=(x-o[0])/d[0]; return o+t*d
def on_z(u,v,z): d=Bi@np.array([(u-CAM.pp[0])/CAM.f,(v-CAM.pp[1])/CAM.f,1.]); t=(z-o[2])/d[2]; return o+t*d
def ring(P,zc=None):
    best=None
    for x in np.arange(60,-1100,-2):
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
    for w in np.arange(-5,120,.05):
        a=CAM.at_y(*near,w); c=CAM.at_y(*far,-w); e=np.hypot(a[0]-c[0],.6*(a[1]-c[1]))
        if b is None or e<b[0]: b=(e,w,a[0],a[1],c[1])
    print('%-8s hw %.1f  x %.1f z %.1f/%.1f err %.2f'%(n,b[1],b[2],b[3],b[4],b[0]))
def cyl(u,v,r,zc=0,yc=0):
    d=Bi@np.array([(u-CAM.pp[0])/CAM.f,(v-CAM.pp[1])/CAM.f,1.]); a=d[1]**2+d[2]**2; b=2*(d[1]*(o[1]-yc)+d[2]*(o[2]-zc)); c=(o[1]-yc)**2+(o[2]-zc)**2-r*r; D=b*b-4*a*c
    if D<0: return ('miss %.1f'%(np.sqrt(((o[1]-yc)*d[2]-(o[2]-zc)*d[1])**2/a)))
    t=(-b-np.sqrt(D))/2/a; p=o+t*d; return round(float(p[0]),1),round(float(np.degrees(np.arctan2(p[2]-zc,p[1]-yc))),1)
