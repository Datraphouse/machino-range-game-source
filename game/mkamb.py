"""Ambient beds and pads for the map: seamless stereo loops from Sonniss GDC recordings (qa_keep/kits/getamb.py lists them). python mkamb.py <raw> <out> [names]"""
import sys; A=sys.argv[:]; import glob,wave,os; from wavio import *
RAW,OUT=A[1:3]; ONLY=A[3:]
def S(k,st,ln):
    g=glob.glob(RAW+'/*'+k+'*'); assert g,k; return load(g[0],st,ln)
def bnd(a,lo,hi):
    n=len(a); F=np.fft.rfft(a,axis=0); f=np.fft.rfftfreq(n,1/SR); g=np.ones(len(f)); g*=1/(1+((lo or 25)/np.maximum(f,1e-3))**6)**.5
    if hi: g*=1/(1+(f/hi)**4)**.5
    return np.fft.irfft(F*g[:,None],n,axis=0)
def rms(a): return np.sqrt((a**2).mean())+1e-9
def lev(a,k=.6):                       # even out slow level swings so a loop never jumps or drops away
    n=int(1.5*SR); p=(a**2).mean(1); c=np.concatenate([[0],np.cumsum(p)]); i=np.arange(len(p)); lo=np.maximum(i-n//2,0); hi=np.minimum(i+n//2,len(p)); m=np.sqrt((c[hi]-c[lo])/(hi-lo)+1e-10); return a*(np.clip(m.mean()/m,.35,2.5)**k)[:,None]
def lp(a,ln,x):                        # wrap the tail over the head, equal power
    n=int(x*SR); N=int(ln*SR); a=a[:N+n]; w=np.linspace(0,1,n)[:,None]; b=a[:len(a)-n].copy(); b[:n]=a[:n]*np.sqrt(w)+a[-n:]*np.sqrt(1-w); return b
def bed(name,L,ln=40,x=4,r=.07,tame=0):
    if ONLY and name not in ONLY: return
    o=None
    for k,st,g,lo,hi in L:
        a=S(k,st,ln+x); m=min(ln,len(a)/SR-x); b=lp(lev(bnd(a,lo,hi)),m,x); N=int(ln*SR); b=np.tile(b,(int(np.ceil(N/len(b))),1))[:N] if len(b)<N*.98 else b[:N]; b=b/rms(b)*g; o=b if o is None else o[:min(len(o),len(b))]+b[:min(len(o),len(b))]
    if tame: n=int(.03*SR); c=np.concatenate([[0],np.cumsum((o**2).mean(1))]); i=np.arange(len(o)); e=np.sqrt((c[np.minimum(i+n,len(o))]-c[np.maximum(i-n,0)])/(2*n)); t=rms(o)*tame; o=o*np.minimum(1,(t/np.maximum(e,1e-9))**.8)[:,None]      # close birds and gulls sink into the background
    o=o/rms(o)*r; pk=np.abs(o).max(); o=np.tanh(o/.6)*.6 if pk>.55 else o
    w=wave.open(f'{OUT}/{name}.wav','wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((np.clip(o,-1,1)*32767).astype('<i2').tobytes()); w.close()
    s=o.mean(1); F=np.abs(np.fft.rfft(s))**2; f=np.fft.rfftfreq(len(s),1/SR); T=F.sum(); sm=int(SR*.5); e=np.array([rms(o[i:i+sm]) for i in range(0,len(o)-sm,sm)]); sl=np.abs(np.diff(o[:,0])).max(); print(f'{name:9s}{len(o)/SR:5.1f}s rms {rms(o):.3f} peak {np.abs(o).max():.2f} level swing {20*np.log10(e.max()/e.min()):4.1f} dB  low {F[f<150].sum()/T*100:3.0f}% mid {F[(f>=150)&(f<2000)].sum()/T*100:3.0f}% high {F[f>=2000].sum()/T*100:3.0f}%  seam {abs(o[0,0]-o[-1,0]):.4f} (largest step {sl:.4f})',flush=True)
bed('field',[('Amb_Field_Birds',3,1,90,None),('Grass_Tall',5,.55,120,6000)],tame=1.3)
bed('forest',[('Amb_Forest_Birds',3,1,90,None),('Forest_Scrub',30,.7,120,None)],tame=1.3)
bed('coast',[('Distant_Ocean',0,1,40,9000),('Grass_Tall',20,.2,200,4000)])
bed('harbor',[('Port_ambience',4,1,50,9000),('Harbor_Seagulls',6,.35,300,9000),('Distant_Ocean',10,.6,50,5000)],tame=1.3)
bed('snow',[('harsh_mountain',0,1,60,None),('07_Blizzard',10,.6,80,7000)])
bed('desert',[('wind_desert',0,1,60,None),('Desert_canyon',5,.8,90,None)])
bed('city',[('PS_04_City',12,1,45,3500),('Alley_Urban',3,.6,120,6000)])
bed('plant',[('Ambient_Drones_02',5,.8,40,4000),('Hvac_Vent',2,1,40,3000),('Alley_Urban',12,.35,200,7000)])
bed('room',[('Roomtone_Hvac',1,1,40,2500)],24,3)
bed('pad_calm',[('Rising_Skys',4,1,50,6000),('Flute_Soundscape',1,.45,150,5000)],44,6)
bed('pad_cold',[('Rising_Bells',4,1,60,6000),('Space_Rain',4,.5,80,6000)],44,6)
bed('pad_steel',[('Meditative_Metallic',2,1,45,5000),('Drone_03',1,.7,45,4000)],44,6)
bed('pad_danger',[('Dark_Eerie',2,1,35,4000),('Mystery_06',10,.7,40,4000)],44,6)
bed('pad_menu',[('Mystery_06',2,.7,40,6000),('Resonant_Bed',0,1,45,6000),('Rising_Skys',12,.6,60,5000)],44,6)
