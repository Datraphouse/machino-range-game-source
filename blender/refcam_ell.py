# python refcam_ell.py : fit f, lateral slope and radius from a round muzzle face (left, right, top, bottom extents + where top/left touch)
import sys, math, itertools, numpy as np
from refcam_vp import Cam
def ell(C, r, x=0): P=np.array([C.proj(x, r*math.cos(t), r*math.sin(t)) for t in np.linspace(0,2*math.pi,181)]); a,b=P[:,0],P[:,1]; return np.array([a.min(),a.max(),b.min(),b.max(),a[b.argmin()],b[a.argmin()]])
def fit(ref, vp, pp, org, s, T, w=(1,1,1,1,.4,.4), F=range(1200,4200,150), L=np.arange(.1,.6,.03)):
    best=[]
    for f in F:
        for l in L:
            for vx in (0,):
                C=Cam(ref,vp,f,l,pp,org,s,0); R=(T[3]-T[2])/2/s
                for r in np.linspace(R*.95,R*1.06,9):
                    e=ell(C,r)-np.array(T); best.append((float((np.array(w)*e*e).sum()),f,round(float(l),3),round(float(r),2),[round(float(q),1) for q in e]))
    best.sort(key=lambda q:q[0]); return best[:6]
if __name__=='__main__':
    for o in ((131,356),(130,355.5),(132,356)):
        for b in fit('../refs/myth/pfe_ref.jpg',(4320,-289),(704,384),o,5.5,(95,168,262,449,125,330))[:3]: print(o,b)
