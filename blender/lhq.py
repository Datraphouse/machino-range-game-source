import sys; sys.path[:0]=['.','refcam']
import numpy as np
from lhq_vp import CAM
def sym(n,a,b):
    Y=min(np.arange(0,200,.1),key=lambda y:abs(CAM.at_y(*a,y)[0]-CAM.at_y(*b,-y)[0])); p=CAM.at_y(*a,Y); q=CAM.at_y(*b,-Y); print('SYM %-12s Y %.1f x %.1f z %.1f / %.1f'%(n,Y,p[0],p[1],q[1]))
def q(n,y,*P): print('%-10s y%5.1f '%(n,y),' '.join('(%.1f,%.1f)'%CAM.at_y(u,v,y) for u,v in P))
