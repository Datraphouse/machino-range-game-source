import sys, os; sys.path.insert(0, _d if '_d' in globals() else '.')
from refcam_vp import Cam
# Baby First Blaster (game id bfb) = Uncommon Grade/Baby First Blaster.jpg (1365x768). VP from 24 fitted edges (hexagon vent pitch confirms it); f from the muzzle rim + bore ellipses (sharp minimum ~1840); level camera
CAM = Cam('../refs/myth/bfx_ref.jpg', (4225.6, 39.0), 1840, .349, (682.5, 384), (8.24, 383.2), 2.0, 0)
if __name__ == '__main__': CAM.save('refcam/bfx_cam.json', 1365, 768)
