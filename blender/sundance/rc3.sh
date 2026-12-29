cd "$(dirname "$0")"; (bash sheet.sh hd ta x A:0,0,1.05,0,0,.42 B:0,0,1.05,60,0,.42 C:0,0,1.05,125,0,.42 D:.30,-.1,1.45,0,20,.22 | grep -iE "error|line") & (bash sheet.sh lg tl x A:.15,0,.36,14,0,.80 B:.15,0,.36,80,0,.80 f:0,0,.36,0,0,.8 s:0,0,.36,90,0,.8 | grep -iE "error|line") & wait
python -c "
from PIL import Image
q=Image.new('RGB',(2400,1500))
for y,t in enumerate(('hd','lg')):
    for x,k in enumerate('ABCD' if y==0 else 'ABfs'): q.paste(Image.open(f'out/{t}_{k}.png').convert('RGB').resize((600,750),1),(x*600,y*750))
q.resize((1920,1200),1).save('out/rc3.jpg',quality=90)"
