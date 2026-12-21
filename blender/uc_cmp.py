# Reference-vs-render side comparison: crops both to their content, scales the render to the ref's length, stacks them
# with a shared 50 px grid so silhouettes can be checked line by line.
# python -I uc_cmp.py <id>   -> renders/<id>/cmp_side.jpg
import sys, os
from PIL import Image, ImageChops, ImageDraw
root = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
gid = sys.argv[1]
def content(im, thr=28):
    bg = Image.new('RGB', im.size, im.getpixel((2, 2)))
    diff = ImageChops.difference(im, bg).convert('L').point(lambda v: 255 if v > thr else 0)
    return im.crop(diff.getbbox())
ref = content(Image.open(os.path.join(root, 'refs', 'uncommon', gid + '_side.png')).convert('RGB'))
ren = content(Image.open(os.path.join(root, 'renders', gid, 'side.png')).convert('RGB'))
W = 1200
ref = ref.resize((W, int(ref.height * W / ref.width)), Image.LANCZOS)
ren = ren.resize((W, int(ren.height * W / ren.width)), Image.LANCZOS)
out = Image.new('RGB', (W + 20, ref.height + ren.height + 30), (245, 245, 245))
out.paste(ref, (10, 10)); out.paste(ren, (10, ref.height + 20))
d = ImageDraw.Draw(out)
for x in range(10, W + 10, 50):
    d.line([(x, 0), (x, out.height)], fill=(255, 120, 120) if (x - 10) % 200 == 0 else (255, 200, 200), width=1)
out.save(os.path.join(root, 'renders', gid, 'cmp_side.jpg'), quality=90)
print(out.size)
