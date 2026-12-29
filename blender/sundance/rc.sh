python clothtex.py || exit 1
(bash sheet.sh hd ht x pose=1 A/b:0,0,1.62,180,0,0.56 A/q:0,0,1.6,32,6,0.62 | grep -i error) & (bash sheet.sh lg tlc x pose=1 A/f:0,0,.6,0,0,1.25 A/s:0,0,.6,90,0,1.25 A/b:0,0,.6,180,0,1.25 | grep -i error; python cmp.py lg .6 1.25 f s b) & wait
python -c "
from PIL import Image
a=[Image.open('out/hd_%s.png'%k).convert('RGB') for k in 'bq']+[Image.open('out/cloth_prev.jpg')]; im=Image.new('RGB',(2600,1000)); x=0
for i in a: im.paste(i,(x,0)); x+=i.width
im.resize((1820,700)).save('out/hdc.jpg',quality=90)"
