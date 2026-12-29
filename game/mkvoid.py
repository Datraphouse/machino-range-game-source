"""Portable Black Launcher (pbl) sounds from Sonniss GDC 2017-2019 recordings: Subspace Distortion (Bluezone), dark portal wind + sci-fi reload (Gamemaster Audio), drain / hose suction (The Sound Pack Tree),
Warped + Cinenergy + Portals (PMSFX), Artificial Life reverses (Sergey Eybog), Plasma bomb + Super Blaster + reverse piano (MatiasMacSD), Explosion Warped (c2caudio), Vacuum whoosh (L.A. Sounds), cracked window (Chris Skyes).
usage: python mkvoid.py <raw_dir> <sfx/myth dir> <dir of wavio.py>"""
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
    w=wave.open(f'{OUT}/void_{n}.wav','wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((np.clip(o,-1,1)*32767).astype('<i2').tobytes()); w.close()
    s=o.mean(1); F=np.abs(np.fft.rfft(s))**2; fr=np.fft.rfftfreq(len(s),1/SR); T=F.sum(); e=np.sqrt(np.convolve(s**2,np.ones(441)/441,'same')); q=lambda d:(len(e)-np.argmax(e[::-1]>e.max()*10**(-d/20)))/SR
    print(f'{n:7s} {len(o)/SR:4.2f}s peak at {np.argmax(e)/SR*1000:4.0f}ms  -10dB {q(10):4.2f} -20dB {q(20):4.2f} | <60 60-120 120-400 400-2k >2k:',*[f'{F[(fr>=l)&(fr<h)].sum()/T*100:3.0f}' for l,h in((0,60),(60,120),(120,400),(400,2000),(2000,22000))])
S=src
def rise(a,p=2.,end=.02):          # swells to its end, then cuts dead: the moment light stops
    n=len(a); a=a*(np.linspace(.06,1,n)**p)[:,None]; k=int(end*SR); a[-k:]*=np.linspace(1,0,k)[:,None]; return a
def rev(a): return a[::-1].copy()
V=S('Drain_Suction_03',.62,0.); PULL=1.15
save('shot',fat(mix(1.5,[(S('PM_CNE_99',.9,'pk'),1.1,0,None,300,.8,.001),(S('Sci_Fi_Plasma_04',.8,'pk'),1.,0,50,None,.7,.001),(S('sound_effect_014',.7,'pk'),.8,.002,60,None,.7,.001),(S('Vacuum_Movement',.8),.5,.03,120,None,.5,.02),(S('Window_Small_Crack',.6,'pk'),.22,0,1200,None,.3,.001)]),.8,2.))
save('roar',mix(1.1,[(S('Vacuum_Movement',.6),.9,0,None,None,.4,.03),(S('Warp02',.7,.3),.7,.0,None,None,.6,.05),(S('dark_portal_wind',.7,1.2),.6,0,None,None,.6,.1)]),.8)
save('tail',mix(2.8,[(S('Explosion_Warped',.8,.5),1.,0,60,None,2.,.05),(S('PM_CNE_87',.8,3.),.5,0,60,None,2.,.1),(S('Articulations_Reverses',.9,3.4),.4,0,200,None,2.,.2)]),.8)
save('fly',mix(2.4,[(S('dark_portal_wind',.55,1.),1.,0,60,None,.5,.15),(S('energy_drone_020',.9,4.),.8,0,None,400,.5,.2),(V[int(.2*SR):],.45,0,90,None,.6,.2),(S('handheld_generators',.5,1.),.14,0,900,None,.6,.2)]),.85)
o=mix(PULL,[(rise(shape(V[int(.1*SR):],PULL,.01),1.4),1.,0,None,None,.01,.02),(rise(shape(S('Hose_Upward',.55,5.),PULL,.01),2.2),.6,0,200,None,.01,.02),(rise(shape(S('PM_SFE_WARPED',.85,1.),PULL,.01),1.8),.8,0,None,None,.01,.02),(rev(shape(S('Explosion_Warped',1.,0.2),PULL,.01)),.9,0,None,None,.01,.02),(rev(shape(S('Sci_Fi_Plasma_04',.6,'pk'),PULL,.01)),.7,0,None,None,.01,.02)]); save('pull',np.r_[rise(o,.9,.012),np.zeros((int(.1*SR),2))])
save('blast',fat(mix(3.,[(S('PM_CNE_99',.62,'pk'),1.3,0,None,260,1.6,.001),(S('Explosion_Warped',.85,'pk'),1.,.004,40,None,2.4,.001),(S('Sci_Fi_Plasma_04',.6,'pk'),1.,.0,40,None,1.6,.001),(S('Super_Blaster_04',.7,'pk'),.55,.02,60,None,1.8,.002),(S('Window_Small_Crack',.45,'pk'),.35,.0,700,None,.6,.001),(S('electric_fuse',.7,'pk'),.35,.06,500,None,1.5,.01),(S('transition_016',.8,2.),.35,.3,60,None,2.,.3)]),.9,2.2))
save('out',mix(.75,[(S('pbl_out'),1.,0,None,None,.2,.001),(S('Weapon_Reload_16',.9),.8,.01,120,None,.4,.001),(S('EnergyHumDown',1.6,0.6),.4,0,None,None,.4,.02)]),.9)
save('load',mix(.8,[(S('pbl_load'),1.,0,None,None,.2,.001),(S('sci_fi_weapon_reload_09',.8),.9,.02,40,None,.4,.001),(S('PM_FN_Spawns',1.),.35,.08,None,None,.4,.01)]),.9)
save('close',mix(.9,[(S('pbl_close'),1.,0,None,None,.2,.001),(S('power_up_flash',.75),.7,.03,None,None,.5,.002),(S('Vacuum_Movement',1.),.3,.1,None,None,.4,.03)]),.9)
save('equip',mix(1.1,[(S('pbl_equip'),1.,0,None,None,.2,.001),(S('dark_portal_wind',.9,1.),.5,.05,None,None,.6,.06),(S('power_up_flash',.6),.35,.18,None,None,.6,.01)]),.8)
