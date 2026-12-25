import sys; sys.path[:0]=['.','refcam']
import numpy as np
from jsq_vp import CAM
def sym(n,a,b):
    Y=min(np.arange(0,120,.1),key=lambda y:abs(CAM.at_y(*a,y)[0]-CAM.at_y(*b,-y)[0])); p=CAM.at_y(*a,Y); q=CAM.at_y(*b,-Y); print('SYM %-10s Y %.1f x %.1f z %.1f / %.1f'%(n,Y,p[0],p[1],q[1]))
def q(n,y,*P): print('%-10s y%5.1f '%(n,y),' '.join('(%.1f,%.1f)'%CAM.at_y(u,v,y) for u,v in P))
sym('plate top',(243,447),(212,431)); sym('leg toe',(184,547),(168,538)); sym('front top',(222,432),(201,421)); sym('mag bot',(640,872),(631,866)); sym('glass',(464,136),(421,134)); sym('muzzle',(23,378),(14,302)); sym('grip bottom',(720,583),(632,575)); sym('opt',(446,172),(421,170)); sym('plate',(313,191),(306,190)); sym('shell front',(332,217),(312,213)); sym('hood',(266,274),(258,274)); sym('stock slab',(1096,160),(1034,170))
q('grip c',0,(634,440),(724,440),(676,585)); q('barrel',0,(20,296),(28,383),(150,282),(150,374)); q('mag',0,(631,866),(708,824)); q('butt',0,(1095,127),(1130,180),(1050,432)); q('trig',0,(612,428),(640,400))
for x in (0,-100,-300,-600): print(x,CAM.proj(x,0,0))
