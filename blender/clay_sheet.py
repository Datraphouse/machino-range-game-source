# python -I clay_sheet.py <out.jpg>  (composes the *_front/rear/top/under/q34.png written by clay_ortho.py)
import sys, os
from PIL import Image
out = sys.argv[1]; f = lambda k: Image.open(out.replace('.jpg', f'_{k}.png')).convert('RGB')
S = Image.new('RGB', (1800, 1300), (30, 30, 30))
S.paste(f('front').resize((560, 560)), (20, 20)); S.paste(f('rear').resize((560, 560)), (600, 20)); S.paste(f('q34').resize((600, 229)), (1180, 180))
S.paste(f('top').resize((1760, 672)).crop((0, 150, 1760, 520)), (20, 600)); S.paste(f('under').resize((1760, 672)).crop((0, 150, 1760, 470)), (20, 960))
S.save(out, quality=88)
for k in ('front', 'rear', 'top', 'under', 'q34'): os.remove(out.replace('.jpg', f'_{k}.png'))
print('ok')
