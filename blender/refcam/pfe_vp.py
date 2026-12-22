import sys, os; sys.path.insert(0, _d if '_d' in globals() else '.')
from refcam_vp import Cam
# Perfect Edge (game id ped) = Uncommon Grade/Perfect Edge.jpg (1408x768). VP from the suppressor's two tangents (long edges agree), f from the muzzle face ellipse, lat from the optic cross edge + slide grooves
CAM = Cam('../refs/myth/pfe_ref.jpg', (4320.0, -289.0), 2550, .32, (704, 384), (131, 356), 5.5, 0)
if __name__ == '__main__': CAM.save('refcam/pfe_cam.json', 1408, 768)
