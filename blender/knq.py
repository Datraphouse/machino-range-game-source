import sys; sys.path[:0]=['.','refcam']
import numpy as np
from knq_vp import CAM
def sym(n,a,b):
    Y=min(np.arange(0,200,.1),key=lambda y:abs(CAM.at_y(*a,y)[0]-CAM.at_y(*b,-y)[0])); p=CAM.at_y(*a,Y); q=CAM.at_y(*b,-Y); print('SYM %-12s Y %.1f x %.1f z %.1f / %.1f'%(n,Y,p[0],p[1],q[1]))
def q(n,y,*P): print('%-10s y%5.1f '%(n,y),' '.join('(%.1f,%.1f)'%CAM.at_y(u,v,y) for u,v in P))
if __name__=='__main__':
    sym('handle nose',(168.5,204.5),(112,196)); sym('handle low',(183,274),(129,264)); sym('shell tip',(238,329),(148.6,306)); sym('tray tip',(241,427.5),(152.4,403)); sym('tray low',(260,458.6),(205,441)); sym('ring',(325,363),(257,363)); sym('hole',(325,363),(264,363))
    q('grip',0,(735,470),(757,530),(748,560),(766,570),(810,530),(772,445)); q('mag',12,(600,440),(699,440),(699,545),(645,543))
    for x in (0,-200,-500,-900): print(x,np.round(CAM.proj(x,0,0),1))
