import sys, json; sys.path.insert(0, _d if '_d' in globals() else '.')
from refcam_vp import Cam
# ROOKIE'S FIRST DEFENDER (game id rfd, build id rfq). Flat sheet: a camera far away reads as orthographic. Traces stay in sheet px, .5 mm per px; the compare image is the cropped side view x2
CAM = Cam('../refs/myth/rfq_ref.jpg', (1e9, 134), 60000, 0., (370, 134), (50, 134), 2., 0)
if __name__ == '__main__':
    from PIL import Image, ImageDraw, ImageFilter
    I = Image.open('../refs/myth/rfq_sheet.jpg').convert('RGB'); d = ImageDraw.Draw(I); g = (203, 203, 201)
    for r in ((40, 56, 700, 97), (269, 97, 276, 107), (383, 97, 390, 114), (540, 97, 547, 113), (200, 234, 300, 300), (536, 197, 542, 212), (538, 212, 700, 236), (546, 284, 564, 291), (563, 270, 700, 306), (40, 300, 400, 425), (656, 97, 700, 312), (240, 234, 260, 262)): d.rectangle(r, fill=g)
    d.rectangle((476, 98, 490, 98), fill=(60, 60, 60)); I2 = I.crop((40, 80, 700, 425)); m = I2.copy()
    for q in ((1, 1), (658, 1), (1, 343), (658, 343), (330, 170), (530, 130)): ImageDraw.floodfill(m, q, (255, 0, 255), thresh=34)
    k = m.load(); M_ = Image.new('L', m.size, 255); w = M_.load()
    for y in range(m.height):
        for x in range(m.width):
            if k[x, y] == (255, 0, 255): w[x, y] = 0
    ImageDraw.Draw(M_).polygon([(592, 41), (605, 39), (612, 39), (612, 51), (603, 57), (592, 56)], fill=255); I2.resize((1320, 690), 3).save('../refs/myth/rfq_ref.jpg', quality=95); M_.resize((1320, 690), 3).save('refcam/rfq_mask.png')
    CAM.save('refcam/rfq_cam.json', 1376, 768); K = json.load(open('refcam/rfq_cam.json')); K.update(f=K['f'] * 2, cx=(370 - 40) * 2, cy=(134 - 80) * 2, W=1320, H=690); json.dump(K, open('refcam/rfq_cam.json', 'w'))
