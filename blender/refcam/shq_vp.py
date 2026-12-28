import sys; sys.path.insert(0, _d if '_d' in globals() else '.')
from refcam_vp import Cam
# SHTGN-EXE (game id sht, build id shq). Flat turnaround sheet, mirrored so the muzzle is on the left, x2; a camera 8 m away reads as orthographic, 2.5 px per mm
CAM = Cam('../refs/myth/shq_ref.jpg', (1e9, 300), 20000, 0., (1140, 300), (36, 232), 2.5, 0)
if __name__ == '__main__': CAM.save('refcam/shq_cam.json', 2280, 600)
