import sys, os; sys.path.insert(0, _d if '_d' in globals() else '.')
from refcam_vp import Cam
# Bonnie and Clyde (game id lch) = Common Grade/Bonnie and Clyde.jpg (1365x768). VP from snapped long edges (rear tube best); f + lat from the muzzle lip ellipse and the four corner rails
CAM = Cam('../refs/myth/bnc_ref.jpg', (2820.0, 67.0), 1650, .28, (682.5, 384), (50.4, 321), 2.0, 0)
if __name__ == '__main__': CAM.save('refcam/bnc_cam.json', 1365, 768)
