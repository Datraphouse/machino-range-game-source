import sys, os; sys.path.insert(0, _d if '_d' in globals() else '.')
from refcam_vp import Cam
# Maggy The Magsta (game id mag) = Uncommon Grade/Maggy The Magsta.jpg (1365x768). VP from 24 fitted edges; f from three round grooves + silhouettes; level camera
CAM = Cam('../refs/myth/mgs_ref.jpg', (3746.8, 160.7), 1930, .1812, (683, 384), (30, 341), 2.4, 0)
if __name__ == '__main__': CAM.save('refcam/mgs_cam.json', 1365, 768)
