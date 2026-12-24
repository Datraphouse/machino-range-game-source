# mq_all.py outdir : compact every streamed gun in dist into outdir/<gun>.mq (4 at a time) and list the savings
import sys,os,glob,gzip,json; from multiprocessing import Pool
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); import mq
D=os.path.join(os.path.dirname(os.path.abspath(__file__)),'../game/dist/anim/')
def f(a):
    g,o=a; b=open(D+g+'.glb','rb').read(); e=mq.enc(b)
    if e is None: return g,0,0
    open(f'{o}/{g}.mq','wb').write(e); return g,len(gzip.compress(b,6)),len(gzip.compress(e,6))
if __name__=='__main__':
    G=sorted(x[len(D):-4] for x in glob.glob(D+'*.glb')); G=[g for g in G if os.path.exists(D+g+'_upper_color.webp') and not g.startswith(('rls_','machino'))]
    with Pool(4) as p: R=p.map(f,[(g,sys.argv[1]) for g in G],chunksize=4)
    print(len(G),'guns; left as is',[r[0] for r in R if not r[1]],'; %.1f -> %.1f MB'%(sum(r[1] for r in R)/1e6,sum(r[2] for r in R)/1e6))
