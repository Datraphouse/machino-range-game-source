import numpy as np
def vp(L):
    A=[];b=[]
    for (x0,y0),(x1,y1) in L:
        n=np.array([y1-y0,x0-x1],float); w=np.hypot(*n); n/=w; A.append(n*w**.5); b.append((n@[x0,y0])*w**.5)
    A=np.array(A);b=np.array(b); p=np.linalg.lstsq(A,b,rcond=None)[0]
    for (a,c) in L: 
        s=(c[1]-a[1])/(c[0]-a[0]); m=((a[0]+c[0])/2,(a[1]+c[1])/2); print('  line',a,c,'slope %.3f want %.3f'%(s,(p[1]-m[1])/(p[0]-m[0])))
    return p
