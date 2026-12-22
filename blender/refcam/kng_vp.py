import sys, os; sys.path.insert(0, _d if '_d' in globals() else '.')
from refcam_vp import Cam
# KINGSMAN (game id cgs, build id kng; same camera as Hardliner). Near side-on photo: camera square to the gun at photo x ~620, mild perspective; 1.35 px per mm
CAM = Cam('../refs/myth/kng_ref.jpg', (91700, 304.5), 4000, .35, (796.5, 336), (22, 304.5), 1.35, 0)
if __name__ == '__main__': CAM.save('refcam/kng_cam.json', 1593, 672)
