from kb2 import *
def pair(n,a,b):   # near point a, far point b mirrored across the centre plane -> half width, x, z
    best=min(((np.hypot(*(CAM.at_y(*a,y)[:2]-np.array(CAM.at_y(*b,-y)[:2]))),y) for y in np.arange(0,45,.1)))
    y=best[1]; print('%-10s'%n,'hw %.1f'%y,'x,z near',m(*a,y),'far',m(*b,-y),'miss %.1f'%best[0])
np.set_printoptions(suppress=True)
CAM_at=CAM.at_y
pair('railF',(270,270),(255,268)); pair('railTopF',(284,254.5),(270,254)); pair('blockT',(533,228),(513,227)); pair('bridge',(573,226),(552,227)); pair('holoBase',(556,220),(541,215)); pair('butt400',(1267,400),(1282,398)); pair('buttTop',(1259,262),(1277,264)); pair('recRear',(1026,250),(1053,247)); pair('fgr mount',(275,410),(262,400)); pair('mount2',(272,425),(248,415)); pair('legB',(533,517),(511,510)); pair('brkF',(556,540),(538,518)); pair('drumBk',(770,533),(757,532)); pair('gripBot',(980,540),(1002,515)); pair('fgBot',(433,634),(458,600)); pair('mus',(585,290),(552,265)); pair('block side',(574,255),(552,228)); pair('rec rail',(858,200),(852,199))
print('drum z=-28'); 
from itertools import islice
for n,P in {'near rim':[(622,254),(640,285),(655,320),(664,360),(663,400),(650,445),(625,480)],'ridge':[(587,268),(610,292),(620,310),(631,360),(630,410),(618,450)],'rear':[(780,262),(800,292),(815,330),(821,365),(815,410)],'rear blue':[(778,262),(797,335),(797,380),(790,420)],'cyan':[(806,340),(809,360),(807,390),(797,428)],'vent':[(590,310),(600,335),(606,365),(605,400),(597,425)],'plug':[(650,322),(667,370),(655,430)]}.items(): print(n,ring(P,-28.),ring(P,-31.))
print('ring sil'); print([ (z0,on_x(600,500,-248).round(1).tolist(),on_x(590,243,-248).round(1).tolist()) for z0 in (0,)])
