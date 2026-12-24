from mnlib import *
print('octagon muzzle ring', [np.round(on_x(u,v,0)[1:],1).tolist() for u,v in [(37,336),(50,342),(62,384),(59,440),(58,468),(30,450),(19,372),(24,350)]])
print('hole', [np.round(on_x(u,v,0)[1:],1).tolist() for u,v in [(28,360),(34,362),(41,390),(43,420),(38,446),(31,440),(22,405),(21,375)]])
for n,p in dict(brake_end=(308,390),bfront=(350,390),pan=(454,380),cylf=(1070,300),cylr=(1210,290),trig=(1150,420),gripmid=(1270,480),foot=(1280,640),web=(1290,262),hammer=(1255,180),optT=(900,60),slideT=(520,196),guardB=(1070,503),fgB=(420,567)).items(): print(n,m(*p,0),m(*p,25))
