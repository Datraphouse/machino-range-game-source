import sys; sys.path.insert(0, _d if '_d' in globals() else '.')
from refcam_vp import Cam
# WONDERFOUL (game id wnf, build id wnq). Fitted to the suppressor's four circles, long edges and magazine verticals (wnqfit.py); suppressor radius 28 mm
CAM = Cam('../refs/myth/wnq_ref.jpg', (4184., -3.), 2154., .264, (682.5, 384), (32.718, 321.275), 3.358, 0)
if __name__ == '__main__': CAM.save('refcam/wnq_cam.json', 1365, 768)
