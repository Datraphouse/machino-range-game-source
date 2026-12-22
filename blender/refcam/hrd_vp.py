import sys, os; sys.path.insert(0, _d if '_d' in globals() else '.')
from refcam_vp import Cam
# HARDLINER (game id cga, build id hrd). Near side-on photo: camera square to the gun at photo x ~620, mild perspective; 1.35 px per mm
CAM = Cam('../refs/myth/hrd_ref.jpg', (91700, 304.5), 4000, .35, (796.5, 336), (22, 304.5), 1.35, 0)
if __name__ == '__main__': CAM.save('refcam/hrd_cam.json', 1593, 672)
