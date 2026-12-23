import sys, os; sys.path.insert(0, _d if '_d' in globals() else '.')
from refcam_vp import Cam
# Iron Blower (game id irb) = Uncommon Grade/Iron Blower.jpg. VP from 24 fitted edges; f from the bore ellipse (minimum 3400), checked by the side dial and the lateral edges; level camera
CAM = Cam('../refs/myth/irx_ref.jpg', (5501.7, 104.2), 3400, .0942, (796.5, 336), (26.22, 362.58), 2.0, 0)
if __name__ == '__main__': CAM.save('refcam/irx_cam.json', 1593, 672)
