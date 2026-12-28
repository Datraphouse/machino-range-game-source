import sys; sys.path.insert(0, _d if '_d' in globals() else '.')
from refcam_vp import Cam
# LET THERE BE LIGHT (game id ltl, build id ltw). VP from 12 long edges, level camera, focal checked: the muzzle disc comes out round (25 x 25); front plate at x = 0, bore = disc centre
CAM = Cam('../refs/myth/ltw_ref.jpg', (3040., 179.), 1650., .17483, (682.5, 384), (175.3, 286.6), 1.8, 0)
if __name__ == '__main__': CAM.save('refcam/ltw_cam.json', 1365, 768)
