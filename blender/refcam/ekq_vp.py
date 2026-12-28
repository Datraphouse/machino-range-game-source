import sys; sys.path.insert(0, _d if '_d' in globals() else '.')
from refcam_vp import Cam
# ENIGMATIC LUCK (game id elk, build id ekq). Fitted to 15 points shared with the Wonderfoul chassis plus three muzzle circles (ekfit.py)
CAM = Cam('../refs/myth/ekq_ref.jpg', (4235.5, 57.8), 1680.6, .4614, (569, 464), (15.3075, 354.5132), 3.5799, 0)
if __name__ == '__main__': CAM.save('refcam/ekq_cam.json', 1138, 928)
