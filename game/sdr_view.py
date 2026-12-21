import re
f='src/sdr.part.js'; s=open(f,encoding='utf8').read()
P={'Receiver':('Violet armour + soul medallion','inspect'),'Muzzle':('Low brass barrel','fire'),'Fore':('Brass bracket + soul-tube post','inspect'),'SidePlate':('Leather plate + lightning channel','inspect'),'SpinCore':('Soul-fire cylinder','spinCyl'),'Frame':('Brass frame + guard','inspect'),'RecoilBolt':('Hammer','cockT'),'Trigger':('Trigger','fire'),'Optic':('Micro sight','inspect'),'Grip':('Moulded leather grip + brass seal','whip')}
V={'inspect':'inspect','fire':'fire','cockT':'cock / decock','whip':'whip','spinCyl':'spin'}
i=s.index('const PART = {')+14; j=s.index('};',i); s=s[:i]+'\n'+',\n'.join(f"  {n}: ['{t}', 'click: {V[c]}', {c}]" for n,(t,c) in P.items())+'\n'+s[j:]
i=s.index('const LABELS = ['); j=s.index(']];',i)+3
s=s[:i]+'const LABELS = ['+',\n  '.join(f"['{n}', '{t.upper()}', [0, {0.035 if n in ('Receiver','Optic') else -0.04 if n in ('Grip','Fore','Frame') else 0.02}, 0]]" for n,(t,c) in P.items())+'];'+s[j:]
s=s.replace('0xa24cff','0x18e080'); s=re.sub(r'const CAP = \d+','const CAP = 6',s); open(f,'w',encoding='utf8').write(s)
