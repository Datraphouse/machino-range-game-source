import sys; sys.path.insert(0, _d if '_d' in globals() else '.')
from refcam_vp import Cam
# NIGHTHAWK (game id nhk, build id hxq): the sheet's right profile, enlarged 3x (px = (sheet - (712,36)) * 3), 4.4 px per mm (420 mm = 616 sheet px), effectively flat camera. x = 0 muzzle, z = 0 upper bore
CAM = Cam('../refs/myth/hxq_ref.jpg', (4e8, 480.), 4e4, 0., (960, 480), (30, 339), 4.4, 0.)
if __name__ == '__main__': CAM.save('refcam/hxq_cam.json', 1920, 960)
