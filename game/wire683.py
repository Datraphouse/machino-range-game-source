import re
def ed(p,subs):
    s=open(p,encoding='utf8',newline='').read()
    for a,b in subs:
        assert s.count(a)==1,(p,s.count(a),a[:80]); s=s.replace(a,b)
    open(p,'w',encoding='utf8',newline='').write(s)
s=open('src/anim.js',encoding='utf8',newline='').read()
m=re.search(r'  elk: \{ label:.*',s).group(0).rstrip('\r')
new='''  elk: { label: "ENIGMATIC LUCK — Mythic storm-coil SMG", base: 'rifle', bd: 1, leg: 1, lfx: 1, env: 0.95, cls: 'smg', gcol: 0x2ff0e8, fcol: 0x50f4ff, gcol2: 0xc8ffff, anchor: [-256.5, -80], lt: [-103, -72], muzzle: [0, 0], sight: [-215, 51.4], auto: 1, flash: 1.9, mag: 40, rate: 0.065, mech: 'none', parts: { Trigger: 'trigger', Mag: 'mag' }, groups: { Muzzle: 'upper', Upper: 'upper', Coil: 'upper', RecoilBolt: 'upper', Optic: 'upper', GlowCyan: 'upper', Glow3: 'upper', OpticGlass: 'upper', Lower: 'lower', Trigger: 'lower', Mag: 'lower', Foregrip: 'attach', Stock: 'attach' }, hide: [] },'''
i=s.index(' elk: { tubes:'); d=0; j=i+6
for j in range(i+6,len(s)):
    if s[j]=='{': d+=1
    if s[j]=='}':
        d-=1
        if d==0: break
old=s[i:j+1]; print('TUBE',old[:200])
print('ORIG',re.findall(r"(?:fn|mat|leg)\w*: [^,]*",m)[:5])
s=s.replace(m,new).replace(old," elk: { tubes: [[[-70, 0, 14.5], [-96, 0, 14.5], [-124, 0, 14.5], [-150, 0, 14.5]]], r: 15, core: 0xe0ffff }")
open('src/anim.js','w',encoding='utf8',newline='').write(s)
ed('src/fp.js',[("elk: [['SpinCore', 'flick'], ['RecoilBolt', 'rack']]","elk: [['RecoilBolt', 'rack']]")])
