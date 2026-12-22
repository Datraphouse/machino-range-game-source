import sys, os; sys.path.insert(0, _d if '_d' in globals() else '.')
from refcam_vp import Cam
# SR-C-19842 (game id src, build id stu) = Common Grade/Standard Use.jpg (1365x768). VP from 15 edges snapped sub-pixel (refcam_fit.py); f from the muzzle ellipse
CAM = Cam('../refs/myth/stu_ref.jpg', (3498.6, 77.5), 2000, .22, (682.5, 384), (59.5, 378.5), 2.2, 0)
if __name__ == '__main__': CAM.save('refcam/stu_cam.json', 1365, 768)
