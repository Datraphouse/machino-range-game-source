import sys; sys.path.insert(0, _d if '_d' in globals() else '.')
from refcam_vp import Cam
# R3V0LV3R (game id r3v, build id rvq). Flat turnaround sheet, mirrored so the muzzle is on the left, x2; a camera 8 m away reads as orthographic, 5 px per mm
CAM = Cam('../refs/myth/rvq_ref.jpg', (1e9, 520), 40000, 0., (1140, 520), (95, 300), 5, 0)
if __name__ == '__main__': CAM.save('refcam/rvq_cam.json', 2280, 1040)
