import sys; sys.path.insert(0, _d if '_d' in globals() else '.')
from refcam_vp import Cam
# BURNING JUSTICE (game id bjx, build id bjq). Solved from the round suppressor and 17 long edges (bjfit.py)
CAM = Cam('../refs/myth/bjq_ref.jpg', (4273.7, 42.4), 2246.3, 0.2769, (682.5, 384), (27.73, 375.91), 2.2000, 0)
if __name__ == '__main__': CAM.save('refcam/bjq_cam.json', 1365, 768)
