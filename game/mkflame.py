"""Flameburst Engine (fbe) flamethrower sounds from Sonniss GDC recordings: gas burner, burning house, large ignition, burst swoosh, torch whoosh, Firestorm Flamer, RC Viggen jet blast,
426 Hemi and Corvette / Pantera V8, F40 wastegate, steel latches.
usage: python mkflame.py <raw_dir> <sfx/myth dir> <dir of wavio.py>"""
import sys,os,wave,glob; sys.path.insert(0,sys.argv[3])
from wavio import *
RAW,OUT=sys.argv[1:3]; C={}
def rd(k):
    if k not in C: C[k]=load(glob.glob((OUT if k.startswith('pbl_') else RAW)+'/*'+k+'*')[0])
    return C[k]
def src(k,rate=1,start=None):       # start None = 4 ms before the attack
    a=rd(k); e=np.sqrt(np.convolve((a**2).mean(1),np.ones(220)/220,'same'))
    if start is None: start=max(0,int(np.argmax(e>e.max()*.3))/SR-.004)
    if start=='pk': start=max(0,int(np.argmax(e[:int(1.5*SR)]))/SR-.016)
    a=a[int(start*SR):]
    if rate!=1: n=int(len(a)/rate); t=np.arange(n)*rate; a=np.stack([np.interp(t,np.arange(len(a)),a[:,c]) for c in(0,1)],1)
    return a
def shape(a,dur,fo,fi=.001):
    n=int(dur*SR); b=np.zeros((n,2)); m=min(n,len(a)); b[:m]=a[:m]; k=max(1,int(fi*SR)); b[:k]*=np.linspace(0,1,k)[:,None]; k=min(int(fo*SR),m); b[m-k:m]*=(np.linspace(1,0,k)**2)[:,None]; return b
nrm=lambda a,win=.25:a/(np.sqrt((a[:int(win*SR)]**2).mean())+1e-9)*.2
def mix(dur,L):                     # (sound, gain, start s, low cut, high cut, fade out, fade in)
    o=np.zeros((int(dur*SR),2))
    for a,g,at,lo,hi,fo,fi in L: s=nrm(band(shape(a,dur-at,fo,fi),lo,hi),max(.25,fi*1.5))*g; i=int(at*SR); o[i:i+len(s)]+=s[:len(o)-i]
    return o
def fat(o,h=.8,dr=1.8):             # overtones of the deep boom so small speakers carry it, then a soft clip
    lo=band(o,28,85); p=np.abs(lo).max()+1e-9; o=o+band(np.tanh(3.5*lo/p)*p,85,260)*h; o=band(o,27,None); p=np.abs(o).max(); return np.tanh(dr*o/p)/np.tanh(dr)
