import sys, os; sys.path.insert(0, _d if '_d' in globals() else '.')
from refcam_vp import Cam
# MAGIC MISSILE (game id mgm, build id mmq). VP (4700, 0) from 10 sub-pixel edges; f 1850 where both rims of the violet collar come out the same radius (40 mm); level camera. Rear tube then reads +-32.3 mm round the bore, slot edges level
CAM = Cam('../refs/myth/mmq_ref.jpg', (4700, 0), 1850, .432, (682.5, 384), (222, 358.61), 1.59, 0)
if __name__ == '__main__': CAM.save('refcam/mmq_cam.json', 1365, 768)
