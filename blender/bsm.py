import sys; sys.path.insert(0,'refcam'); sys.path.insert(0,'.')
import numpy as np
exec(open('refcam/bsx_vp.py').read().split("if __name__")[0]); C=CAM
def V(u,v,y): r=np.array([(u-C.pp[0])/C.f,(v-C.pp[1])/C.f,1.]); x,z,k=np.linalg.solve(np.stack([C.X,C.Z,-r],1),-(C.T+C.Y*y)); return round(float(x),1),round(float(z),1)
def Vx(u,v,x): r=np.array([(u-C.pp[0])/C.f,(v-C.pp[1])/C.f,1.]); y,z,k=np.linalg.solve(np.stack([C.Y,C.Z,-r],1),-(C.T+C.X*x)); return round(float(y),1),round(float(z),1)
def pj(x,y,z): c=C.T+C.X*x+C.Y*y+C.Z*z; return round(C.pp[0]+C.f*c[0]/c[2],1),round(C.pp[1]+C.f*c[1]/c[2],1)
