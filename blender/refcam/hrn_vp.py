import sys, os; sys.path.insert(0, _d if '_d' in globals() else '.')
from refcam_vp import Cam
# SERVICE MODEL C-6 (game id c6, build id hrn) = Common Grade/Home Runner.jpg (1365x768). VP from 18 long edges; f from the fin and scope ellipses
CAM = Cam('../refs/myth/hrn_ref.jpg', (3410.6, 138.0), 1700, .35, (682.5, 384), (53, 432), 1.95, 0)
if __name__ == '__main__': CAM.save('refcam/hrn_cam.json', 1365, 768)
