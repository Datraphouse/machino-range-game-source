# every live pack url must be well formed; prints whether given ids are still used
import json,re,sys
I=json.load(open('vfs_index.json')); L={n for s in I['files'].values() for n,_,_ in s}; b=[I['urls'][n] for n in L if not re.fullmatch(r'/_blob/[0-9a-f]{32}',I['urls'][n])]
print('live',len(L),'bad urls',b,'still used',[a for a in sys.argv[1:] if any(a in I['urls'][n] for n in L)])
