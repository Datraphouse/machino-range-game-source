import sys, os; sys.path.insert(0, _d if '_d' in globals() else '.')
from refcam_vp import Cam
# The Hamburger (game id hmb) = Uncommon Grade/The Hamburger.jpg (1365x768). VP from 11 snapped long edges (residual < 1 px); f from the muzzle lip ellipse, lat from the foregrip checker bands + rear sight + butt plate
CAM = Cam('../refs/myth/hbg_ref.jpg', (4549.0, -80.0), 2100, .34, (682.5, 384), (70.5, 404.5), 5.2, 0)
if __name__ == '__main__': CAM.save('refcam/hbg_cam.json', 1365, 768)
