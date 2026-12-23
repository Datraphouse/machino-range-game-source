import sys, numpy as np; sys.path.insert(0,'refcam'); sys.path.insert(0,'.')
from refcam.bfx_vp import CAM as C
def pair(n,P,Q):
    q=np.array([C.at_y(*P,20)[0],20.,C.at_y(*P,20)[1]])
    F=lambda q: np.r_[np.array(C.proj(q[0],q[1],q[2]))-P, np.array(C.proj(q[0],-q[1],q[2]))-Q]
    for _ in range(20): r=F(q); J=np.array([(F(q+h)-r)/.01 for h in np.eye(3)*.01]).T; q=q-np.linalg.lstsq(J,r,rcond=None)[0]
    print(f'{n:16s} x {q[0]:7.1f} half {q[1]:5.1f} z {q[2]:6.1f} err {np.abs(F(q)).max():.1f}')
pair('rail tooth1',(646,281),(632,280)); pair('rail base',(645,295),(633,292)); pair('sight peak L',(935,240),(913,236)); pair('sight foot',(876,284),(855,275)); pair('sight peakR',(950,240),(928,236)); pair('rail rear',(832,276),(820,267))
pair('shield front?',(42,370),(30,345)); pair('sight hole',(943,258),(920,250)); pair('strap',(1014,267),(972,272)); 
for n,p,ys in (('muzzle bot',(12,411),(0,)),('hexes side',(99.3,379.2),(20,24,28)),('hex slant',(69,353),(14,18,22)),('hex top',(79,334.5),(0,)),('hex top2',(167,328),(0,)),('hex top3',(211,325),(0,)),('hex top4',(296,319),(0,)),('hex slant2',(122,349),(14,18,22)),('hex slant3',(174,345),(14,18,22)),('cap c',(95,447),(0,)),('cap bot',(75,479),(0,)),('cap top',(75,432),(0,)),('tube top',(125,434),(0,)),('tube bot',(125,473),(0,)),('pump bot',(166,508),(0,)),('pump ridge',(166,454),(20,26,30)),('grip heel',(1010,573),(0,10,14)),('butt end',(1360,300),(0,12)),('butt bot',(1335,438),(0,12)),('green face',(900,380),(12,16,20)),('rcv blk',(690,411),(12,16,20,24)),('guard',(900,452),(0,6)),('fr tube top',(585,390),(0,)),('fr tube bot',(585,423),(0,)),('barrel mid top',(400,325),(0,)),('barrel mid bot',(400,356),(0,8)),('barrel top',(20,355),(0,)),('barrel bot',(28,409.5),(0,))):
    print(f'{n:14s}',[tuple(np.round(C.at_y(*p,y),1)) for y in ys])
