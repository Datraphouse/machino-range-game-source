import sys, os; sys.path.insert(0, _d if '_d' in globals() else '.')
from refcam_vp import Cam
CAM = Cam('../refs/myth/hdx_ref.jpg', (3560, 83), 3050, .33, (950, 250), (62, 177), 4.1, 515)
