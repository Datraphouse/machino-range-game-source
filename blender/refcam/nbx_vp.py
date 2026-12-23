import sys, os; sys.path.insert(0, _d if '_d' in globals() else '.')
from refcam_vp import Cam
# Nasty Bunch (game id nby) = Uncommon Grade/Nasty Bunch.jpg (1365x768). VP from 18 fitted edges; f from the muzzle rim + bore ellipses (sharp minimum at 1700), checked by the knurled collar; level camera
CAM = Cam('../refs/myth/nbx_ref.jpg', (3111.7, 121.8), 1700, .2153, (682.5, 384), (40, 441.4), 1.9, 0)
if __name__ == '__main__': CAM.save('refcam/nbx_cam.json', 1365, 768)
