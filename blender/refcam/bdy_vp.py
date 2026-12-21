import sys, os; sys.path.insert(0, _d if '_d' in globals() else '.')
from refcam_vp import Cam
CAM = Cam('../refs/myth/bdy_ref.jpg', (4725, 35), 2200, 0.25, (682, 384), (139, 286), 4.3, 266, z0=8.2)
