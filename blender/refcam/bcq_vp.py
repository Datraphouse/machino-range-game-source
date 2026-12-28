import sys; sys.path.insert(0, _d if '_d' in globals() else '.')
from refcam_vp import Cam
# BEARCAT (game id bct, build id bcq). VP from 7 long edges, focal from the muzzle bushing ellipse (.5 px), level camera; muzzle face of the bushing at x = 0
CAM = Cam('../refs/myth/bcq_ref.jpg', (4507.6, 22.6), 1931., .358, (682.5, 384), (173.2, 217.4), 5.0, 0)
if __name__ == '__main__': CAM.save('refcam/bcq_cam.json', 1365, 768)
