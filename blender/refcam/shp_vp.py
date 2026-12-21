import sys, os; sys.path.insert(0, _d if '_d' in globals() else '.')
from refcam_vp import Cam
# SHARPSHOOTER (game id omn). VP from 14 long edges (shp_vp_fit); bore axis through the brake (150,256) and collar (262,247); 2.75 photo px per mm at the muzzle
CAM = Cam('../refs/myth/shp_ref.jpg', (2753, 24), 1300, .25, (682.5, 384), (150, 256), 2.75, 0)
if __name__ == '__main__': CAM.save('refcam/shp_cam.json', 1365, 768)
