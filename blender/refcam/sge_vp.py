import sys, os; sys.path.insert(0, _d if '_d' in globals() else '.')
from refcam_vp import Cam
# SAGE (game id amr, build id sge) on Common Grade/Ghost.jpg (white-background copy refs/myth/amr_ref.jpg). VP from barrel + handguard top edges -> (3900, 214);
# brake front face ~60 px wide for ~95 px tall -> yaw ~32 deg -> f ~1900; brake ~75 mm tall = 109 px at the muzzle.
CAM = Cam('../refs/myth/amr_ref.jpg', (3900, 214), 1900, .15, (796.5, 336), (48, 366), 1.6, 0)
if __name__ == '__main__': CAM.save('refcam/sge_cam.json', 1593, 672)
