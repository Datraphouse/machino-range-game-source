import sys, os; sys.path.insert(0, _d if '_d' in globals() else '.')
from refcam_vp import Cam
# SKYMASTER (game id skm, build id skq). Solved by work_pn/skcam.py from nine tube rings
CAM = Cam('../refs/myth/skq_ref.jpg', (2678.8, 65.46), 1666.7, 0.2222, (682.5, 384), (49.26, 361.66), 1.3579, 0, 0, 0)
if __name__ == '__main__': (setattr(CAM, 'T', CAM.T * .66), CAM.save('refcam/skq_cam.json', 1365, 768))
