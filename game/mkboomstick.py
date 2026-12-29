"""Shared shotgun blasts and bullet impacts from Sonniss GDC recordings: SPAS-12, Saiga-12 and Remington 870 12-gauge (Pole Position, Audiobeast), TS Sound 12 Gauge, Steampunk shotgun,
Gamemaster bullet impacts, Olivier Girardot bullet impacts, Matt Script wood debris, Mechanical Wave rock and scrap, SoundMorph Rupture.
usage: python mkboomstick.py <raw_dir> <sfx/cat dir> <dir of wavio.py>"""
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
    w=wave.open(f'{OUT}/{n}.wav','wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((np.clip(o,-1,1)*32767).astype('<i2').tobytes()); w.close()
    s=o.mean(1); F=np.abs(np.fft.rfft(s))**2; fr=np.fft.rfftfreq(len(s),1/SR); T=F.sum(); e=np.sqrt(np.convolve(s**2,np.ones(441)/441,'same')); q=lambda d:(len(e)-np.argmax(e[::-1]>e.max()*10**(-d/20)))/SR
    print(f'{n:7s} {len(o)/SR:4.2f}s peak at {np.argmax(e)/SR*1000:4.0f}ms  -10dB {q(10):4.2f} -20dB {q(20):4.2f} | <60 60-120 120-400 400-2k >2k:',*[f'{F[(fr>=l)&(fr<h)].sum()/T*100:3.0f}' for l,h in((0,60),(60,120),(120,400),(400,2000),(2000,22000))])
S=src
def rise(a,p=2.,end=.02):          # swells to its end, then cuts dead: the moment light stops
    n=len(a); a=a*(np.linspace(.06,1,n)**p)[:,None]; k=int(end*SR); a[-k:]*=np.linspace(1,0,k)[:,None]; return a
def rev(a): return a[::-1].copy()

def swell(a,k=.12): n=len(a); m=int(k*SR); a=a.copy(); a[:m]*=np.linspace(0,1,m)[:,None]; return a


SP,SA,RE,TS,TE,SK,SF='1m_right_MKH8040_1_clean_Double','1m_left_off_axis','870_12g','Fire_Slug','Fire_Round_Eject','Steampunk','55m_in_front'
def blast(n,crack,body,room,low,tail,sub):
    o=mix(1.7,[crack+(0,60,None,.35,.0005),body+(0,45,None,.6,.001),room+(.004,40,5200,1.3,.002),low+(0,26,170,.6,.001),tail+(.05,45,3800,1.4,.05)])
    t=np.arange(len(o))/SR; f=34+(sub-34)*np.exp(-t/.07); k=np.sin(2*np.pi*np.cumsum(f)/SR)*np.exp(-t/.17)*np.minimum(1,t/.003); o=o+(k*np.abs(o).max()*.75)[:,None]      # falling chest thump under the blast
    save(n,fat(o,.9,3.),.97)
T=lambda k,r,s,g:(S(k,r,s),g)
blast('sg_a',T(SA,.94,8.0,.7),T(TS,.82,.045,1.),T(RE,.8,22.255,.75),T(SP,.72,.075,.9),T(SF,.85,8.0,.5),120)
blast('sg_b',T(SA,.88,12.0,.75),T(SK,.86,.085,1.),T(RE,.74,34.405,.8),T(SP,.66,.485,.9),T(SF,.8,12.0,.5),108)
blast('sg_c',T(SA,1.,28.0,.75),T(TE,.8,0.,1.),T(RE,.86,43.135,.75),T(SP,.78,.075,.9),T(SF,.92,4.0,.5),132)
WD,B22,MU,CB,RK,RU,MH,UC,TH,IC='impact_wood','Bullet_Impact_22','Multiple_1','concrete_brick','Hit_Rock','Rupture','metal_heavy','UC_06','body_thump','impact_ice'
save('hit_w0',mix(.5,[(S(WD,1.,.04),1.,0,90,None,.3,.001),(S(TH,1.1,.045),.8,0,60,2500,.15,.001)]),.92)
save('hit_w1',mix(.5,[(S(B22,1.1,.025),1.,0,80,None,.3,.001),(S(WD,1.3,.04),.6,.004,200,None,.3,.001)]),.92)
save('hit_w2',mix(.5,[(S(WD,.85,.04),1.,0,80,None,.3,.001),(S(CB,.8,.035),.5,0,400,None,.1,.001)]),.92)
save('hit_c0',mix(.6,[(S(CB,.95,.035),1.,0,120,None,.15,.0005),(S(RK,1.2,.12),.6,.01,200,None,.4,.002),(S(TH,.9,.045),.5,0,50,900,.15,.001)]),.92)
save('hit_c1',mix(.6,[(S(MU,1.,.37),1.,0,70,None,.4,.001),(S(CB,1.1,.035),.6,0,400,None,.1,.0005)]),.92)
save('hit_c2',mix(.7,[(S(MU,.95,3.77),1.,0,70,None,.45,.001),(S(RU,1.5,0.),.3,0,150,7000,.4,.001)]),.92)
save('hit_m0',mix(.6,[(S(MH,1.,.025),1.,0,90,None,.35,.0005),(S(UC,1.2,.015),.45,.005,400,None,.4,.001)]),.92)
save('hit_m1',mix(.6,[(S(UC,.95,.015),1.,0,120,None,.4,.001),(S(MH,1.25,.025),.7,0,300,None,.3,.0005)]),.92)
save('hit_m2',mix(.6,[(S(MH,.85,.025),1.,0,80,None,.4,.0005),(S(MU,1.1,6.41),.4,0,300,None,.3,.001)]),.92)
save('hit_ok',mix(.28,[(S(TH,1.25,.045),1.,0,90,6000,.15,.0005),(S(IC,1.5,.055),.45,0,1800,None,.12,.0005)]),.9)
save('hit_crit',mix(.4,[(S(TH,1.1,.045),.8,0,80,6000,.15,.0005),(S(MH,1.9,.025),.9,0,1500,None,.25,.0005)]),.9)
