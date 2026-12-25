import sys; sys.path[:0]=['.','refcam']
import numpy as np
from jkq_vp import CAM
def sym(n,a,b):
    Y=min(np.arange(0,120,.1),key=lambda y:abs(CAM.at_y(*a,y)[0]-CAM.at_y(*b,-y)[0])); p=CAM.at_y(*a,Y); q=CAM.at_y(*b,-Y); print('SYM %-10s Y %.1f x %.1f z %.1f / %.1f'%(n,Y,p[0],p[1],q[1]))
def q(n,u,v,y): x,z=CAM.at_y(u,v,y); print('%-12s y%5.1f x %7.1f z %6.1f'%(n,y,x,z))
sym('rail tooth',(334,230),(309,230)); sym('top rail fr',(320,240),(309,238)); sym('bot rail fr',(328,436),(316,425)); sym('mag bot fr',(732,592),(712,583)); sym('floorplate',(731,650),(710,638)); sym('gold plate',(718,436),(683,422)); sym('stock lug',(1208,327),(1178,321)); sym('stock lug2',(1172,292),(1138,287)); sym('stock toe',(1318,404),(1290,398)); sym('grip toe',(1062,543),(1015,527)); sym('guard top',(985,411),(965,402)); sym('guard bot',(920,440),(915,432)); sym('rail slot',(708,221),(660,222)); sym('tooth1',(337,228),(311,228)); sym('buttplate',(1322,408),(1296,404))
for y in (0,12,20,26):
  for n,u,v in (('bar top muz',10.5,336.6),('bar bot muz',10.5,400.4),('grip top',1045,372),('grip bot',1088,535),('trig',955,390),('magbot',805,640),('magtop',800,440),('butt',1345,300),('butt top',1330,201),('hg top',500,241),('hg bot',500,406),('hg crease',500,304),('rec crease',900,261),('rail top',700,212),('optic',895,157),('rear lens',1008,155),('plate top',800,425)): q(n,u,v,y)
for x in (0,-100,-300,-600,-800): print(x,CAM.proj(x,0,0))
