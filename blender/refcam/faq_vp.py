import sys; sys.path.insert(0, _d if '_d' in globals() else '.')
from refcam_vp import Cam
# ACCELERATOR (game ids eac / fac, build ids faq / faq). Solved from the eight-sided brake and 18 long edges (eafit.py)
CAM = Cam('../refs/myth/faq_ref.jpg', (5089.7, -125.6), 2359.4, 0.4379, (682.5, 384), (27.21, 268.61), 2.6000, 0)
if __name__ == '__main__': CAM.save('refcam/faq_cam.json', 1365, 768)
