import sys; sys.path.insert(0, _d if '_d' in globals() else '.')
from refcam_vp import Cam
# KING CANNON (game id kgc, build id liq): the sheet's true side view, enlarged 2x (px = (sheet - (15,100)) * 2), 4 px per mm, effectively flat camera. x = 0 lion's lips, z = 0 the lion's mouth
CAM = Cam('../refs/myth/liq_ref.jpg', (4e8, 365.), 4e4, 0., (740, 365), (34, 172), 4., 0.)
if __name__ == '__main__': CAM.save('refcam/liq_cam.json', 1480, 730)
