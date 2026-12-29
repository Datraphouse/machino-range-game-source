"""Battle royale sounds, every one layered from Sonniss GDC library recordings (getbr.py lists the sources). usage: python mkbr.py <raw dir> <wav out dir>"""
import sys,os,wave; from wavio import *
RAW,OUT=sys.argv[1:3]; C={}; import glob
def S(k,rate=1.,start=None):
    if k not in C: g=glob.glob(RAW+'/*'+k+'*'); assert g,k; C[k]=load(g[0])
    a=C[k]; e=np.sqrt(np.convolve((a**2).mean(1),np.ones(220)/220,'same'))
    if start is None: start=max(0,int(np.argmax(e>e.max()*.25))/SR-.004)
    a=a[int(start*SR):]
    if rate!=1: n=int(len(a)/rate); t=np.arange(n)*rate; a=np.stack([np.interp(t,np.arange(len(a)),a[:,c]) for c in(0,1)],1)
    return a
def bnd(a,lo,hi):
    n=len(a); F=np.fft.rfft(a,axis=0); f=np.fft.rfftfreq(n,1/SR); g=np.ones(len(f))
    if lo: g*=1/(1+(lo/np.maximum(f,1e-3))**6)**.5
    if hi: g*=1/(1+(f/hi)**6)**.5
    return np.fft.irfft(F*g[:,None],n,axis=0)
def mix(dur,L):                          # sound, peak level, start, length, low cut, high cut, fade in, fade out
    o=np.zeros((int(dur*SR),2))
    for a,g,at,ln,lo,hi,fi,fo in L:
        n=int(min(ln,dur-at)*SR); b=np.zeros((n,2)); m=min(n,len(a)); b[:m]=a[:m]; k=max(1,min(m,int(fi*SR))); b[:k]*=np.linspace(0,1,k)[:,None]; k=max(1,min(int(fo*SR),m)); b[m-k:m]*=(np.linspace(1,0,k)**2)[:,None]
        b=bnd(b,lo,hi); b*=g/(np.abs(b).max()+1e-9); i=int(at*SR); o[i:i+n]+=b[:len(o)-i]
    return o
