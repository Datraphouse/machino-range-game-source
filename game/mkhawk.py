"""Nighthawk (nhk) sounds from Sonniss GDC recordings: Barrett M98B .338 Lapua and S&W M29 .44 Magnum shots and cylinder foley (Pole Position), sniper shot and bullet fly-by (Gamemaster Audio),
eagle duet and saker falcon (Soundmind), F-16 pass (Airborne Sound), camera servo UI (Eiravaein Works), loose rounds (Coll Anderson).
usage: python mkhawk.py <raw_dir> <sfx/myth dir> <dir of wavio.py>"""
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
    w=wave.open(f'{OUT}/hawk_{n}.wav','wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((np.clip(o,-1,1)*32767).astype('<i2').tobytes()); w.close()
    s=o.mean(1); F=np.abs(np.fft.rfft(s))**2; fr=np.fft.rfftfreq(len(s),1/SR); T=F.sum(); e=np.sqrt(np.convolve(s**2,np.ones(441)/441,'same')); q=lambda d:(len(e)-np.argmax(e[::-1]>e.max()*10**(-d/20)))/SR
    print(f'{n:7s} {len(o)/SR:4.2f}s peak at {np.argmax(e)/SR*1000:4.0f}ms  -10dB {q(10):4.2f} -20dB {q(20):4.2f} | <60 60-120 120-400 400-2k >2k:',*[f'{F[(fr>=l)&(fr<h)].sum()/T*100:3.0f}' for l,h in((0,60),(60,120),(120,400),(400,2000),(2000,22000))])
S=src
def rise(a,p=2.,end=.02):          # swells to its end, then cuts dead: the moment light stops
    n=len(a); a=a*(np.linspace(.06,1,n)**p)[:,None]; k=int(end*SR); a[-k:]*=np.linspace(1,0,k)[:,None]; return a
def rev(a): return a[::-1].copy()

def swell(a,k=.12): n=len(a); m=int(k*SR); a=a.copy(); a[:m]*=np.linspace(0,1,m)[:,None]; return a
CY='cylinder_open'
save('crack',fat(mix(.8,[(S('Lapua_2m',.94,6.99),1.15,0,32,None,.5,.001),(S('M29_44_Magnum_1_5m',.9,3.99),.8,0,34,None,.5,.001),(S('sniper_shot',1.05),.55,0,900,None,.35,.001)]),.7,2.))
save('tail',mix(1.9,[(S('Lapua_2m',.88,11.02),.8,0,45,3200,1.5,.03),(S('F_16',1.,2.1),.32,.05,90,2600,1.4,.12)]),.85)
save('cry',mix(1.2,[(swell(S('Duet_Bald',.78,1.36)),1.,.0,500,9000,.7,.05),(swell(S('Tosia',.9,.58)),.35,.05,900,8000,.7,.05)]),.8)
save('open',mix(.65,[(S(CY,1.,2.53),1.,0,90,None,.35,.001),(S('auto_rifle_cock',.6),.45,.0,60,900,.3,.001),(S('camera_mech',.95),.22,.05,300,None,.35,.002)]),.9)
save('dump',mix(.8,[(S('Unloading_Magazine',1.05,2.08),1.,0,150,None,.4,.002),(S('auto_rifle_cock',.6),.25,.0,60,700,.3,.001),(S('Unloading_Magazine',.95,4.13),.6,.12,150,None,.4,.002)]),.85)
save('load',mix(.55,[(S('Unloading_Magazine',.9,.73),.8,0,110,None,.3,.001),(S('auto_rifle_cock',.55),.4,.05,60,800,.3,.001),(S(CY,1.1,7.83),.6,.06,120,None,.3,.001)]),.88)
save('close',mix(.7,[(S(CY,.94,5.23),1.1,0,70,None,.35,.001),(S('auto_rifle_cock',.55),.6,.02,55,900,.35,.001),(S('auto_rifle_cock',.88),.6,.03,80,None,.35,.001)]),.93)
save('equip',mix(1.1,[(S('flyby',.8),.45,0,300,None,.4,.01),(S('auto_rifle_cock',.6),.35,.14,60,900,.4,.001),(S('Steyr',1.,4.43),.8,.14,120,None,.5,.002),(swell(S('Duet_Bald',1.1,1.36)),.2,.2,900,7000,.6,.08)]),.85)
