import sys; sys.path.insert(0, _d if '_d' in globals() else '.')
from refcam_vp import Cam
# FLAMEBURST ENGINE (game fbe, build fbq): the sheet's left profile, enlarged 3x (px = (sheet - (40,76)) * 3), .62 sheet px per mm, flat camera. x = 0 nozzle lip, z = 0 bore
CAM = Cam('../refs/myth/fbq_ref.jpg', (4e8, 486.), 4e4, 0., (1104, 486), (33, 376.5), 1.86, 0.)
if __name__ == '__main__': CAM.save('refcam/fbq_cam.json', 2208, 972)
