import numpy as np,struct
SR=44100
def load(p,st=0,ln=None):          # st, ln: read only that many seconds (long recordings)
    b=open(p,'rb').read() if ln is None else np.memmap(p,np.uint8,'r'); i=12; fm=None
    while i+8<=len(b):
        k=bytes(b[i:i+4]); n=struct.unpack('<I',bytes(b[i+4:i+8]))[0]
        if k==b'fmt ': tag,ch,sr,_,_,bits=struct.unpack('<HHIIHH',bytes(b[i+8:i+24])); tag=struct.unpack('<H',bytes(b[i+32:i+34]))[0] if tag==0xFFFE else tag
        if k==b'data': raw=b[i+8:i+8+n]; w=bits//8*ch*sr; T=len(raw)/w; st=min(st,max(0,T-(ln or 0))); raw=raw if ln is None else bytes(raw[int(st*sr)*(w//sr):int((st+ln)*sr)*(w//sr)]); break
        i+=8+n+(n&1)
    w=bits//8; raw=raw[:len(raw)//(w*ch)*(w*ch)]
    if tag==3: a=np.frombuffer(raw,'<f4' if w==4 else '<f8').astype(float)
    elif w==3: q=np.frombuffer(raw,np.uint8).reshape(-1,3).astype(np.int32); a=((q[:,0]<<8|q[:,1]<<16|q[:,2]<<24)>>8)/8388608.
    elif w==2: a=np.frombuffer(raw,'<i2')/32768.
    else: a=np.frombuffer(raw,'<i4')/2.**31
    a=a.reshape(-1,ch); a=a[:,:2] if ch>=2 else np.repeat(a,2,1)
    if sr!=SR:                      # clean FFT resample
        n=len(a); m=int(round(n*SR/sr)); F=np.fft.rfft(a,axis=0); G=np.zeros((m//2+1,2),complex); k=min(len(F),len(G)); G[:k]=F[:k]; a=np.fft.irfft(G,m,axis=0)*m/n
    return a
def onset(a,th=0.05):
    m=np.abs(a).max(1); return int(np.argmax(m>m.max()*th))
def band(a,lo,hi,sl=0.25):          # zero-phase band-pass, log-cosine slopes
    n=len(a); f=np.fft.rfftfreq(n,1/SR)+1e-6; g=np.ones_like(f)
    if lo: g*=1/(1+(lo/f)**6)
    if hi: g*=1/(1+(f/hi)**6)
    return np.fft.irfft(np.fft.rfft(a,axis=0)*g[:,None],n,axis=0)
