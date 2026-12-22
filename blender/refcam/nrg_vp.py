import sys, os; sys.path.insert(0, _d if '_d' in globals() else '.')
from refcam_vp import Cam
# NRG R1-FLE (game id cdb, build id nrg) = Common Grade/NRG R1-FLE.jpg (1365x768). VP from snapped long edges; f and lat from the rear frame's cross edges + vertical lean
CAM = Cam('../refs/myth/nrg_ref.jpg', (4259.0, -76.4), 1850, .40, (682.5, 384), (17, 318), 1.85, 0)
if __name__ == '__main__': CAM.save('refcam/nrg_cam.json', 1365, 768)
