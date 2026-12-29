"""King Cannon (kgc) sounds from Sonniss GDC recordings: .50 calibre pistol (Coll Anderson), M101 105 mm howitzer (Airborne Sound), MK44 automatic cannon report (Fascinated Sound), monster, creature and dragon roars (SoundBits, RDGSFX, Varazuvi),
G36C magazine foley (Pole Position), magazine unloading (Coll Anderson), coins (Effectsworks), sword unsheathe (Rock The Speakerbox), slide cock (Gamemaster Audio).
usage: python mkking.py <raw_dir> <sfx/myth dir> <dir of wavio.py>"""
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
    w=wave.open(f'{OUT}/king_{n}.wav','wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((np.clip(o,-1,1)*32767).astype('<i2').tobytes()); w.close()
    s=o.mean(1); F=np.abs(np.fft.rfft(s))**2; fr=np.fft.rfftfreq(len(s),1/SR); T=F.sum(); e=np.sqrt(np.convolve(s**2,np.ones(441)/441,'same')); q=lambda d:(len(e)-np.argmax(e[::-1]>e.max()*10**(-d/20)))/SR
    print(f'{n:7s} {len(o)/SR:4.2f}s peak at {np.argmax(e)/SR*1000:4.0f}ms  -10dB {q(10):4.2f} -20dB {q(20):4.2f} | <60 60-120 120-400 400-2k >2k:',*[f'{F[(fr>=l)&(fr<h)].sum()/T*100:3.0f}' for l,h in((0,60),(60,120),(120,400),(400,2000),(2000,22000))])
S=src
def rise(a,p=2.,end=.02):          # swells to its end, then cuts dead: the moment light stops
    n=len(a); a=a*(np.linspace(.06,1,n)**p)[:,None]; k=int(end*SR); a[-k:]*=np.linspace(1,0,k)[:,None]; return a
def rev(a): return a[::-1].copy()

def swell(a,k=.12): n=len(a); m=int(k*SR); a=a.copy(); a[:m]*=np.linspace(0,1,m)[:,None]; return a
save('crack',fat(mix(.8,[(S('50_Cal',.9,'pk'),1.2,0,32,None,.5,.001),(S('Sweetener',1.12,'pk'),.75,0,30,9000,.5,.001),(S('MK44',1.1,'pk'),.7,.001,40,None,.45,.001)]),.75,2.1))
save('tail',mix(1.7,[(S('Soft_Attack',.9,'pk'),.8,0,40,2600,1.3,.03),(S('MK44',.85,'pk'),.4,.02,120,4000,1.2,.05)]),.85)
save('roar',fat(mix(1.35,[(swell(S('Growl_009',1.0)),1.,0,70,None,.7,.05),(swell(S('Dragon_Roaring',.95)),.55,.02,90,6000,.7,.06),(swell(S('Creature_Roar_13',.9)),.5,0,60,5000,.7,.05)]),.35,1.5),.85)
save('growl',mix(.9,[(swell(S('Growl_164',.85)),1.,0,60,4500,.5,.06)]),.8)
save('out',mix(.7,[(S('Unloading_Magazine',.95),1.,0,80,None,.35,.001),(S('Leather_Drop',1.15),.35,.12,300,None,.35,.005)]),.9)
save('in',mix(.7,[(S('mag_in_out',.92,'pk'),1.,0,60,None,.4,.001),(S('auto_rifle_cock',.8),.6,.0,70,None,.3,.001),(S('Coin_Wood',1.1),.10,.08,900,None,.4,.003)]),.93)
save('rack',mix(.8,[(S('auto_rifle_cock',.82),1.1,0,60,None,.45,.001),(shape(S('SWORD',1.25,'pk'),.4,.35),.28,.05,900,None,.4,.01),(S('mag_in_out',.8,'pk'),.4,.13,60,3000,.3,.001)]),.92)
save('equip',mix(1.1,[(S('SWORD',1.),.75,0,250,None,.6,.005),(S('Leather_Drop',1.),.3,.1,250,None,.5,.01),(S('auto_rifle_cock',.9),.45,.28,80,None,.4,.001)]),.85)
