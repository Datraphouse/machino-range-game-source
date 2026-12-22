import sys, os; sys.path.insert(0, _d if '_d' in globals() else '.')
from refcam_vp import Cam
# HV-50 / THE HAMMER (game id hvr, build id hmr). VP from the brake's top/bottom edges -> (5420, 7); thin muzzle face (~16 x 112 px) -> ~13 deg -> f 1100; brake 36 mm = 112 px
CAM = Cam('../refs/myth/hvr_ref.jpg', (5420, 7), 1100, .15, (682.5, 384), (16, 401), 3.1, 0)
if __name__ == '__main__': CAM.save('refcam/hmr_cam.json', 1365, 768)
