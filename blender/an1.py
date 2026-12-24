from anlib import *
P=lambda n,u,v,y=0: print('%-12s'%n,m(u,v,y))
for n,u,v in (('muz top',34,317),('muz bot',38,410),('brake end',150,400),('collar top',160,302),('shr bot',160,416),('grip',1040,470),('trig',950,420),('butt top',1363,233),('butt bot',1349,490),('sight',749,194),('opt rear',895,220),('rcv top',960,252),('rail',820,268),('tube nose',16,453),('tube bot',38,477),('fore bot',185,508),('fore rear',593,430)): P(n,u,v)
print('ring band',[np.round(on_x(u,v,x),1).tolist() for x in (-120,) for u,v in ((122,413),(133,450),(129,471))])
# front plane outline of the brake and nose
for x in (0,-6): print('brake',x,[np.round(on_x(u,v,x)[1:],1).tolist() for u,v in ((13,350),(20,320),(33,317),(41,347),(38,409),(24,398))])
print('nose',ring([(12.5,440),(20,434.5),(20,467.5),(14,461)]))
pair('reticle fr',(767,190),(731,190)); pair('opt frame',(768,214),(731,212)); pair('stock pad',(1291,235),(1281,235)) ; pair('fore front',(176,470),(150,474))
