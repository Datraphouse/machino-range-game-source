import sys; sys.path.insert(0, _d if '_d' in globals() else '.')
from refcam_vp import Cam
# ROCKET III (game id rk3, build id rkq). Vanishing point from the long edges, focal from the muzzle ellipse; circles checked at the muzzle, tube joints and rear barrel
CAM = Cam('../refs/myth/rkq_ref.jpg', (4600, 120), 2620, .157, (682.5, 384), (35.5, 331), 1.677, 0)
if __name__ == '__main__': CAM.save('refcam/rkq_cam.json', 1365, 768)
