import sys, os; sys.path.insert(0, _d if '_d' in globals() else '.')
import numpy as np
from refcam_vp import Cam
# I-RIFLE BLACK (game id irbk, build id irq). Camera resected from 20 points shared by the main photo and the turnaround sheet (sheet 1.31 mm/px).
CAM = Cam.__new__(Cam); CAM.f, CAM.pp, CAM.ref = 1973.0932, (682.5, 384), '../refs/myth/irq_ref.jpg'
CAM.X, CAM.Y, CAM.Z, CAM.T = (np.array(q) for q in ([-0.823664708, 0.103737723, -0.557507788], [0.567024073, 0.137216675, -0.812191655], [-0.007755548, -0.985093939, -0.171842319], [-260.268821528, 3.350843884, 768.244732272]))
CAM.T = CAM.T - CAM.X * 5.5                                     # muzzle ellipse centre sits at x 0
if __name__ == '__main__': CAM.save('refcam/irq_cam.json', 1365, 768)
