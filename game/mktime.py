"""Times Up (tmu) sounds from Sonniss GDC 2017-2019 recordings: real chronometer close-up (Game Audio Factory), Future Weapons 2 energy gun, laser source and reload (SoundMorph), revolver shot + slide cock (Gamemaster Audio),
Sci-Fi gun (PMSFX), muted bell (Global Oddities), wind chime keys + reverse transition (MatiasMacSD), cassette motor rewind (Tone Manufacture), energy charge (Chris Logsdon), magazine foley (Coll Anderson).
usage: python mktime.py <raw_dir> <sfx/myth dir> <dir of wavio.py>"""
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
def save(n,o,peak=.94):
    k=int(.0008*SR); o=o.copy(); o[:k]*=np.linspace(0,1,k)[:,None]; m=int(.1*SR); o[-m:]*=(np.linspace(1,0,m)**2)[:,None]; o=o/np.abs(o).max()*peak
    w=wave.open(f'{OUT}/time_{n}.wav','wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((np.clip(o,-1,1)*32767).astype('<i2').tobytes()); w.close()
    s=o.mean(1); F=np.abs(np.fft.rfft(s))**2; fr=np.fft.rfftfreq(len(s),1/SR); T=F.sum(); e=np.sqrt(np.convolve(s**2,np.ones(441)/441,'same')); q=lambda d:(len(e)-np.argmax(e[::-1]>e.max()*10**(-d/20)))/SR
    print(f'{n:7s} {len(o)/SR:4.2f}s peak at {np.argmax(e)/SR*1000:4.0f}ms  -10dB {q(10):4.2f} -20dB {q(20):4.2f} | <60 60-120 120-400 400-2k >2k:',*[f'{F[(fr>=l)&(fr<h)].sum()/T*100:3.0f}' for l,h in((0,60),(60,120),(120,400),(400,2000),(2000,22000))])
S=src
def rise(a,p=2.,end=.02):          # swells to its end, then cuts dead: the moment light stops
    n=len(a); a=a*(np.linspace(.06,1,n)**p)[:,None]; k=int(end*SR); a[-k:]*=np.linspace(1,0,k)[:,None]; return a
def rev(a): return a[::-1].copy()
ck=rd('chronometer'); e=np.abs(band(ck,1500,None)).max(1); n_=int(.012*SR); E=np.array([e[i:i+n_].max() for i in range(0,len(e)-n_,n_)]); pk=[]
for i in np.argsort(-E):                                   # loudest separate ticks of the recording
    if all(abs(i-q)*.012>.12 for q in pk): pk.append(int(i))
    if len(pk)>=12: break
print('ticks at',sorted(round(i*.012,2) for i in pk))
def tick(k,rate=1.): i=sorted(pk)[k%len(pk)]*n_; w=e[i:i+n_]; s=(i+int(np.argmax(w>w.max()*.3)))/SR-.002; return shape(S('chronometer',rate,max(0,s)),.09,.05,.0005)*1.
save('crack',fat(mix(.62,[(S('Energy_Gun_shot',.92,'pk'),1.1,0,45,None,.35,.001),(S('revolver_pistol_shot',.92,'pk'),1.15,0,35,None,.4,.001),(S('GUN_SHOTGUN_2',1.15,'pk'),.5,.001,70,6500,.35,.001),(tick(2,.8),0.110,.0,700,None,.1,.001),(shape(S('COWBELL',1.9),.3,.28),.13,.004,1200,None,.45,.001)]),.6,1.9))
save('tail',mix(1.5,[(S('Glock_18_1m',.7,'pk'),.7,0,80,3200,1.2,.02),(S('WindChimeKeys',1.25,1.),.4,.02,900,None,1.2,.05),(S('Laser_Source',.6),.4,.0,150,5000,1.1,.02),(rev(shape(S('COWBELL',1.5),.6,.4)),.2,.1,700,None,.3,.05)]),.8)
save('tick',mix(.34,[(tick(4,1.),0.200,0,350,None,.08,.0005),(tick(5,1.18),0.160,.11,350,None,.1,.0005),(tick(6,1.3),0.110,.2,350,None,.1,.0005)]),.8)
save('out',mix(.7,[(S('Unloading_Magazine',1.),1.,0,90,None,.3,.001),(S('rewind_button',1.5,2.),.55,.05,200,None,.3,.03),(S('Bio_Gun_reload',1.1),.4,.02,120,None,.3,.001)]),.9)
save('in',mix(.7,[(S('ammunition_elements',1.),.9,0,70,None,.4,.001),(S('semi_auto_rifle_cock',1.05),.8,.02,90,None,.35,.001),(tick(1,.8),0.100,.09,300,None,.1,.001),(S('EnergyGun_Charge1',1.3,.1),.35,.1,None,None,.4,.03)]),.92)
save('rack',mix(.8,[(S('semi_auto_rifle_cock',.95),1.,0,80,None,.4,.001),(tick(0,.9),0.120,.12,300,None,.1,.001),(tick(3,1.),0.120,.2,300,None,.1,.001),(tick(7,1.15),0.120,.27,300,None,.1,.001),(shape(S('COWBELL',2.2),.3,.28),.12,.32,1300,None,.4,.001)]),.9)
save('rewind',mix(1.1,[(rise(shape(S('Reverse_Transition',1.2),.95,.01),1.6),.8,0,None,None,.01,.02),(S('rewind_button',1.7,3.),.5,0,250,None,.4,.05),(rev(shape(S('WindChimeKeys',1.4,2.),.95,.5)),.35,0,800,None,.1,.05)]),.8)
save('equip',mix(1.,[(S('Bio_Gun_reload',1.),.7,0,90,None,.4,.001),(tick(8,1.),0.140,.18,300,None,.1,.001),(tick(9,1.),0.140,.34,300,None,.1,.001),(tick(10,1.),0.140,.5,300,None,.1,.001),(S('EnergyGun_Charge1',1.1,.1),.45,.1,None,None,.5,.05)]),.8)
