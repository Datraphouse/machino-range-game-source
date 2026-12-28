import sys; sys.path.insert(0, _d if '_d' in globals() else '.')
from refcam_vp import Cam
# UPPER CLASS (game id upc, build id ucq). Fitted to muzzle ring + long edges + yoke uprights (ucqfit.py); muzzle ring outer radius 29 mm
CAM = Cam('../refs/myth/ucq_ref.jpg', (2852., -27.), 1931., .247, (682.5, 384), (256.69, 368.35), 1.43, 0)
if __name__ == '__main__': CAM.save('refcam/ucq_cam.json', 1365, 768)
