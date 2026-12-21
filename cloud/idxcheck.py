# every file in the current index must decode to the same bytes as before the clean-up
import json,gzip
A=json.load(open('vfs_index.live_512.json')); B=json.load(open('vfs_index.json'))
def rd(I,k):
    o=b''
    for n,a,s in I['files'][k]: f=open(f'pack{n}.zip','rb'); f.seek(a); o+=f.read(s); f.close()
    return gzip.decompress(o) if k in set_[id(I)] else o
set_={id(A):set(A['gz']),id(B):set(B['gz'])}
miss=[k for k in A['files'] if k not in B['files']]; bad=[k for k in B['files'] if rd(A,k)!=rd(B,k)]
print('checked',len(B['files']),'as page files',len(miss),'bad',bad[:5]); assert not bad
