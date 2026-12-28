import sys; sys.path.insert(0, _d if '_d' in globals() else '.')
from refcam_vp import Cam
# DAMN FINE (game id dmf, build id dmq). Solved from the long edges + the round dial on the flank + the suppressor's front face
CAM = Cam('../refs/myth/dmq_ref.jpg', (5190., -47.), 2500., .26, (682.5, 384), (36., 397.), 2.15, 0)
if __name__ == '__main__': CAM.save('refcam/dmq_cam.json', 1365, 768)
