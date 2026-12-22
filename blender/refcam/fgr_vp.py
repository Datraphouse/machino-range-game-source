import sys, os; sys.path.insert(0, _d if '_d' in globals() else '.')
from refcam_vp import Cam
# FIRST GRADE (game id odr, build id fgr) = Common Grade/First Grade.jpg (1365x768). VP from snapped long edges (refcam_fit.py); f from the shroud ring ellipses
CAM = Cam('../refs/myth/fgr_ref.jpg', (4380.3, -114.0), 1950, .25, (682.5, 384), (25, 418.7), 1.7, 0)
if __name__ == '__main__': CAM.save('refcam/fgr_cam.json', 1365, 768)
