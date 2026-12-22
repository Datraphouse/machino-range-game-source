import sys, os; sys.path.insert(0, _d if '_d' in globals() else '.')
from refcam_vp import Cam
# AETHER-9 (game id ae9, build id aen) = Common Grade/Journey Starter.jpg. VP from the slide top + lower rail edges -> (3500, 250); muzzle-loop face ~0.4 of its height -> ~65 deg -> f 2200 (loop faces ~0.4 visible at the left edge)
CAM = Cam('../refs/myth/ae9_ref.jpg', (3500, 250), 2200, .15, (569, 464), (118, 472), 4.8, 0)
if __name__ == '__main__': CAM.save('refcam/aen_cam.json', 1138, 928)
