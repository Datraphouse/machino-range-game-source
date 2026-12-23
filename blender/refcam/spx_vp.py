import sys, os; sys.path.insert(0, _d if '_d' in globals() else '.')
from refcam_vp import Cam
# Splatterhouze (game id spz) = Rare Grade/Splatterhouze.jpg. VP from 22 fitted edges; f from the rims of the bore collar and two chamber mouths
CAM = Cam('../refs/myth/spx_ref.jpg', (5000, -24), 2340, .31, (682.5, 384), (190, 221), 3.75, 0)
if __name__ == '__main__': CAM.save('refcam/spx_cam.json', 1365, 768)
