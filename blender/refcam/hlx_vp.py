import sys, os; sys.path.insert(0, _d if '_d' in globals() else '.')
from refcam_vp import Cam
# Hand Of The Law (game id hol) = Legendary Grade/Hand Of The Law.jpg. VP from 18 fitted edges; f 1896 from the lateral VP, 1900 from the bore rim
CAM = Cam('../refs/myth/hlx_ref.jpg', (3450, 80), 1900, .227, (682.5, 384), (69.5, 402), 4.77, 0)
if __name__ == '__main__': CAM.save('refcam/hlx_cam.json', 1365, 768)
