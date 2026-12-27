"""Mix the explosion sounds from real Sonniss GDC 2015-2019 recordings (Gamemaster Explosion Pack, Airborne Sound howitzers, Coll Anderson mortar, Lukas Tvrdon
Distant Blast, Bottle Rocket / Rock The Speakerbox / SoundMorph / Soundrangers hits, Kopeikin + Cellotto rubble, Soundopolis thunder) into game stems:
b0-b3 close blast (crack + body + deep boom), t0-t2 rolling tail, d0-d2 falling debris, f0-f1 far away.   usage: python mkboom.py <raw_dir> <out_dir> <dir of wavio.py>"""
import sys,os,wave,glob; sys.path.insert(0,sys.argv[3])
from wavio import *
RAW,OUT=sys.argv[1:3]; os.makedirs(OUT,exist_ok=True); C={}
def src(k,rate=1,start=None):       # recording by name part, cut to 4 ms before its attack, played at `rate`
    if k not in C: C[k]=load(glob.glob(RAW+'/*'+k+'*')[0])
    a=C[k]; e=np.sqrt(np.convolve((a**2).mean(1),np.ones(220)/220,'same'))
    if start is None: start=max(0,int(np.argmax(e>e[:int(1.2*SR)].max()*0.3))/SR-0.004)
    a=a[int(start*SR):]
    if rate!=1: n=int(len(a)/rate); t=np.arange(n)*rate; a=np.stack([np.interp(t,np.arange(len(a)),a[:,c]) for c in(0,1)],1)
    return a
def shape(a,dur,fo,fi=0.001):
    n=int(dur*SR); b=np.zeros((n,2)); m=min(n,len(a)); b[:m]=a[:m]; k=int(fi*SR); b[:k]*=np.linspace(0,1,k)[:,None]; m=min(m,n); k=min(int(fo*SR),m); b[m-k:m]*=(np.linspace(1,0,k)**2)[:,None]; return b
nrm=lambda a,win=0.25:a/(np.sqrt((a[:int(win*SR)]**2).mean())+1e-9)*0.2
def mix(dur,L):                     # (sound, gain, start s, low cut, high cut, fade)
    o=np.zeros((int(dur*SR),2))
    for a,g,at,lo,hi,fo in L: s=nrm(band(shape(a,dur-at,fo),lo,hi))*g; i=int(at*SR); o[i:i+len(s)]+=s[:len(o)-i]
    return o
def boom(o,h=0.9):                  # overtones of the 28-85 Hz boom (85-260 Hz), so the weight is heard on small speakers; then gentle clip
    lo=band(o,28,85); p=np.abs(lo).max()+1e-9; o=o+band(np.tanh(3.5*lo/p)*p,85,260)*h; o=band(o,27,None); p=np.abs(o).max(); return np.tanh(1.9*o/p)/np.tanh(1.9)
def save(n,o,peak=0.94,half=False):
    k=int(0.0008*SR); o=o.copy(); o[:k]*=np.linspace(0,1,k)[:,None]; m=int(.12*SR); o[-m:]*=(np.linspace(1,0,m)**2)[:,None]; o=o/np.abs(o).max()*peak; sr=SR
    if half: o=band(o,None,8500)[::2]; sr=SR//2
    w=wave.open(f'{OUT}/{n}.wav','wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(sr); w.writeframes((np.clip(o,-1,1)*32767).astype('<i2').tobytes()); w.close()
S=src
save('b0',boom(mix(2.6,[(S('Howitzer_M101_C3_105_mm_Dist'),.8,0,140,None,.5),(S('explosion_large_08'),1.0,0,None,None,1.2),(S('Impact_Boom_Dist',1.0),1.25,.012,None,160,1.4),(S('explosion_009'),.32,0,900,None,.4)])))
save('b1',boom(mix(2.6,[(S('Boomy_Crack'),.95,0,60,None,.9),(S('explosion_large_07'),1.0,0,None,None,1.0),(S('underwater_blast',.92),1.2,.01,None,170,1.2),(S('Mortar_Explosion'),.35,0,500,None,.8)])))
save('b2',boom(mix(2.6,[(S('Mortar_Explosion'),.6,0,200,None,1.0),(S('Distant_Blast_05'),1.0,0,None,None,1.3),(S('explosion_large_no_tail',.9),1.0,0,None,None,.5),(S('Impact_Boom_Dist',1.15),1.0,.015,None,150,1.2)])))
save('b3',boom(mix(2.6,[(S('Howitzer_M101_C1'),1.0,0,60,None,1.2),(S('explosion_med',.86),.9,0,None,None,1.0),(S('underwater_blast',1.08),1.15,.008,None,170,1.0),(S('explosion_009',.85),.4,0,700,None,.4)])))
save('t0',boom(mix(5.0,[(S('Explosion_8'),1.0,0,45,3500,2.8),(S('Distant_Blast_38'),.7,.05,60,3000,2.0)]),.4),.8,True)
save('t1',boom(mix(5.0,[(S('Thunder_Boom',1,6.35),.9,0,40,3000,3.0),(S('Distant_Blast_05',.9),.8,0,40,2500,2.2)]),.4),.8,True)
save('t2',boom(mix(5.0,[(S('Planet_Explosion_Low',1.05),1.0,0,40,3200,3.0),(S('Distant_Blast_26',.9),.6,.03,50,3000,2.0)]),.4),.8,True)
save('d0',mix(3.2,[(S('rock_tumble',1,.1),1.0,0,160,None,1.0),(S('soil_and_dirt',1),.4,.05,120,None,.8)]),.7)
save('d1',mix(3.2,[(S('dirt_collapse',.9),1.0,0,160,None,1.2),(S('Smash_Rock'),.45,.35,250,None,.8)]),.7)
save('d2',mix(3.2,[(S('Eradicated_Tree'),1.0,0,170,None,1.4),(S('brick_impact'),.4,.5,250,None,.3),(S('brick_impact',.8),.3,.95,250,None,.3)]),.7)
save('f0',boom(mix(4.5,[(S('Distant_Blast_26'),1.0,0,35,1400,2.0),(S('Distant_Blast_05',.85),1.0,0,None,900,2.4)]),.7),.85,True)
save('f1',boom(mix(4.5,[(S('Distant_Blast_17',.85),1.0,0,None,1500,1.6),(S('Thunder_Boom',.9,6.35),.7,.05,40,900,2.4),(S('underwater_blast',.8),.8,0,None,200,1.4)]),.7),.85,True)
