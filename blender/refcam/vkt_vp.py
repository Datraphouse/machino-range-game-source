import sys, os; sys.path.insert(0, _d if '_d' in globals() else '.')
from refcam_vp import Cam
# V1KT0R (game id fam). VP from the two fin-stack edge lines (top -0.026, bottom -0.193) -> (2880, 88); lens from the upper muzzle ellipse (65 x 115 px, 55.6 deg); muzzle tube 34 mm = 115 px
CAM = Cam('../refs/myth/fam_ref.jpg', (2880, 88), 2480, .1, (682.5, 384), (62, 315), 3.4, 0)
if __name__ == '__main__': CAM.save('refcam/vkt_cam.json', 1365, 768)
