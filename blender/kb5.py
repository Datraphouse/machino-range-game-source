from kb4 import *
print('=====')
def pz(n,a,b,x=None):  # two points on the same level edge pair: solve half width with equal z only, given both lie on lines along x
    pass
def linepair(n,A,B):  # near edge line A (2 pts), far edge line B (2 pts), both parallel to the bore: hw,z
    best=None
    for y in np.arange(0,45,.25):
        za=[CAM.at_y(*p,y)[1] for p in A]; zb=[CAM.at_y(*p,-y)[1] for p in B]; e=abs(np.mean(za)-np.mean(zb))
        if best is None or e<best[0]: best=(e,y,np.mean(za),np.ptp(za),np.ptp(zb))
    print(n,np.round(best,2))
pair('leg mid',(505,432),(474,440)); pair('leg up',(485,400),(457,405)); pair('leg low',(524,490),(495,490))
linepair('tray top',[(612,505),(740,484)],[(645,470),(698,467)]); linepair('guard in',[(820,443),(850,440)],[(812,435),(845,430)])
linepair('recv top',[(870,217),(1010,208)],[(860,200),(990,196)]); linepair('holo base top',[(600,206),(740,201)],[(560,207),(700,202)]); linepair('bar',[(600,226),(740,220)],[(590,241),(700,238)])
linepair('stock comb',[(1140,270),(1230,258)],[(1140,265),(1230,256)])
for n,u,v,y in [('rail back',480,264,7),('blk back',574,262,9),('holo L',554,97,0),('holo R top',700,96,0),('holo R bot',751,200,0),('base L',541,218,6),('base R',771,215,6),('rec front top',756,235,19),('rec rear',1050,250,19),('rec rear low',1054,280,19),('port L',800,240,19),('port R',922,240,19),('panel L',902,320,19),('panel rear',1033,280,19),('beam bot',965,350,18),('guard front',803,447,9),('guard rear',890,447,10),('trig',846,420,4),('grip top',900,360,17),('grip bot',945,560,16),('stock wrist',1000,340,18),('stk comb L',1088,294,16),('stk comb',1110,270,18),('heel',1262,256,18),('toe',1262,516,18),('pad mid',1268,400,18),('fg top',262,405,8),('fg bot',400,657,17),('fg back',425,430,14),('fg waist',381,450,15),('rail F',255,268,-7),('brk front',540,530,9),('brk rear',770,533,6),('bridge R',820,235,14),('receiver rail R',996,203,7),('sling',1200,500,3)]: print('%-16s'%n,m(u,v,y))
