# fit.json (from adsfit.js) -> src/adsfit.json ; argv[2] = hand overrides
import json,sys,os
F=json.load(open(sys.argv[1])); O=json.load(open('src/adsfit.json')) if os.path.exists('src/adsfit.json') else {}
for g,f in F.items():
    if f.get('skip'): continue
    O[g]={'sy':round(f['sy']+(0.002 if f['kind']=='post' else 0),4),'avf':round(f['avf'],1)}; O[g]['win' if f['kind']=='win' else 'clean']=1
json.dump(O,open('src/adsfit.json','w'),separators=(',',':'))
from collections import Counter
print(len(O),Counter(f.get('skip') or f['kind'] for f in F.values())); print('win:',[g for g,f in F.items() if f.get('kind')=='win'])
