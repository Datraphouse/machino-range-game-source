import sys, os; sys.path.insert(0, _d if '_d' in globals() else '.')
from refcam_vp import Cam
# Old Timey Shoota (game id ots) = Uncommon Grade/Old Timey Shoota.jpg. VP from 20 fitted edges; f from the suppressor face + bore ellipses (minimum ~1875); level camera
CAM = Cam('../refs/myth/otx_ref.jpg', (3826.9, 162.5), 1875, .1951, (682.5, 384), (34.02, 375.3), 2.0, 0)
if __name__ == '__main__': CAM.save('refcam/otx_cam.json', 1365, 768)