def save(n,o,peak=.94,lp=0):
    k=int(.0008*SR); o=o.copy(); m=int(.1*SR)
    if not lp: o[:k]*=np.linspace(0,1,k)[:,None]; o[-m:]*=(np.linspace(1,0,m)**2)[:,None]
    o=o/np.abs(o).max()*peak
    w=wave.open(f'{OUT}/flame_{n}.wav','wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((np.clip(o,-1,1)*32767).astype('<i2').tobytes()); w.close()
    s=o.mean(1); F=np.abs(np.fft.rfft(s))**2; fr=np.fft.rfftfreq(len(s),1/SR); T=F.sum(); e=np.sqrt(np.convolve(s**2,np.ones(441)/441,'same')); q=lambda d:(len(e)-np.argmax(e[::-1]>e.max()*10**(-d/20)))/SR
    print(f'{n:7s} {len(o)/SR:4.2f}s peak at {np.argmax(e)/SR*1000:4.0f}ms  -10dB {q(10):4.2f} -20dB {q(20):4.2f} | <60 60-120 120-400 400-2k >2k:',*[f'{F[(fr>=l)&(fr<h)].sum()/T*100:3.0f}' for l,h in((0,60),(60,120),(120,400),(400,2000),(2000,22000))])
S=src
def rise(a,p=2.,end=.02):          # swells to its end, then cuts dead: the moment light stops
    n=len(a); a=a*(np.linspace(.06,1,n)**p)[:,None]; k=int(end*SR); a[-k:]*=np.linspace(1,0,k)[:,None]; return a
def rev(a): return a[::-1].copy()

def swell(a,k=.12): n=len(a); m=int(k*SR); a=a.copy(); a[:m]*=np.linspace(0,1,m)[:,None]; return a

def loop(dur,L,xf=.6):              # (sound, gain, low cut, high cut): equal-power blend of the end into the start, so the seam cannot be heard
    n=int(dur*SR); k=int(xf*SR); o=np.zeros((n+k,2))
    for a,g,lo,hi in L:
        while len(a)<n+k: j=min(int(.25*SR),len(a)//3); w=np.linspace(0,1,j)[:,None]; a=np.concatenate([a[:-j],a[-j:]*np.sqrt(1-w)+a[:j]*np.sqrt(w),a[j:]])
        o+=nrm(band(a[:n+k],lo,hi),dur)*g
    w=np.linspace(0,1,k)[:,None]; o[:k]=o[:k]*np.sqrt(w)+o[n:]*np.sqrt(1-w); return o[:n]
sat=lambda o,d:np.tanh(o/np.sqrt((o**2).mean())/d)   # limits to d times the average level, so one stray crackle cannot hold the whole loop down
IG,BU,TO,FS,HF,GB,VG='ignition_03','Burst_evolving','torch','Firestorm','high_intensity','Gas_Burner','Idle_Blast'
save('loop',sat(loop(6.,[(S(GB,.86,9.),1.,70,None),(S(IG,1.,1.),.8,38,900),(S(HF,1.,51.),.38,1200,None),(S(VG,.9,56.),.42,300,9000),(S(FS,.95,.7)[:int(1.05*SR)],.4,90,5000)]),2.6),.9,1)
save('rev',sat(loop(3.6,[(S('Hemi',1.,117.),1.,45,None),(S('Hemi',1.12,24.),.6,60,1800),(S('exhaust_close',.8,6.2)[:int(1.1*SR)],.35,90,4000)],.7),2.6),.9,1)
save('start',fat(mix(1.3,[(S(TO,.85,.1),1.,0,60,None,.5,.004),(S(BU,1.05,5.12),.9,.02,35,2500,.8,.02),(S(FS,1.,.5),.7,.06,60,None,.6,.02),(S('corvette',1.,19.72),.75,0,60,6000,.6,.01)]),.6,1.8))
save('end',mix(1.7,[(S(FS,.95,1.65),.7,0,60,None,.9,.002),(S('corvette',1.,36.95),1.,.02,55,7000,1.1,.02),(S('Wastegate',1.,69.3),.55,.04,500,None,.6,.004),(S(BU,.9,6.3),.55,0,40,1500,1.2,.02)]),.88)
save('out',mix(.75,[(S('Latchlocker',.8,.42),.7,0,120,None,.3,.001),(S('latch_MKH',.9,.3),.9,.03,60,None,.35,.002),(S('Wastegate',1.2,69.35),.4,.08,900,None,.5,.004)]),.88)
save('load',mix(.6,[(S('latch_MKH',.85,.9),1.,0,60,None,.3,.001),(S('Latchlocker',.7,.42),.45,.05,150,None,.3,.001)]),.9)
save('close',mix(.95,[(S('latch_MKH',1.,1.5),1.,0,60,None,.4,.001),(S('Latchlocker',.95,.42),.6,.03,200,None,.3,.001),(S('corvette',1.05,26.3),.45,.12,60,6000,.6,.02)]),.92)
save('equip',mix(1.9,[(S('corvette',1.,55.7),1.,.12,55,7000,1.1,.03),(S('Latchlocker',.8,.42),.4,0,150,None,.3,.001),(S(TO,1.,.15),.35,.45,80,None,.5,.03)]),.85)
for n in ('loop','rev'):             # seam check: level and jump across the join against the inside of the loop
    a=load(f'{OUT}/flame_{n}.wav'); s=np.concatenate([a,a]).mean(1); N=len(a); e=[np.sqrt((s[i:i+2205]**2).mean()) for i in range(0,len(s)-2205,2205)]; print(n,'jump',round(abs(s[N]-s[N-1]),4),'typical',round(float(np.abs(np.diff(s)).mean()),4),'rms at seam',round(float(np.sqrt((s[N-1100:N+1100]**2).mean())),3),'range',round(min(e),3),round(max(e),3))
