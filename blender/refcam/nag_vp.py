import sys, os; sys.path.insert(0, _d if '_d' in globals() else '.')
from refcam_vp import Cam
# BLUE STEEL (game id bps, build id nag) = Common Grade/New Age.jpg (1365x768). VP from 11 long edges; f 2000 from the visible front faces at the muzzle and the sight; 2.0 px/mm at the crown
CAM = Cam('../refs/myth/nag_ref.jpg', (5009, 15.1), 2000, .4, (682.5, 384), (24, 354), 2.0, 0)
if __name__ == '__main__': CAM.save('refcam/nag_cam.json', 1365, 768)
