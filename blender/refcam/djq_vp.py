import sys; sys.path.insert(0, _d if '_d' in globals() else '.')
from refcam_vp import Cam
# DRAGONIC JADE (game id djd, build id djq). VP from 7 long edges, focal from the muzzle rim ellipse (.33 px), level camera (no roll)
CAM = Cam('../refs/myth/djq_ref.jpg', (4390., 36.), 1900., .335, (682.5, 384), (9., 383.), 2.0, 0)
if __name__ == '__main__': CAM.save('refcam/djq_cam.json', 1365, 768)
