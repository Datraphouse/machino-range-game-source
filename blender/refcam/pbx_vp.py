import sys, os; sys.path.insert(0, _d if '_d' in globals() else '.')
from refcam_vp import Cam
CAM = Cam('../refs/myth/pbx_ref.jpg', (3029.2, 284.65), 1850, .257, (682, 384), (496, 385), 2.5, 427)