def fat(o,h=.7,d=1.7): lo=bnd(o,28,85); p=np.abs(lo).max()+1e-9; o=o+bnd(np.tanh(3.5*lo/p)*p,85,260)*h; o=bnd(o,27,None); p=np.abs(o).max(); return np.tanh(d*o/p)
def loop(a,x=1.2): n=int(x*SR); w=np.linspace(0,1,n)[:,None]; b=a[:-n].copy(); b[:n]=a[:n]*np.sqrt(w)+a[-n:]*np.sqrt(1-w); return b
def save(n,o,pk=.9,lp=False):
    if not lp: m=min(len(o)//4,int(.05*SR)); o[-m:]*=(np.linspace(1,0,m)**2)[:,None]; o[:20]*=np.linspace(0,1,20)[:,None]
    o=o/np.abs(o).max()*pk; w=wave.open(f'{OUT}/{n}.wav','wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((np.clip(o,-1,1)*32767).astype('<i2').tobytes()); w.close()
    s=o.mean(1); F=np.abs(np.fft.rfft(s))**2; f=np.fft.rfftfreq(len(s),1/SR); T=F.sum(); print(f'{n:8s}{len(o)/SR:5.2f}s rms {np.sqrt((s**2).mean()):.3f} peak@{np.argmax(np.abs(s))/SR:.2f}s  <120 {F[f<120].sum()/T*100:3.0f}  120-1k {F[(f>=120)&(f<1000)].sum()/T*100:3.0f}  1k-5k {F[(f>=1000)&(f<5000)].sum()/T*100:3.0f}  >5k {F[f>=5000].sum()/T*100:3.0f}')
G='Whoosh_Organic'; GEAR='foley_soldier'; CLK='foley_object_grab'; ZAP='blaster_laser'; ARC='High_Voltage'; SV='Robot_Servo_006'; MEC='Mechanical_Parts'; HS='Air_Compressor'
save('swing',mix(.5,[(S(G,1.05,0),1,0,.45,120,None,.01,.15),(S(GEAR),.35,.02,.3,300,7000,.01,.1)]),.7)
save('punch',fat(mix(.5,[(S('punch_heavy'),1,0,.45,None,None,.001,.2),(S('punch_general'),.7,0,.4,None,None,.001,.2),(S('Deep_Punch',.8),.7,.003,.25,None,900,.001,.1),(S('Metal_Tool_Drawer',1.3),.28,.004,.3,500,8000,.001,.2)])))
save('kick',fat(mix(.65,[(S('punch_heavy',.78),1,0,.6,None,None,.001,.3),(S('Body_Slam',.85),.9,.004,.5,None,None,.001,.2),(S('metal_plate',1.2),.3,.005,.5,200,6000,.001,.35)]),.9,2.))
save('thud',fat(mix(.6,[(S('bodyfall_Concrete'),1,0,.5,None,None,.001,.2),(S('Body_Slam'),.5,0,.4,None,600,.001,.2)])),.7)
save('body',fat(mix(1.0,[(S('bodyfall_Dirt'),1,0,.9,None,None,.002,.3),(S('bodyfall_Metal'),.45,.05,.9,180,7000,.002,.5),(S(GEAR),.35,.12,.8,300,None,.01,.3)])),.85)
save('crash',fat(mix(4.2,[(S('large_tank'),1,0,3.5,None,None,.001,2),(S('bulkhead_hit'),.9,.006,3,None,None,.001,1.8),(S('Eradicated_Tree',.8,5.6),.8,.02,3.6,None,None,.01,2),(S('Smash_Move'),.55,.10,3,200,None,.002,1.5),(S('dry_rusty'),.5,.35,3.5,150,None,.01,2),(S('punch_heavy',.45),.9,0,1,None,160,.001,.6)]),1.,2.2),.95)
save('door',fat(mix(2.0,[(S('blaster_laser',.6),.55,0,.6,None,None,.001,.4),(S('metal_plate',.8),1,.01,1.6,None,None,.001,1.),(S('Lock_Down'),.6,.02,1.6,None,None,.002,1),(S(HS),.55,.05,1.5,500,None,.02,1.1)])),.92)
save('retro',fat(mix(3.0,[(S('LANDING' if 0 else 'landing_01'),1,0,3,None,None,.08,1),(S('spacecraft_engine_2',.8,20),.7,0,3,None,1800,.1,1),(S(HS),.35,0,1,700,None,.01,.6)])),.9)
save('release',fat(mix(1.7,[(S('Lock_Down',1.15),1,0,1.5,None,None,.001,.9),(S('hatchway'),.6,.05,1.6,None,None,.02,.9),(S('Latchlocker',.8),.4,0,.4,None,None,.001,.2),(S(HS),.4,.12,1.3,600,None,.02,.9)])),.9)
save('ship',loop(mix(11.2,[(S('spacecraft_engine_2',.9,22),1,0,11.2,None,2600,.001,.001),(S('Sub_Amb',1,2),.5,0,11.2,None,600,.001,.001),(S('AbstractSpaceship',1,8),.25,0,11.2,150,5000,.001,.001)])),.75,True)
w=S('Wind_Int',1,5.4)[:int(3.2*SR)]; save('wind',loop(mix(5.6,[(np.concatenate([w,w[::-1]]),1,0,5.6,None,None,.001,.001),(S(HS,.5,1.2),.35,0,5.6,200,3000,.6,.6)])),.75,True)
save('pin',mix(.45,[(S('Latchlocker',1.35),1,0,.3,500,None,.001,.12),(S('Cabin_front',1.5),.7,.17,.25,700,None,.001,.1),(S(CLK),.4,0,.3,300,None,.001,.1)]),.75)
save('throw',mix(.6,[(S(G,.85,0),1,.03,.5,90,None,.01,.15),(S(GEAR,.9),.45,0,.4,250,8000,.005,.15),(S('Cabin_front',1.8),.5,.14,.2,1500,None,.001,.08)]),.8)
save('cell',mix(2.0,[(S(GEAR),.35,0,.4,250,None,.01,.2),(S(SV,1.2),.25,.4,.4,400,None,.01,.2),(S('Latchlocker',.95),.8,.87,.35,250,None,.001,.15),(S('metal_plate',1.6),.4,.88,.5,200,None,.001,.35),(S('EnergyGun',1.6),.6,.93,.85,None,None,.05,.12),(S('Shield_03',1.15),.45,.93,.9,None,7000,.05,.15),(S('power_up_flash'),.8,1.72,.28,None,None,.002,.15)]),.8)
save('med',mix(2.6,[(S(GEAR),.4,0,.5,250,None,.01,.2),(S(CLK),.6,.32,.3,300,None,.001,.1),(S('Cabin_front',1.4),.6,.70,.25,500,None,.001,.1),(S('Deep_Punch',1.2),.35,.96,.2,None,1500,.001,.1),(S('06_Hiss'),.8,.98,.5,700,None,.005,.2),(S(HS,1.2),.45,1.05,1.2,900,None,.05,.5),(S(SV,.9),.35,1.05,1.2,400,None,.05,.3),(S('PowerUp01',.8),.35,2.12,.45,None,6000,.01,.25)]),.75)
save('kit',mix(6.0,[(S(GEAR),.4,0,.5,250,None,.01,.2),(S('Latchlocker'),.7,.42,.4,300,None,.001,.2),(S('Craftsman',.9),.55,.75,.9,200,None,.02,.2),(S(MEC),.7,1.2,2.6,150,None,.05,.4),(S('Arm_Rotation'),.6,1.6,3,None,None,.05,.6),(S(ARC,1.1,1),.28,1.0,4.2,900,None,.3,.8),(S('Craftsman',1.15),.5,3.5,.9,200,None,.02,.2),(S(MEC,1.1),.6,3.9,1.5,150,None,.05,.4),(S('EnergyGun',1.1),.3,2.4,3.0,None,5000,.5,.5),(S('PowerUp01',.7),.55,5.35,.6,None,None,.01,.3)]),.72)
save('downed',fat(mix(2.4,[(S('punch_heavy',.6),1,0,.9,None,500,.001,.5),(S('System_3'),.55,.05,2.2,None,None,.01,.8),(S('Shut_Down_01',.8,1.5),.35,.1,2.3,None,2500,.05,1.2),(S('bodyfall_Dirt'),.6,.22,1,None,None,.002,.4)])),.85)
hb=S('Heart_Beat',1,0); save('beat',fat(mix(1.05,[(hb,1,0,1.0,None,400,.01,.15)])),.8)
save('revive',mix(5.0,[(S(GEAR),.4,0,.6,250,None,.01,.2),(S('Cabin_front',1.3),.6,1.2,.3,400,None,.001,.1),(S('06_Hiss'),.6,1.82,.5,700,None,.005,.2),(S(SV,.8),.35,1.9,1.5,300,None,.05,.3),(S(ARC,1,2),.35,1.9,2.7,700,None,.4,.5),(S('EnergyGun',.95),.5,2.0,2.9,None,6000,.8,.3),(S(ZAP),.5,4.5,.45,None,None,.001,.25)]),.72)
save('revived',fat(mix(1.6,[(S(ZAP,.9),.7,0,.8,None,None,.001,.4),(S('PowerUp01',.75),.6,.05,.8,None,None,.01,.4),(S('LvlUps',1),.5,.12,1.4,None,8000,.02,.9)])),.8)
save('box',fat(mix(1.5,[(S('Latchlocker'),.8,0,.4,300,None,.001,.2),(S('Briefcase',1,14.0),.7,.05,.6,200,None,.001,.2),(S('Creepy_Door',1.1),.55,.12,.9,150,7000,.01,.5),(S('hatchway',1.3),.35,.08,1,None,None,.03,.5),(S('metal_plate',.9),.6,.50,.9,None,None,.001,.6)])),.82)
save('ring',fat(mix(3.0,[(S('alarm_002',.9,.6),1,0,2.8,None,5000,.05,1.2),(S('Sub_Amb',.8,3),.6,0,3,None,300,.1,1.5)])),.7)
save('win',fat(mix(4.5,[(S('LvlUps'),1,0,4.4,None,None,.002,2),(S('Success_2a',.75),.7,.10,3,None,None,.002,1.5),(S('bulkhead_hit',.7),.5,0,4,None,900,.001,2.5)])),.82)
save('pickup',mix(.45,[(S('AssaultRifle_PickUp'),1,0,.42,120,None,.001,.15),(S(CLK),.6,.02,.35,250,None,.001,.12)]),.75)
save('zip',mix(.6,[(S('MAFX002',1,2.6),1,0,.55,250,None,.02,.15)]),.6)
