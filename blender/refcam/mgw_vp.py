import sys; sys.path.insert(0, _d if '_d' in globals() else '.')
from refcam_vp import Cam
# MAGMA CANNON (game id mgc, build id mgw). VP from 9 long edges (<1 px), focal from the nose plate: with 2100 its top and bottom edges come out level on both sides
CAM = Cam('../refs/myth/mgw_ref.jpg', (3869., 56.), 2100., .23140, (682.5, 384), (80., 349.), 1.85, 0, 0., -2.8)
if __name__ == '__main__': CAM.save('refcam/mgw_cam.json', 1365, 768)
