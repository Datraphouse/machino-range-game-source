import sys; sys.path.insert(0, _d if '_d' in globals() else '.')
from refcam_vp import Cam
# THE ONE THAT KNOCKS (game id tok, build id toq). Fitted to muzzle ring + rear gold ring + long edges + scope screen (toqfit.py)
CAM = Cam('../refs/myth/toq_ref.jpg', (2614., -17.), 1829., .191, (682.5, 384), (137.19, 348.56), 1.841, 0)
if __name__ == '__main__': CAM.save('refcam/toq_cam.json', 1365, 768)
