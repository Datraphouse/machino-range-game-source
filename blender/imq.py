import sys; sys.path[:0]=['.','refcam']
import numpy as np
from imq_vp import CAM
def sym(n,a,b):
    Y=min(np.arange(0,120,.1),key=lambda y:abs(CAM.at_y(*a,y)[0]-CAM.at_y(*b,-y)[0])); p=CAM.at_y(*a,Y); q=CAM.at_y(*b,-Y); print('SYM %-10s Y %.1f x %.1f z %.1f / %.1f'%(n,Y,p[0],p[1],q[1]))
def q(n,u,v,y): x,z=CAM.at_y(u,v,y); print('%-12s y%5.1f x %7.1f z %6.1f'%(n,y,x,z))
sym('muzzle',(66.5,262),(49.5,260)); sym('frame top',(343,170),(314,165)); sym('frame bot',(358,350),(312,340)); sym('pod front',(349,405),(331,400)); sym('mag front',(862.5,610),(852.6,606)); sym('trigshoe',(815,365),(801,369)); sym('guardtip',(824,389),(814.5,388)); sym('screenholder',(1160,325),(1121,315)); sym('buttend',(1290,140),(1298,143)); sym('holo base',(828,148),(799,146)); sym('grip front',(866,480),(843.5,480))
for y in (0,14,24):
  for n,u,v in (('bar top muz',58.2,221),('bar bot muz',58.2,301),('collar',330,250),('grip mid',900,480),('grip bot',895,585),('trig',812,340),('magbot',890,740),('butt',1295,300),('butt top',1200,133),('buttheel',1290,438),('pod bot',480,740),('fg heel',745,590),('rear top',900,146),('sight block',700,70),('holo base',815,145)): q(n,u,v,y)
for x in (0,-100,-300,-600): print(x,CAM.proj(x,0,0))
