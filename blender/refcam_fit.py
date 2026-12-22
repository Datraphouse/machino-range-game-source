# refcam_fit.py: snap rough long-edge guesses to real edges (sub-pixel) and solve the vanishing point robustly
import numpy as np
from PIL import Image
def snap(ref, L, R=4):
    g=np.asarray(Image.open(ref).convert('L')).astype(float); out=[]
    def samp(x,y):
        i,j=int(x),int(y); a,b=x-i,y-j; return (g[j,i]*(1-a)+g[j,i+1]*a)*(1-b)+(g[j+1,i]*(1-a)+g[j+1,i+1]*a)*b
    for (x0,y0),(x1,y1) in L:
        P=[]; n=int(abs(x1-x0)/2)
        for k in range(n+1):
            x=x0+(x1-x0)*k/n; y=y0+(y1-y0)*k/n; t=np.arange(-R,R+.01,.25); v=np.array([samp(x,y+q) for q in t]); d=np.abs(v[4:]-v[:-4]); i=d.argmax()
            if 0<i<len(d)-1 and d[i]>8: o=(d[i-1]-d[i+1])/(2*(d[i-1]-2*d[i]+d[i+1])+1e-9); P.append((x,y+t[i]+.5+o*.25))
        P=np.array(P)
        if len(P)<8: out.append(None); continue
        m=np.ones(len(P),bool)
        for _ in range(6): c=np.polyfit(P[m,0],P[m,1],1); r=P[:,1]-np.polyval(c,P[:,0]); s=max(.12,1.5*np.median(abs(r[m]))); m=abs(r)<2*s
        out.append((c[0],c[1],P[m,0].mean(),np.ptp(P[m,0]),m.mean(),abs(r[m]).mean()))
    return out
def vp(F):
    F=[f for f in F if f and f[4]>.5]; xm=np.array([f[2] for f in F]); m=np.array([f[0] for f in F]); y=np.array([f[0]*f[2]+f[1] for f in F]); w=np.array([f[3]*f[4]/(f[5]+.1) for f in F])
    for _ in range(12):                      # y_vp = y + m (X - x)  -> linear in (X, Y): m*X - Y = m*x - y
        A=np.stack([m,-np.ones_like(m)],1); b=m*xm-y; W=w[:,None]; v=np.linalg.lstsq(A*W,b*w,rcond=None)[0]; r=(A@v-b)/2500*1000; w=np.array([f[3]*f[4]/(f[5]+.1) for f in F])/(1+(r/4)**2)
    return v,r
