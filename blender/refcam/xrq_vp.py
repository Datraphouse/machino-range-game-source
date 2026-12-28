import sys; sys.path.insert(0, _d if '_d' in globals() else '.')
from refcam_vp import Cam
# EXTREME RADROCKET (game id xrr, build id xrq). VP from 7 long edges, focal from the muzzle collar ellipse (.5 px), level camera; front face of the collar at x = 0
CAM = Cam('../refs/myth/xrq_ref.jpg', (4700., 5.), 1943., .388, (682.5, 384), (33.2, 367.2), 1.5, 0)
if __name__ == '__main__': CAM.save('refcam/xrq_cam.json', 1365, 768)
