import sys; sys.path[:0]=['.','refcam']
from kbx_vp import CAM
import numpy as np
B=np.stack([CAM.X,CAM.Y,CAM.Z],1); Bi=np.linalg.inv(B); o=-Bi@CAM.T
def on_x(u,v,x): d=Bi@np.array([(u-CAM.pp[0])/CAM.f,(v-CAM.pp[1])/CAM.f,1.]); t=(x-o[0])/d[0]; return o+t*d
def on_z(u,v,z): d=Bi@np.array([(u-CAM.pp[0])/CAM.f,(v-CAM.pp[1])/CAM.f,1.]); t=(z-o[2])/d[2]; return o+t*d
def ring(P,zc=None):
    best=None
    for x in np.arange(10,-520,-.5):
        Q=np.array([on_x(u,v,x)[1:] for u,v in P])
        if zc is None:  # circle on y=0 with free z
            A=np.stack([2*Q[:,1],np.ones(len(Q))],1); s,_,_,_=np.linalg.lstsq(A,(Q**2).sum(1),rcond=None); z=s[0]
        else: z=zc
        r=np.hypot(Q[:,0],Q[:,1]-z); e=r.std()
        if best is None or e<best[0]: best=(e,x,z,r.mean())
    return np.round(best,2)
def m(u,v,y): return tuple(float(c) for c in np.round(CAM.at_y(u,v,y)[:2],1))
