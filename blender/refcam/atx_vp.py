import sys, os; sys.path.insert(0, _d if '_d' in globals() else '.')
from refcam_vp import Cam
CAM = Cam('../refs/myth/atx_ref.jpg', (5200, -30), 2400, 0.33, (682, 384), (27, 335), 2.0, 560)
