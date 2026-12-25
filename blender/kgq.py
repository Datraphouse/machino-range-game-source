import sys; sys.path[:0]=['.','refcam']
import numpy as np
from kgq_vp import CAM
def sym(n,a,b):
    Y=min(np.arange(0,120,.1),key=lambda y:abs(CAM.at_y(*a,y)[0]-CAM.at_y(*b,-y)[0])); p=CAM.at_y(*a,Y); q=CAM.at_y(*b,-Y); print('SYM %-12s Y %.1f x %.1f z %.1f / %.1f'%(n,Y,p[0],p[1],q[1]))
def q(n,y,*P): print('%-10s y%5.1f '%(n,y),' '.join('(%.1f,%.1f)'%CAM.at_y(u,v,y) for u,v in P))
if __name__=='__main__':
    sym('muz hole',(29.5,404),(16.5,398)); sym('muz ring',(33,402),(11,398)); sym('up hole',(343.5,250),(328,252)); sym('up ring',(346.5,250),(323,252)); sym('slab front',(353,255),(313,250)); sym('slab top',(351,205),(327,201)); sym('frame bot',(349,446),(314,430)); sym('frame wst',(341,300),(309,300)); sym('ub hole',(370,515),(347,508)); sym('ub oct',(400,470),(344,490)); sym('ub ring',(382,500),(343,500)); sym('optic base',(1076,152),(1018,146)); sym('optic top',(1080,60),(1033,59)); sym('optic mid',(1087,72),(1021,72)); sym('mag front',(1241,630),(1211,614)); sym('hammer',(1230,180),(1212,188)); sym('gold ring',(1241,287),(1213,285))
    q('tube',0,(60,349.8),(60,447.3),(290,332),(290,423.6),(325,328)); q('grip',0,(1200,440),(1212,550),(1290,650),(1343,560),(1333,440),(1290,300)); q('top',0,(420,195),(950,175),(1000,150),(1200,60),(1255,177)); q('cyl',0,(1075,200),(1210,345),(1140,350)); q('guard',0,(1080,430),(1180,470),(910,470)); q('ubar',0,(350,455),(345,560),(748,470)); q('can',0,(440,460),(800,420))
    for x in (0,-100,-300,-400): print(x,np.round(CAM.proj(x,0,0),1))
