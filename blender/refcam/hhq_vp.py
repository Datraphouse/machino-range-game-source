import sys; sys.path.insert(0, _d if '_d' in globals() else '.')
from refcam_vp import Cam
import math as _m, numpy as np
# HEADHUNTER (game id hhr, build id hhq): orthographic sheet, side view tilted 1.63 deg, .9 mm per px (top view .787 mm/px, front view 1.11 mm/px, butt view .70 mm/px)
def _side(ref, th, org, mm, f=30000., W=1365, H=768):
    c = Cam.__new__(Cam); t = _m.radians(th); c.f, c.pp, c.ref = f, (W / 2, H / 2), ref; c.X = np.array([-_m.cos(t), _m.sin(t), 0.]); c.Y = np.array([0., 0., -1.]); c.Z = np.array([-_m.sin(t), -_m.cos(t), 0.]); d = f * mm; c.T = np.array([(org[0] - W / 2) * mm, (org[1] - H / 2) * mm, d]); return c
CAM = _side('../refs/myth/hhq_ref.jpg', 1.63, (196, 322), .9)
if __name__ == '__main__': CAM.save('refcam/hhq_cam.json', 1365, 768)
