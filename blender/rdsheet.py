import sys
from PIL import Image
gs=sys.argv[2:]; W=Image.new('RGB',(2000,560*len(gs)),'#111')
for i,g in enumerate(gs):
    for k,v in enumerate((f'{g}_q',f'{g}_d_q')): W.paste(Image.open(f'qv/{v}.jpg').convert('RGB'),(k*1000,i*560))
W=W.resize((1600,448*len(gs))); W.save('C:/Users/USER/Downloads/Armor Wars Royale/redo/'+sys.argv[1],quality=90)
