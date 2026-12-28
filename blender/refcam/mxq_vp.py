import sys, os, json; sys.path.insert(0, _d if '_d' in globals() else '.')
from refcam_vp import Cam
# MAX SECURITY (game id mxs, build id mxq). Flat turnaround sheet: a camera 63 m away reads as orthographic. Traces stay in sheet px, 1.05 mm per px; the compare image is the cropped side view x2
CAM = Cam('../refs/myth/mxq_ref.jpg', (1e9, 177.5), 60000, 0., (645, 177.5), (271, 124.6), 1 / 1.05, 0)
if __name__ == '__main__':
    from PIL import Image, ImageDraw
    I = Image.open('../refs/myth/mxq_sheet.jpg').convert('RGB'); ImageDraw.Draw(I).rectangle([240, 330, 860, 672], fill='white') if False else None
    d = ImageDraw.Draw(I); d.rectangle([530, 327, 620, 345], fill='white'); d.rectangle([870, 305, 1030, 335], fill='white'); I.crop((255, 20, 1035, 335)).resize((1560, 630), 3).save('../refs/myth/mxq_ref.jpg', quality=95)
    CAM.save('refcam/mxq_cam.json', 1290, 355); K = json.load(open('refcam/mxq_cam.json')); K.update(f=K['f'] * 2, cx=(645 - 255) * 2, cy=(177.5 - 20) * 2, W=1560, H=630); json.dump(K, open('refcam/mxq_cam.json', 'w'))
