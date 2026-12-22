import sys, os; sys.path.insert(0, _d if '_d' in globals() else '.')
from refcam_vp import Cam
# FOUNDRY UTILITARIAN (game id utr, build id clw) = Common Grade/Clintwood.jpg (1062x1008). Long edges near parallel (slope -0.04) -> far VP; muzzle bore axis at the housing face ~ (45, 447); ~2.1 px/mm
CAM = Cam('../refs/myth/clw_ref.jpg', (8000, 170), 3000, .15, (531, 504), (45, 439), 2.35, 0)
if __name__ == '__main__': CAM.save('refcam/clw_cam.json', 1062, 1008)
