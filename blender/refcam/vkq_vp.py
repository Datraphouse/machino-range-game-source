import sys; sys.path.insert(0, _d if '_d' in globals() else '.')
from refcam_vp import Cam
# VALKYRIE-32 (game id vk3, build id vkq). Fitted to muzzle, torch lens, cylinder ring and long edges (vkqfit.py); muzzle outer radius 12 mm
CAM = Cam('../refs/myth/vkq_ref.jpg', (4753., -86.), 2667., .235, (682.5, 384), (32.35, 248.94), 3.527, 0)
if __name__ == '__main__': CAM.save('refcam/vkq_cam.json', 1365, 768)
