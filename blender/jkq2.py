import sys; sys.path[:0]=['.','refcam']
import numpy as np
from jkq_vp import CAM
def sym(n,a,b):
    Y=min(np.arange(0,120,.1),key=lambda y:abs(CAM.at_y(*a,y)[0]-CAM.at_y(*b,-y)[0])); p=CAM.at_y(*a,Y); q=CAM.at_y(*b,-Y); print('SYM %-10s Y %.1f x %.1f z %.1f / %.1f'%(n,Y,p[0],p[1],q[1]))
def pl(n,x0,pts):
    for u,v in pts: Y=min(np.arange(-40,60,.1),key=lambda y:abs(CAM.at_y(u,v,y)[0]-x0)); print('PLANE',n,(u,v),'Y %.1f z %.1f'%(Y,CAM.at_y(u,v,Y)[1]))
def q(n,u,v,y): x,z=CAM.at_y(u,v,y); print('%-12s y%5.1f x %7.1f z %6.1f'%(n,y,x,z))
sym('tooth front',(318,240),(309,238)); sym('bot rail',(328,437),(316,425)); sym('bot rail low',(330,438),(320,433)); sym('mag',(732,592),(712,583)); sym('magtop',(732,440),(708,432)); sym('floor',(732,650),(710,638)); sym('gold',(722,436),(683,421)); sym('goldtop',(718,424),(684,412)); sym('lug',(1208,327),(1178,321)); sym('toe',(1318,404),(1288,390))
sym('optic base',(900,212),(870,204)); sym('ruler base',(998,212),(969,199)); sym('tg front',(921,440),(909,425)); sym('stock front',(1202,280),(1138,270))
x0=CAM.at_y(697,229,10.6)[0]; pl('hg rear',x0,[(698,240),(700,270),(703,289),(706,335),(703,360),(700,382)])
x0=CAM.at_y(321,249,14)[0]; print('hg front x',x0); pl('hg front',x0,[(321,250),(325,280),(329,314),(330,360),(329,419)])
x0=CAM.at_y(701,231,12)[0]; print(x0); pl('rec front',x0,[(701,231),(708,250),(715,273),(716,300),(716,322)])
x0=CAM.at_y(1086,208,12)[0]; print(x0); pl('rec rear',x0,[(1086,208),(1100,248),(1102,268),(1100,282),(1096,300)])
x0=CAM.at_y(1322,206,0)[0]; pl('butt',x0,[(1340,222),(1343,246),(1343,270)])
for y in (0,12,20,26):
  for n,u,v in (('grip top',1045,372),('grip bot',1088,535),('trig',955,390),('magbot',805,640),('magtop',800,440),('butt',1345,300),('butt top',1330,201),('hg top',500,241),('hg bot',500,406),('hg crease',500,304),('rec crease',900,261),('rail top',700,212),('ring top',930,136),('lens c',934,157),('holo c',894,157),('rear lens',1008,155),('knob',1054,155),('plate top',800,425),('fsight',232,293),('drum',262,292),('barrelneck',255,355)): q(n,u,v,y)
