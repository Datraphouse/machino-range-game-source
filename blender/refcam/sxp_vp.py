import sys, os; sys.path.insert(0, _d if '_d' in globals() else '.')
from refcam_vp import Cam
# 6ix Pelletz (game id six) = Uncommon Grade/6ix Pelletz.jpg (1593x672). VP from 12 fitted edges; f from the muzzle rim + collar rings + barrel silhouettes (rms 0.7 px); level camera
CAM = Cam('../refs/myth/sxp_ref.jpg', (4633.9, 55.0), 2270, .2067, (796.5, 336), (38, 309.5), 2.2, 0)
if __name__ == '__main__': CAM.save('refcam/sxp_cam.json', 1593, 672)
