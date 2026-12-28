import sys; sys.path.insert(0, _d if '_d' in globals() else '.')
from refcam_vp import Cam
# FIREWORKS (game id fwk, build id fwq). From the long edges, the muzzle rim width and the butt plate's visible top
CAM = Cam('../refs/myth/fwq_ref.jpg', (8500., -257.), 3000., .45, (682.5, 384), (27.5, 361.), 1.42, 0)
if __name__ == '__main__': CAM.save('refcam/fwq_cam.json', 1365, 768)
