import sys, os; sys.path.insert(0, _d if '_d' in globals() else '.')
from refcam_vp import Cam
CAM = Cam('../refs/myth/bus_ref.jpg', (3800, -260), 3340, .2, (682.5, 384), (293.5, 388), 1.65, 430, 0., 2.4)
if __name__ == '__main__': CAM.save('refcam/bus_cam.json', 1365, 768)
