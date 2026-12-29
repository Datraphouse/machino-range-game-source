"""Magma Cannon (mgc) sounds from Sonniss GDC 2015-2018 recordings: real Kilauea lava (Discover Oregon), Volcano Eruption (Olivier Girardot), Designed Fire (Gregor Quendel),
Steampunk Weapons / Future Weapons 3 (SoundMorph), mud splat + boulder + rockslide + torch (Soundrangers), Borax slime and acid sizzle (Mattia Cellotto), forge sizzle (Eiravaein).
usage: python mkmagma.py <raw_dir> <sfx/myth dir> <dir of wavio.py>"""
import sys,os,wave,glob; sys.path.insert(0,sys.argv[3])
from wavio import *
RAW,OUT=sys.argv[1:3]; C={}
def rd(k):
    if k not in C: C[k]=load(glob.glob((OUT if k.startswith('mgc_') else RAW)+'/*'+k+'*')[0])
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
    w=wave.open(f'{OUT}/magma_{n}.wav','wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((np.clip(o,-1,1)*32767).astype('<i2').tobytes()); w.close()
    s=o.mean(1); F=np.abs(np.fft.rfft(s))**2; fr=np.fft.rfftfreq(len(s),1/SR); T=F.sum(); e=np.sqrt(np.convolve(s**2,np.ones(441)/441,'same')); q=lambda d:(len(e)-np.argmax(e[::-1]>e.max()*10**(-d/20)))/SR
    print(f'{n:7s} {len(o)/SR:4.2f}s peak at {np.argmax(e)/SR*1000:4.0f}ms  -10dB {q(10):4.2f} -20dB {q(20):4.2f} | <60 60-120 120-400 400-2k >2k:',*[f'{F[(fr>=l)&(fr<h)].sum()/T*100:3.0f}' for l,h in((0,60),(60,120),(120,400),(400,2000),(2000,22000))])
S=src
save('shot',fat(mix(1.5,[(S('Shotgun_2_Shot',1,'pk'),1.,0,45,None,.5,.001),(S('Grenade_Launcher_2_Hit',.85,'pk'),1.,.004,None,500,.7,.001),(S('mud_splat_heavy',.72,'pk'),1.15,.012,90,None,.4,.001),(S('Volcano_Eruption',.8,2.2),.55,.02,35,420,1.,.02),(S('Fire_Swooshes_Burst',1.15),.45,.03,150,None,.9,.03)])))
save('roar',mix(1.1,[(S('torch_whoosh',.62),.9,0,None,None,.4,.03),(S('Firestorm_Flamer',.85,.5),.8,0,90,None,.6,.12),(S('Various63',.7),.35,.05,300,5000,.5,.03)]),.8)
save('tail',mix(2.8,[(S('Short_Windy_Crackles',1,2.),1.,0,350,None,1.8,.05),(S('Fire_Swooshes_Burst',.9,2.3),.6,0,120,None,1.6,.1),(S('Volcano_Eruption',.7,6.),.5,0,40,300,2.,.15),(S('GEY_Steam',1,2.),.35,.1,900,None,2.,.3)]),.8)
for i,(r,bx,rb) in enumerate(((.7,'Various16',.6),(.85,'Various05',.55),(1.,'Various16',.8))):
    save(f'splat{i}',fat(mix(2.2,[(S('mud_splat_heavy',r,'pk'),1.2,0,40,None,.35,.001),(S(bx,rb),.75,.006,150,None,.3,.001),(S('boulder_impact',.8+.1*i),.55,.0,50,2500,.5,.001),(S('Fire_Impacts_Large',1.1+.1*i,1.3),.5,.02,60,None,1.2,.03),(S('Acid_Drop',.75+.1*i),.26,.09,700,9000,1.5,.04),(S('Short_Windy_Crackles',1,(4.,7.,2.2)[i]),.22,.25,500,None,1.2,.15)]),.5,1.5))
save('out',mix(.75,[(S('mgc_out'),1.,0,None,None,.2,.001),(S('boulder_impact',1.25),.5,.02,120,None,.4,.001),(S('forge_hotiron'),.4,.06,600,None,.5,.01)]),.9)
save('load',mix(.8,[(S('mgc_load'),1.,0,None,None,.2,.001),(S('boulder_impact',.95),.65,.03,60,None,.5,.001),(S('Various05',.8),.35,.02,200,None,.3,.001),(S('forge_hotiron',.8),.3,.12,600,None,.5,.02)]),.9)
save('rack',mix(.9,[(S('mgc_rack'),1.,0,None,None,.2,.001),(S('rockslide_02',1.1,1.8),.3,.02,250,None,.5,.03),(S('torch_whoosh',.9),.35,.22,None,None,.4,.03)]),.9)
save('equip',mix(1.1,[(S('mgc_equip'),1.,0,None,None,.2,.001),(S('torch_whoosh',.8),.6,.08,None,None,.4,.05),(S('Short_Windy_Crackles',1,2.),.35,.15,500,None,.7,.1)]),.8)
