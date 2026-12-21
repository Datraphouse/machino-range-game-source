import re
f='src/spd.part.js'; s=open(f,encoding='utf8').read()
P={'Muzzle': ('Caged lightning suppressor', 'fire'), 'Receiver': ('Brushed upper + lion crest', 'inspect'), 'Frame': ('Lower frame + dial panel', 'inspect'), 'RecoilBolt': ('Charging slide', 'cockT'), 'Magazine': ('Windowed cell magazine', 'reload'), 'Fore': ('Fore-grip', 'inspect'), 'Grip': ('Moulded grip', 'whip'), 'Trigger': ('Trigger', 'fire'), 'Optic': ('Octagon holo sight', 'inspect'), 'Stock': ('Folding light stock', 'inspect')}
V={'reload':'reload','inspect':'inspect','fire':'fire','cockT':'cock / decock','whip':'whip','spinCyl':'spin'}
i=s.index('const PART = {')+14; j=s.index('};',i); s=s[:i]+'\n'+',\n'.join(f"  {n}: ['{t}', 'click: {V[c]}', {c}]" for n,(t,c) in P.items())+'\n'+s[j:]
i=s.index('const LABELS = ['); j=s.index(']];',i)+3
s=s[:i]+'const LABELS = ['+',\n  '.join(f"['{n}', '{t.upper()}', [0, {0.035 if n in ('Receiver','Optic') else -0.04 if n in ('Grip','Fore','Frame') else 0.02}, 0]]" for n,(t,c) in P.items())+'];'+s[j:]
s=s.replace('0xa24cff','0x18d4ec'); s=re.sub(r'const CAP = \d+','const CAP = 36',s); open(f,'w',encoding='utf8').write(s)
