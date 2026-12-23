import sys, os; sys.path.insert(0, '.')
from refcam_vp import Cam
# John's Iron (game id jir) = Rare Grade/John's Iron.jpg. Rearward VP from six long edges, focal from the muzzle ring ellipse (0.28) and the lateral VP of the front faces
CAM = Cam('../refs/myth/jrx_ref.jpg', (3450, 188), 1900, .24, (569, 464), (79, 345), 3.6, 0)
if __name__ == '__main__': CAM.save('refcam/jrx_cam.json', 1138, 928)
