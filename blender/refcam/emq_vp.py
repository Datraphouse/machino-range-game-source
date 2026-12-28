import sys; sys.path.insert(0, _d if '_d' in globals() else '.')
from refcam_vp import Cam
# ELECTROSTATIC (game id ems, build id emq). Solved from the round core and 9 long edges (emfit.py)
CAM = Cam('../refs/myth/emq_ref.jpg', (3469.0, 75.0), 1683.4, 0.3008, (682.5, 384), (38.00, 352.00), 2.1000, 0)
if __name__ == '__main__': CAM.save('refcam/emq_cam.json', 1365, 768)
