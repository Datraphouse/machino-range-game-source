import sys, os; sys.path.insert(0, _d if '_d' in globals() else '.')
from refcam_vp import Cam
# BATTERIZER (game id cgu). Near side view: muzzle face ellipse 12 x 84 px -> ~8 deg yaw -> VP x = pp + f*cot(8); rail top rises 2 px / 600 px -> VP y ~ 120; muzzle 40 mm = 84 px
CAM = Cam('../refs/myth/cgu_ref.jpg', (18350, 120), 2500, .12, (569, 464), (28, 360), 2.1, 0)
if __name__ == '__main__': CAM.save('refcam/cgu_cam.json', 1138, 928)
